"""sitemap.xml : l'accueil et les pages de cours (les seules pages publiques)."""

from datetime import datetime, timezone
from types import SimpleNamespace
from urllib.parse import urlsplit

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from language.config import PAGES
from language.services import TOPICS_DIR

HOME = "index"


def _modified(file: str):
    try:
        return datetime.fromtimestamp((TOPICS_DIR / file).stat().st_mtime, tz=timezone.utc)
    except OSError:
        return None


class CourseSitemap(Sitemap):
    """``lastmod`` = date du fichier Markdown du cours ; celle de l'accueil = le cours modifié le plus récemment."""

    def items(self):
        return [HOME, *PAGES]

    def location(self, key):
        return reverse(HOME if key == HOME else key)

    def lastmod(self, key):
        if key != HOME:
            return _modified(PAGES[key].file)
        dates = [d for d in (_modified(page.file) for page in PAGES.values()) if d]
        return max(dates) if dates else None

    def get_urls(self, page=1, site=None, protocol=None):
        if settings.SITE_URL:  # adresse canonique imposée : même domaine et même schéma que les liens canoniques
            parts = urlsplit(settings.SITE_URL)
            site, protocol = SimpleNamespace(domain=parts.netloc), parts.scheme
        return super().get_urls(page=page, site=site, protocol=protocol)
