"""Prépare à l'avance le HTML des pages de cours (à lancer à chaque déploiement)."""

from django.core.management.base import BaseCommand

from language.config import PAGE_CONFIG
from language.services import get_page_html, stale_keys


class Command(BaseCommand):
    help = (
        "Convertit les cours Markdown en HTML et les enregistre en base. Sans cette commande, la première visite "
        "de chaque page (≈ 1,5 s, jusqu'à plusieurs secondes pour les plus gros cours) fait la conversion."
    )

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true", help="Régénère toutes les pages, même à jour.")

    def handle(self, *args, **options):
        keys = list(PAGE_CONFIG) if options["force"] else stale_keys()
        for number, key in enumerate(keys, start=1):
            get_page_html(key, force=options["force"])
            self.stdout.write(f"[{number}/{len(keys)}] {key}")
        self.stdout.write(self.style.SUCCESS(
            f"{len(keys)} page(s) préparée(s), {len(PAGE_CONFIG) - len(keys)} déjà à jour." if keys
            else "Toutes les pages sont déjà à jour."
        ))
