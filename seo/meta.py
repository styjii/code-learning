"""Métadonnées d'une page publique : balises Open Graph / Twitter, lien canonique, données structurées (JSON-LD)."""

import json

from django.conf import settings
from django.templatetags.static import static
from django.utils.safestring import mark_safe

SITE_NAME = "Langage Learning"
OG_IMAGE = "images/og-cover.png"  # 1200 x 630 : format des aperçus de liens (Facebook, X, LinkedIn, Slack…)
OG_IMAGE_SIZE = (1200, 630)
OG_IMAGE_ALT = f"{SITE_NAME} : apprendre à programmer, en français"


def site_base(request) -> str:
    """``https://cours.example.com`` : DJANGO_SITE_URL s'il est défini, sinon l'adresse de la requête."""
    return settings.SITE_URL or f"{request.scheme}://{request.get_host()}"


def absolute_url(request, path: str) -> str:
    return path if path.startswith(("http://", "https://")) else site_base(request) + path


def _json_ld(data: dict) -> str:
    """JSON-LD sûr dans une balise ``<script>`` : « < », « > » et « & » sont échappés (pas de fermeture de balise)."""
    text = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False, separators=(",", ":"))
    return mark_safe(text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026"))


def build(request, *, title: str, description: str, path: str | None = None, kind: str = "website",
          structured: list | None = None) -> dict:
    """
    Métadonnées d'une page destinée à être publique ; à passer au gabarit sous le nom ``seo``.

    La page n'est indexable que si DJANGO_PUBLIC_COURSES est actif (sinon elle exige une connexion et reste
    ``noindex``). ``structured`` : données structurées (dictionnaires schema.org), publiées seulement si indexable.
    Les fonctions de ce module qui reçoivent ``request`` le font pour construire des adresses absolues.
    """
    indexable = bool(settings.PUBLIC_COURSES)
    request.seo_indexable = indexable
    canonical = absolute_url(request, path or request.path)
    return {
        "title": title,
        "description": description,
        "canonical": canonical,
        "type": kind,
        "site_name": SITE_NAME,
        "locale": "fr_FR",
        "image": absolute_url(request, static(OG_IMAGE)),
        "image_width": OG_IMAGE_SIZE[0],
        "image_height": OG_IMAGE_SIZE[1],
        "image_alt": OG_IMAGE_ALT,
        "indexable": indexable,
        "jsonld": [_json_ld(item) for item in (structured or [])] if indexable else [],
    }


def organization(request) -> dict:
    return {"@type": "Organization", "name": SITE_NAME, "url": site_base(request) + "/"}


def website_data(request) -> dict:
    return {"@type": "WebSite", "name": SITE_NAME, "url": site_base(request) + "/", "inLanguage": "fr"}


def course_data(request, *, name: str, description: str, url: str) -> list:
    """Un cours (schema.org/Course) et son fil d'Ariane (BreadcrumbList : Accueil > cours)."""
    home = site_base(request) + "/"
    return [
        {"@type": "Course", "name": name, "description": description, "url": url, "inLanguage": "fr",
         "isAccessibleForFree": True, "provider": organization(request)},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": home},
            {"@type": "ListItem", "position": 2, "name": name, "item": url},
        ]},
    ]
