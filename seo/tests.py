import json
import re
import struct
from unittest import mock
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import resolve, reverse

from language.config import PAGES

from . import meta

PASSWORD = "Mot-de-passe-solide-42"
SITEMAP_NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
FAKE_HTML = '<div class="tab-panel"><h1 class="section-title">Titre</h1><p>Contenu</p></div>'


def meta_robots(response):
    found = re.findall(r'<meta name="robots" content="([^"]+)"', response.content.decode())
    return found[0] if found else None


def json_ld(response):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', response.content.decode(), re.S)
    return [json.loads(block) for block in blocks]


@override_settings(PUBLIC_COURSES=False, SITE_URL="")
class PrivateSiteTests(TestCase):
    """Réglage par défaut : tout exige une connexion, rien n'est indexable."""

    def setUp(self):
        get_user_model().objects.create_user("lecteur", password=PASSWORD)

    def test_robots_txt_forbids_everything(self):
        response = self.client.get("/robots.txt")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/plain; charset=utf-8")
        self.assertEqual(response.content.decode(), "User-agent: *\nDisallow: /\n")

    def test_sitemap_does_not_exist(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 404)

    def test_every_response_is_noindex(self):
        paths = ["/robots.txt", "/sitemap.xml", "/healthz/", "/", "/language/css/", "/accounts/login/",
                 "/editor/codelab-js/", "/editor/api/codelab-js/projects/", "/populate-step/", "/n-existe-pas/"]
        for path in paths:
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path)["X-Robots-Tag"], "noindex, nofollow")

    def test_pages_still_require_a_login(self):
        for path in ("/", "/language/css/"):
            with self.subTest(path=path):
                self.assertRedirects(self.client.get(path), f"{reverse('login')}?next={path}", fetch_redirect_response=False)

    def test_login_page_is_noindex(self):
        self.assertEqual(meta_robots(self.client.get(reverse("login"))), "noindex, nofollow")

    def test_logged_in_pages_are_noindex_and_have_no_structured_data(self):
        self.client.login(username="lecteur", password=PASSWORD)
        with mock.patch("language.views.get_page_html", return_value=FAKE_HTML):
            for path in ("/", "/language/css/"):
                with self.subTest(path=path):
                    response = self.client.get(path)
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(meta_robots(response), "noindex, nofollow")
                    self.assertEqual(response["X-Robots-Tag"], "noindex, nofollow")
                    self.assertEqual(json_ld(response), [])

    def test_error_pages_are_noindex(self):
        response = self.client.get("/n-existe-pas/")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(meta_robots(response), "noindex, nofollow")


