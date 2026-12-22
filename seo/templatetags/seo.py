from django import template

register = template.Library()


@register.inclusion_tag("seo/meta.html", takes_context=True)
def seo_meta(context):
    """Balises de référencement de la page : variable ``seo`` du contexte (voir ``seo.meta.build``), si elle existe.

    Sans ``seo`` (connexion, éditeurs, pages d'erreur…), seule la balise « noindex » est écrite : le gabarit
    n'a besoin ni de la requête ni de la base, il reste donc utilisable par la page d'erreur 500.
    """
    return {"seo": context.get("seo")}
