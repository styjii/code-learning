from urllib.parse import urlsplit

from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.decorators import login_not_required
from django.contrib.auth.views import LoginView, PasswordResetView
from django.db import IntegrityError, transaction
from django.http import Http404, HttpResponseRedirect
from django.shortcuts import resolve_url
from django.utils.decorators import method_decorator
from django.utils.functional import cached_property
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.generic import FormView

from .forms import RegistrationForm
from .netutils import get_client_ip
from .throttle import LoginThrottle, allow, is_trusted_device, normalize_username, trust_device

TOO_MANY_REQUESTS_MESSAGE = "Trop de demandes depuis votre connexion. Réessayez plus tard."


def format_remaining(seconds: int) -> str:
    """« 4 min 05 s » : même format que le compte à rebours du navigateur (login.js)."""
    minutes, secs = divmod(max(0, int(seconds)), 60)
    return f"{minutes} min {secs:02d} s"


class ThrottledLoginView(LoginView):
    """
    Page de connexion avec limitation des tentatives (détails : ``accounts/throttle.py``).

    Chaque tentative est comptée avant l'authentification, par (IP, identifiant), par IP et par identifiant.
    L'IP est celle du client, y compris derrière un proxy inverse (``accounts/netutils.py``).
    """

    template_name = "accounts/login.html"
    redirect_authenticated_user = True

    _reserved = False  # la tentative a-t-elle été comptée ?

    # --- limitation ----------------------------------------------------------
    @cached_property
    def throttle(self) -> LoginThrottle:
        username = self.request.POST.get("username", "")
        return LoginThrottle(
            get_client_ip(self.request), username,
            trusted_device=is_trusted_device(self.request, username),
        )

    def _has_credentials(self) -> bool:
        # Un champ vide n'est pas une tentative d'authentification : on ne la compte pas.
        return bool(normalize_username(self.request.POST.get("username", ""))) and bool(
            self.request.POST.get("password", "")
        )


    # --- formulaire -----------------------------------------------------------
    def _customize(self, form):
        form.fields["username"].widget.attrs.update(
            {"autocomplete": "username", "autofocus": True, "spellcheck": "false", "autocapitalize": "none"}
        )
        form.fields["password"].widget.attrs.update({"autocomplete": "current-password"})
        # Seule règle de saisie rappelée à la connexion : le champ ne doit pas être vide.
        # Aucune longueur minimale n'est imposée ni affichée ici (elle ne concerne que la création du compte).
        form.fields["username"].error_messages["required"] = _("Le nom d'utilisateur est obligatoire.")
        form.fields["password"].error_messages["required"] = _("Le mot de passe est obligatoire.")
        return form

    def get_form(self, form_class=None):
        return self._customize(super().get_form(form_class))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        remaining = self.throttle.lock_remaining() if self.request.method == "POST" else 0
        context["locked"] = remaining > 0
        context["lock_seconds"] = remaining
        context["lock_time"] = format_remaining(remaining)
        return context

    def _locked_response(self):
        # Formulaire NON lié : un formulaire lié lancerait authenticate() dès que le gabarit lit ses erreurs,
        # c'est-à-dire qu'il vérifierait le mot de passe d'une requête pourtant refusée.
        form = self._customize(self.get_form_class()(
            request=self.request, initial={"username": self.request.POST.get("username", "")},
        ))
        return self.render_to_response(self.get_context_data(form=form), status=429)

    # --- cycle de vie ---------------------------------------------------------
    def post(self, request, *args, **kwargs):
        if self._has_credentials():
            if not self.throttle.reserve():  # atomique, avant toute authentification
                return self._locked_response()
            self._reserved = True
        return super().post(request, *args, **kwargs)

    def form_invalid(self, form):
        if self._reserved:
            self.throttle.register_failure()  # pose le blocage si la limite vient d'être atteinte
        return super().form_invalid(form)

    def form_valid(self, form):
        if self._reserved:
            self.throttle.register_success()
        response = super().form_valid(form)
        trust_device(response, self.request.POST.get("username", ""))
        return response


