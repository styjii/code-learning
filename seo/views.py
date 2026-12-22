from django.conf import settings
from django.contrib.auth.decorators import login_not_required
from django.contrib.sitemaps.views import sitemap
from django.http import Http404, HttpResponse
from django.urls import reverse
from django.views.decorators.cache import cache_control
from django.views.decorators.http import require_safe

from .meta import absolute_url
from .sitemaps import CourseSitemap


@login_not_required
@require_safe
@cache_control(max_age=3600, public=True)
def robots_txt(request):
    """
    Liste blanche : tout est interdit sauf les pages publiques (accueil, cours). Le chemin de l'administration,
    des éditeurs ou de la connexion n'est donc écrit nulle part. ``Allow`` précède ``Disallow`` (les robots qui
    lisent dans l'ordre s'arrêtent à la première règle qui correspond) ; « $ » (fin d'adresse) vise l'accueil seul.
    """
    lines = ["User-agent: *"]
    if settings.PUBLIC_COURSES:
        lines += ["Allow: /$", "Allow: /language/", "Disallow: /", "",
                  f"Sitemap: {absolute_url(request, reverse('sitemap'))}"]
    else:
        lines += ["Disallow: /"]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain; charset=utf-8")


@login_not_required
@require_safe
def sitemap_xml(request):
    """404 tant que le site est privé : il n'y a alors aucune page publique à lister."""
    if not settings.PUBLIC_COURSES:
        raise Http404("sitemap indisponible : le site n'est pas public")
    return sitemap(request, sitemaps={"courses": CourseSitemap})