@override_settings(PUBLIC_COURSES=True, SITE_URL="")
class PublicSiteTests(TestCase):
    """DJANGO_PUBLIC_COURSES=1 : l'accueil et les cours sont publics et indexables ; le reste reste privé."""

    def setUp(self):
        patcher = mock.patch("language.views.get_page_html", return_value=FAKE_HTML)
        patcher.start()
        self.addCleanup(patcher.stop)

    # --- pages publiques ---------------------------------------------------------------------------
    def test_home_is_public_and_indexable(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(meta_robots(response), "index, follow, max-image-preview:large")
        self.assertNotIn("X-Robots-Tag", response)
        self.assertEqual([item["@type"] for item in json_ld(response)], ["WebSite"])
        html = response.content.decode()
        self.assertIn('<link rel="canonical" href="http://testserver/">', html)
        self.assertIn("<title>CodeLearn · Apprendre à coder, concrétiser vos idées</title>", html)

    def test_course_page_metadata(self):
        response = self.client.get("/language/css/")
        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        page = PAGES["css"]
        self.assertNotIn("X-Robots-Tag", response)
        self.assertIn(f"<title>{page.title} · {meta.SITE_NAME}</title>", html)
        self.assertIn(f'<meta name="description" content="{page.description}">', html)
        for expected in (
            '<link rel="canonical" href="http://testserver/language/css/">',
            f'<meta property="og:title" content="{page.title} · {meta.SITE_NAME}">',
            f'<meta property="og:description" content="{page.description}">',
            '<meta property="og:url" content="http://testserver/language/css/">',
            '<meta property="og:image" content="http://testserver/static/images/og-cover.png">',
            '<meta property="og:locale" content="fr_FR">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{page.title} · {meta.SITE_NAME}">',
        ):
            self.assertIn(expected, html)

    def test_course_structured_data(self):
        course, breadcrumb = json_ld(self.client.get("/language/css/"))
        self.assertEqual(course["@context"], "https://schema.org")
        self.assertEqual((course["@type"], course["name"], course["inLanguage"]), ("Course", PAGES["css"].title, "fr"))
        self.assertEqual(course["url"], "http://testserver/language/css/")
        self.assertEqual(course["provider"]["name"], meta.SITE_NAME)
        self.assertEqual(breadcrumb["@type"], "BreadcrumbList")
        self.assertEqual([item["position"] for item in breadcrumb["itemListElement"]], [1, 2])
        self.assertEqual(breadcrumb["itemListElement"][0]["item"], "http://testserver/")

    def test_course_page_offers_login_to_anonymous_visitors(self):
        html = self.client.get("/language/css/").content.decode()
        self.assertIn(f'href="{reverse("login")}"', html)
        self.assertNotIn(reverse("logout"), html)

    def test_anonymous_home_does_not_start_the_preparation(self):
        with mock.patch("webapp.views.stale_keys", return_value=["css"]):
            self.assertFalse(self.client.get("/").context["is_populating"])
            get_user_model().objects.create_user("lecteur", password=PASSWORD)
            self.client.login(username="lecteur", password=PASSWORD)
            self.assertTrue(self.client.get("/").context["is_populating"])

    # --- ce qui reste privé -------------------------------------------------------------------------
    def test_private_areas_stay_private(self):
        for path in ("/editor/codelab-js/", "/editor/codelab-py/", "/editor/codelab-ts/"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertRedirects(response, f"{reverse('login')}?next={path}", fetch_redirect_response=False)
                self.assertEqual(response["X-Robots-Tag"], "noindex, nofollow")
        for path in ("/editor/api/codelab-js/projects/", "/editor/api/load-monaco-config/", "/populate-step/?index=1"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path, HTTP_ACCEPT="application/json").status_code, 401)
        self.assertEqual(self.client.post("/editor/preview/", {"html": "x"}).status_code, 401)
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 302)
        self.assertIn("/login/", self.client.get(reverse("admin:index"))["Location"])

    def test_login_and_errors_stay_noindex(self):
        for path in ("/accounts/login/", "/n-existe-pas/", "/healthz/", "/robots.txt"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response["X-Robots-Tag"], "noindex, nofollow")
        self.assertEqual(meta_robots(self.client.get("/accounts/login/")), "noindex, nofollow")

    # --- robots.txt ---------------------------------------------------------------------------------
    def test_robots_txt_is_an_allowlist_that_hides_private_paths(self):
        text = self.client.get("/robots.txt").content.decode()
        self.assertEqual(text, "User-agent: *\nAllow: /$\nAllow: /language/\nDisallow: /\n\n"
                               "Sitemap: http://testserver/sitemap.xml\n")
        from django.conf import settings
        for secret in (settings.ADMIN_URL.strip("/"), "editor", "accounts"):
            self.assertNotIn(secret, text)  # le chemin de l'administration ne doit être écrit nulle part

    def test_robots_rules_match_the_sitemap(self):
        parser = RobotFileParser()
        parser.parse(self.client.get("/robots.txt").content.decode().splitlines())
        for key in PAGES:
            with self.subTest(key=key):
                self.assertTrue(parser.can_fetch("*", reverse(key)))
        for path in ("/editor/codelab-js/", "/accounts/login/", "/populate-step/", "/healthz/", reverse("admin:index")):
            with self.subTest(path=path):
                self.assertFalse(parser.can_fetch("*", path))

    # --- sitemap.xml --------------------------------------------------------------------------------
    def test_sitemap_lists_home_and_every_course_once(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/xml")
        self.assertIn("noindex", response["X-Robots-Tag"])  # l'en-tête posé par Django lui-même est conservé
        urls = ElementTree.fromstring(response.content).findall("s:url", SITEMAP_NS)
        locs = [url.find("s:loc", SITEMAP_NS).text for url in urls]
        self.assertEqual(locs, ["http://testserver/"] + [f"http://testserver{reverse(key)}" for key in PAGES])
        self.assertEqual(len(set(locs)), len(locs))
        for url in urls:
            self.assertRegex(url.find("s:lastmod", SITEMAP_NS).text, r"^\d{4}-\d{2}-\d{2}")

    def test_every_sitemap_url_is_a_public_route(self):
        locs = [u.find("s:loc", SITEMAP_NS).text for u in
                ElementTree.fromstring(self.client.get("/sitemap.xml").content).findall("s:url", SITEMAP_NS)]
        for loc in locs:
            with self.subTest(loc=loc):
                func = resolve(loc.removeprefix("http://testserver")).func
                self.assertTrue(getattr(func, "is_public_if_courses_open", False))

    def test_site_url_overrides_the_request_host(self):
        with override_settings(SITE_URL="https://cours.example.com"):
            self.assertIn("Sitemap: https://cours.example.com/sitemap.xml", self.client.get("/robots.txt").content.decode())
            sitemap = self.client.get("/sitemap.xml").content.decode()
            self.assertIn("<loc>https://cours.example.com/</loc>", sitemap)
            self.assertNotIn("testserver", sitemap)
            html = self.client.get("/language/css/").content.decode()
            self.assertIn('<link rel="canonical" href="https://cours.example.com/language/css/">', html)
            self.assertIn('content="https://cours.example.com/static/images/og-cover.png"', html)
            self.assertEqual(json_ld(self.client.get("/language/css/"))[0]["url"], "https://cours.example.com/language/css/")


class MetaTests(SimpleTestCase):
    def test_json_ld_cannot_close_the_script_tag(self):
        text = meta._json_ld({"@type": "Course", "name": "</script><script>alert(1)</script> & co"})
        self.assertNotIn("<", text)
        self.assertNotIn(">", text)
        self.assertNotIn("&", text)
        self.assertEqual(json.loads(text)["name"], "</script><script>alert(1)</script> & co")  # contenu intact

    def test_open_graph_image_is_a_1200_by_630_png(self):
        path = finders.find(meta.OG_IMAGE)
        self.assertIsNotNone(path)
        with open(path, "rb") as file:
            header = file.read(24)
        self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", header[16:24]), meta.OG_IMAGE_SIZE)
