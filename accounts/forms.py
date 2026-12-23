"""Formulaires d'inscription (la connexion et la réinitialisation utilisent ceux de Django)."""

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

DUPLICATE_EMAIL_MESSAGE = "Un compte utilise déjà cette adresse e-mail."


class RegistrationForm(UserCreationForm):
    """
    Création d'un compte ordinaire : identifiant, e-mail (indispensable à la réinitialisation) et mot de passe.

    Seuls ces champs sont lus : « is_staff », « is_superuser », etc. envoyés par le client sont ignorés.
    L'unicité de l'identifiant (sans tenir compte de la casse) et les règles ``AUTH_PASSWORD_VALIDATORS``
    viennent de ``UserCreationForm``.
    """

    email = forms.EmailField(
        label="Adresse e-mail", max_length=254,
        widget=forms.EmailInput(attrs={"autocomplete": "email"}),
    )

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ("username", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        if get_user_model()._default_manager.filter(email__iexact=email).exists():
            raise forms.ValidationError(DUPLICATE_EMAIL_MESSAGE)
        return email