@method_decorator([login_not_required, sensitive_post_parameters(), never_cache], name="dispatch")
class RegisterView(FormView):
    """
    Inscription publique (désactivable : ``DJANGO_REGISTRATION_OPEN=0``), suivie d'une connexion.

    Deux plafonds par IP : les envois du formulaire (limite la recherche d'identifiants existants) et les
    comptes réellement créés.
    """

    template_name = "accounts/register.html"
    form_class = RegistrationForm

    def dispatch(self, request, *args, **kwargs):
        if not settings.REGISTRATION_OPEN:
            raise Http404("Les inscriptions sont fermées.")
        if request.user.is_authenticated:
            return HttpResponseRedirect(resolve_url(settings.LOGIN_REDIRECT_URL))
        return super().dispatch(request, *args, **kwargs)

    def _next_url(self) -> str:
        """Paramètre « next », seulement s'il reste sur ce site (pas de redirection ouverte)."""
        url = self.request.POST.get("next") or self.request.GET.get("next") or ""
        safe = url_has_allowed_host_and_scheme(
            url, allowed_hosts={self.request.get_host()}, require_https=self.request.is_secure())
        return url if safe else ""

    def get_context_data(self, **kwargs):
        return super().get_context_data(next=self._next_url(), **kwargs)

    def _too_many(self):
        # Formulaire non lié : aucune validation (donc aucune requête sur les comptes) une fois bloqué.
        context = self.get_context_data(form=self.form_class(), throttle_message=TOO_MANY_REQUESTS_MESSAGE)
        return self.render_to_response(context, status=429)

    def post(self, request, *args, **kwargs):
        if not allow("register-post", get_client_ip(request),
                     settings.REGISTER_MAX_ATTEMPTS_PER_IP, settings.ACCOUNT_RATE_WINDOW_SECONDS):
            return self._too_many()
        # Vérification des doublons et écriture dans la même transaction (SQLite « IMMEDIATE » : les
        # écritures sont sérialisées, deux inscriptions simultanées ne partagent pas une adresse).
        try:
            with transaction.atomic():
                return super().post(request, *args, **kwargs)
        except IntegrityError:
            form = self.form_class()
            return self.render_to_response(self.get_context_data(
                form=form, throttle_message="Ce compte vient d'être créé. Choisissez un autre nom d'utilisateur."))

    def form_valid(self, form):
        if not allow("register-done", get_client_ip(self.request),
                     settings.REGISTER_MAX_ACCOUNTS_PER_IP, settings.ACCOUNT_RATE_WINDOW_SECONDS):
            return self._too_many()
        user = form.save()
        login(self.request, user)
        response = HttpResponseRedirect(self._next_url() or resolve_url(settings.LOGIN_REDIRECT_URL))
        trust_device(response, user.get_username())
        return response


class ThrottledPasswordResetView(PasswordResetView):
    """
    « Mot de passe oublié » : même réponse que l'adresse soit connue ou non.

    Plafond par IP (429) et par adresse (au-delà, aucun e-mail n'est envoyé mais la page reste la même,
    pour ne rien révéler et ne pas inonder une boîte de réception).
    """

    template_name = "accounts/password_reset_form.html"
    email_template_name = "accounts/password_reset_email.txt"
    subject_template_name = "accounts/password_reset_subject.txt"

    def form_valid(self, form):
        window = settings.ACCOUNT_RATE_WINDOW_SECONDS
        if not allow("reset-ip", get_client_ip(self.request), settings.RESET_MAX_PER_IP, window):
            context = self.get_context_data(form=self.form_class(), throttle_message=TOO_MANY_REQUESTS_MESSAGE)
            return self.render_to_response(context, status=429)
        if not allow("reset-email", form.cleaned_data["email"].casefold(), settings.RESET_MAX_PER_EMAIL, window):
            return HttpResponseRedirect(self.get_success_url())
        if settings.SITE_URL:  # le lien envoyé ne dépend pas de l'en-tête Host de la requête
            parts = urlsplit(settings.SITE_URL)
            self.extra_email_context = {"domain": parts.netloc, "protocol": parts.scheme}
        return super().form_valid(form)
