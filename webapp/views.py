import logging

from django.conf import settings
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_safe

from accounts.decorators import api_endpoint, public_endpoint, public_if_courses_open
from language.catalog import grouped_catalog
from language.services import stale_keys
from .home import home_context
from .services import process_language_entry
from seo import meta as seo_meta

logger = logging.getLogger(__name__)

HOME_TITLE = "CodeLearn · Apprendre à coder, concrétiser vos idées"
HOME_DESCRIPTION = ("CodeLearn : des cours, exercices et projets de programmation en français, "
                    "avec un éditeur en ligne pour pratiquer.")


@api_endpoint  # sans connexion : 401 JSON (appelé par fetch), pas de redirection
@require_GET
def populate_step(request):
    """Prépare une page de cours (l'indice est donné par ?index=)."""
    try:
        index = int(request.GET.get("index", -1))
    except ValueError:
        return JsonResponse({"status": "error", "message": "index invalide"}, status=400)

    try:
        return JsonResponse(process_language_entry(index))
    except Exception as error:  # noqa: BLE001
        # La cause (chemins, SQL…) va dans les journaux ; le client n'en voit le détail qu'en développement.
        logger.exception("Préparation de la page de cours impossible (index=%s)", index)
        message = str(error) if settings.DEBUG else "Erreur interne : consultez les journaux du serveur."
        return JsonResponse({"status": "error", "message": message}, status=500)


@public_if_courses_open
def index(request):
    """Accueil : catalogue des cours + préparation du contenu si nécessaire."""
    catalog = grouped_catalog()
    return render(request, "webapp/index.html", {
        "catalog": catalog,
        "total_pages": sum(len(group["pages"]) for group in catalog),
        # Seul un utilisateur connecté peut lancer la préparation (populate_step exige une connexion) ;
        # pour un visiteur anonyme, chaque page se prépare de toute façon à la demande.
        "is_populating": request.user.is_authenticated and bool(stale_keys()),
        "seo": seo_meta.build(request, title=HOME_TITLE, description=HOME_DESCRIPTION, path=request.path,
                              structured=[seo_meta.website_data(request)]),
        **home_context(),
    })


@public_endpoint
@never_cache
@require_safe
def health(request):
    """Sonde de santé (équilibreur, supervision) : 200 si la base répond, 503 sinon. Sans connexion, sans redirection HTTPS."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except Exception:  # noqa: BLE001
        logger.exception("Sonde de santé : base de données inaccessible")
        return JsonResponse({"status": "error"}, status=503)
    return JsonResponse({"status": "ok"})
