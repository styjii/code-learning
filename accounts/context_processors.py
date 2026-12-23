from django.conf import settings


def registration(request):
    """``registration_open`` : affiche ou masque les liens « Créer un compte »."""
    return {"registration_open": settings.REGISTRATION_OPEN}
