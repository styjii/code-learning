"""``X-Robots-Tag: noindex`` sur toute réponse, sauf sur les pages que leur vue déclare indexables."""


class RobotsTagMiddleware:
    """
    Refus d'indexation par défaut (défense en profondeur, en plus de ``robots.txt`` et de la balise ``<meta>``) :
    il couvre aussi ce qui n'est pas du HTML (JSON de l'API, aperçus, archives) et les redirections de connexion.

    Une page publique se déclare indexable avec ``seo.meta.build()``, qui pose ``request.seo_indexable``.
    Une vue qui définit elle-même l'en-tête (``sitemap.xml``) est laissée telle quelle.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if not getattr(request, "seo_indexable", False) and "X-Robots-Tag" not in response:
            response["X-Robots-Tag"] = "noindex, nofollow"
        return response
