"""
Réglages Django du projet.

Toutes les valeurs sensibles ou propres à l'environnement viennent du fichier ``.env``
(voir ``.env.example``) ou des variables d'environnement.
"""

import os
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import django
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

# Les variables déjà présentes dans l'environnement restent prioritaires sur le fichier.
load_dotenv(BASE_DIR / ".env")


def env_bool(name: str, default: bool = False) -> bool:
    value = os.environ.get(name, "").strip().lower()
    return default if value == "" else value in {"1", "true", "yes", "on"}


def env_list(name: str) -> list:
    return [item.strip() for item in os.environ.get(name, "").split(",") if item.strip()]


def env_int(name: str, default: int) -> int:
    try:
        return int(os.environ.get(name, "").strip() or default)
    except ValueError:
        raise ImproperlyConfigured(f"{name} doit être un nombre entier.")


# ---------------------------------------------------------------------------
# Sécurité
# ---------------------------------------------------------------------------
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "").strip()
if not SECRET_KEY:
    raise ImproperlyConfigured(
        "DJANGO_SECRET_KEY est absent. Copiez .env.example vers .env et renseignez la clé secrète."
    )

DEBUG = env_bool("DJANGO_DEBUG", False)

ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS")
if not DEBUG and not ALLOWED_HOSTS:
    raise ImproperlyConfigured("DJANGO_ALLOWED_HOSTS est obligatoire lorsque DJANGO_DEBUG=0.")

CSRF_TRUSTED_ORIGINS = env_list("DJANGO_CSRF_TRUSTED_ORIGINS")

# HTTPS : actif par défaut en production
HTTPS = env_bool("DJANGO_HTTPS", not DEBUG)
SESSION_COOKIE_SECURE = HTTPS
CSRF_COOKIE_SECURE = HTTPS
# HSTS « preload » (liste des navigateurs) : engagement long et difficile à annuler, à décider soi-même au moment
# voulu. On écarte donc ce seul avertissement de « check --deploy », pour que la CI échoue sur tous les autres.
SILENCED_SYSTEM_CHECKS = ["security.W021"]
SECURE_SSL_REDIRECT = HTTPS
SECURE_REDIRECT_EXEMPT = [r"^healthz/$"]  # sonde de santé (webapp.views.health) : jamais redirigée
SECURE_HSTS_SECONDS = env_int("DJANGO_HSTS_SECONDS", 0) if HTTPS else 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = SECURE_HSTS_SECONDS > 0
BEHIND_PROXY = env_bool("DJANGO_BEHIND_PROXY", False)
if BEHIND_PROXY:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Noms de cookies propres à ce projet. Les cookies sont isolés par hôte et NON par port : sans nom dédié, ce projet
# (HTTPS, cookies « Secure ») et d'autres projets Django en HTTP sur la même IP se disputeraient « csrftoken » et
# « sessionid ». Un cookie « Secure » n'est jamais envoyé en HTTP et ne peut pas y être écrasé : les formulaires des
# autres projets échoueraient alors avec « CSRF cookie not set ». Si vous renommez le cookie CSRF, adaptez aussi
# editor/static/editor/js/utils/csrf.js.
CSRF_COOKIE_NAME = "cl_csrftoken"
SESSION_COOKIE_NAME = "cl_sessionid"
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_AGE = env_int("DJANGO_SESSION_HOURS", 168) * 3600
CSRF_COOKIE_SAMESITE = "Lax"  # lisible par le JavaScript de l'éditeur (CSRF_COOKIE_HTTPONLY=False)
X_FRAME_OPTIONS = "DENY"

# Isole le groupe de navigation de l'application : une page d'une autre origine qui l'ouvre (window.open)
# ou qui est ouverte par elle n'obtient pas de référence window.opener (fuites inter-origines, XS-Leaks).
# Valeur par défaut de Django, explicite ici pour qu'elle ne change pas sans qu'on s'en aperçoive.
# Attention : le navigateur ne l'applique que sur une origine fiable (HTTPS ou localhost/127.0.0.1) ;
# en HTTP sur une adresse du réseau local il l'ignore et l'écrit dans la console. Voir README : « HTTPS en développement ».
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"

# ---------------------------------------------------------------------------
# Authentification : toute route exige une connexion (StrictLoginRequiredMiddleware, accounts/middleware.py)
#   - page sans connexion  -> redirection vers LOGIN_URL ;
#   - API / JSON sans connexion -> 401 (au lieu d'une redirection ou d'un 403).
# ---------------------------------------------------------------------------
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "index"
LOGOUT_REDIRECT_URL = "login"
# Limitation des tentatives (voir accounts/throttle.py). Trois compteurs complémentaires :
#   - par (IP, identifiant)  : LOGIN_MAX_ATTEMPTS, strict ;
#   - par IP, tous identifiants confondus : LOGIN_MAX_ATTEMPTS_PER_IP (« password spraying ») ;
#   - par identifiant, toutes IP confondues : LOGIN_MAX_ATTEMPTS_PER_USERNAME (attaque distribuée).
LOGIN_MAX_ATTEMPTS = env_int("DJANGO_LOGIN_MAX_ATTEMPTS", 5)
LOGIN_MAX_ATTEMPTS_PER_IP = env_int("DJANGO_LOGIN_MAX_ATTEMPTS_PER_IP", 20)
LOGIN_MAX_ATTEMPTS_PER_USERNAME = env_int("DJANGO_LOGIN_MAX_ATTEMPTS_PER_USERNAME", 20)
LOGIN_LOCKOUT_SECONDS = env_int("DJANGO_LOGIN_LOCKOUT_SECONDS", 300)  # 5 minutes
# Durée de validité du cookie « appareil de confiance » posé après une connexion réussie.
LOGIN_TRUSTED_DEVICE_DAYS = env_int("DJANGO_LOGIN_TRUSTED_DEVICE_DAYS", 30)

# Inscription publique, réinitialisation du mot de passe et leurs plafonds (voir accounts/views.py).
REGISTRATION_OPEN = env_bool("DJANGO_REGISTRATION_OPEN", True)
REGISTER_MAX_ATTEMPTS_PER_IP = env_int("DJANGO_REGISTER_MAX_ATTEMPTS_PER_IP", 30)  # envois du formulaire
REGISTER_MAX_ACCOUNTS_PER_IP = env_int("DJANGO_REGISTER_MAX_ACCOUNTS_PER_IP", 5)   # comptes créés
RESET_MAX_PER_IP = env_int("DJANGO_RESET_MAX_PER_IP", 10)
RESET_MAX_PER_EMAIL = env_int("DJANGO_RESET_MAX_PER_EMAIL", 3)
ACCOUNT_RATE_WINDOW_SECONDS = env_int("DJANGO_ACCOUNT_RATE_WINDOW_SECONDS", 3600)
PASSWORD_RESET_TIMEOUT = env_int("DJANGO_RESET_LINK_MINUTES", 60) * 60  # validité du lien envoyé

# Adresse IP réelle du client derrière un proxy inverse (voir accounts/netutils.py).
# Les en-têtes de proxy ne sont lus que si DJANGO_BEHIND_PROXY=1 ET si la connexion TCP vient
# d'un proxy de confiance : DJANGO_TRUSTED_PROXIES (IP ou réseaux CIDR, séparés par des virgules).
# Vide = loopback + réseaux privés (cas courant : nginx sur la même machine ou en conteneur).
TRUSTED_PROXIES = env_list("DJANGO_TRUSTED_PROXIES")
# En-tête portant l'IP du client : X-Forwarded-For (liste), ou X-Real-IP / CF-Connecting-IP (valeur unique).
PROXY_IP_HEADER = os.environ.get("DJANGO_PROXY_IP_HEADER", "").strip() or "X-Forwarded-For"

# ---------------------------------------------------------------------------
# Administration Django : chemin d'accès
#
# Le site d'administration n'est PAS servi sous « /admin/ », le premier chemin que les robots essaient. Son chemin
# se règle à UN seul endroit, DJANGO_ADMIN_URL (.env), lu ici dans ADMIN_URL et utilisé par config/urls.py.
# Les liens de l'admin, les redirections et reverse("admin:...") en découlent : changer la valeur suffit.
#
# Ce n'est qu'une réduction de visibilité (« security through obscurity »). Elle ne remplace NI l'authentification,
# NI les permissions, NI la protection CSRF, NI la limitation des tentatives de connexion, qui restent actives.
# ---------------------------------------------------------------------------
ADMIN_URL_MIN_LENGTH = 8  # caractères, « / » exclus
ADMIN_URL_SEGMENT = re.compile(r"[A-Za-z0-9_-]+")
# Noms trop prévisibles. Comparés segment par segment, sans casse, ni chiffres, ni « - » / « _ » :
# « Admin », « admin2024 » et « back-office » sont donc refusés comme « admin » et « backoffice ».
ADMIN_URL_FORBIDDEN = frozenset({
    "admin", "admins", "administrator", "administrators", "administration", "administrateur", "administrateurs",
    "dashboard", "backoffice", "backend", "manage", "manager", "management", "gestion", "root", "superuser",
    "staff", "login", "signin", "panel", "cpanel", "control", "controlpanel", "console", "django", "djangoadmin",
    "wpadmin", "wplogin", "secure", "private", "secret", "portal", "portail",
})
# Premiers segments déjà pris par les routes de l'application : l'admin y serait masqué (ou les masquerait).
# Un test (accounts/tests.py) vérifie que cette liste suit config/urls.py.
ADMIN_URL_RESERVED = frozenset({
    "accounts", "language", "editor", "populate-step", "static", "healthz", "robots.txt", "sitemap.xml",
})
# Valeur de développement (DEBUG=1 uniquement) : en production, DJANGO_ADMIN_URL est obligatoire, car une valeur
# écrite dans le dépôt n'est un secret pour personne.
ADMIN_URL_DEV_DEFAULT = "espace-cl-dev"


def normalize_admin_url(raw: str) -> str:
    """``" /Gestion-x7k2/ "`` -> ``"Gestion-x7k2/"`` : sans « / » initial, avec « / » final (attendu par ``path()``)."""
    value = (raw or "").strip().strip("/")
    segments = value.split("/")
    if not value or not all(ADMIN_URL_SEGMENT.fullmatch(segment) for segment in segments):
        raise ImproperlyConfigured(
            "DJANGO_ADMIN_URL ne peut contenir que des lettres, des chiffres, « - » et « _ », "
            "avec « / » pour séparer des segments non vides."
        )
    for segment in segments:
        if re.sub(r"[\d_-]", "", segment.lower()) in ADMIN_URL_FORBIDDEN:
            raise ImproperlyConfigured(
                f"DJANGO_ADMIN_URL : « {segment} » est un nom trop prévisible (admin, dashboard, gestion…). "
                "Choisissez une valeur aléatoire."
            )
    if segments[0].lower() in ADMIN_URL_RESERVED:
        raise ImproperlyConfigured(
            f"DJANGO_ADMIN_URL ne peut pas commencer par « {segments[0]} » : ce chemin est déjà utilisé par l'application."
        )
    if len(value.replace("/", "")) < ADMIN_URL_MIN_LENGTH:
        raise ImproperlyConfigured(
            f"DJANGO_ADMIN_URL doit contenir au moins {ADMIN_URL_MIN_LENGTH} caractères (« {value} » est trop court). "
            "Exemple de valeur aléatoire : python -c \"import secrets; print(secrets.token_urlsafe(9))\""
        )
    return value + "/"


_admin_url = os.environ.get("DJANGO_ADMIN_URL", "").strip()
if not _admin_url:
    if not DEBUG:
        raise ImproperlyConfigured(
            "DJANGO_ADMIN_URL est obligatoire lorsque DJANGO_DEBUG=0 : chemin non prévisible de l'administration "
            "(ex. DJANGO_ADMIN_URL=q7Zk-m2Xv9Lp). Voir README, « Configuration »."
        )
    _admin_url = ADMIN_URL_DEV_DEFAULT
ADMIN_URL = normalize_admin_url(_admin_url)

# ---------------------------------------------------------------------------
# Publication et référencement (app « seo »)
#
# Par défaut TOUT le site exige une connexion : aucune page n'est indexable, robots.txt interdit tout et chaque
# réponse porte « X-Robots-Tag: noindex ». DJANGO_PUBLIC_COURSES=1 ouvre en lecture, SANS connexion, l'accueil et
# les pages de cours : elles deviennent indexables (métadonnées, données structurées, sitemap.xml). Les éditeurs,
# l'API, l'aperçu, l'administration et la connexion restent privés ou non indexés dans tous les cas.
# C'est un choix de produit : n'activez ce réglage que si le contenu des cours peut être public.
# ---------------------------------------------------------------------------
PUBLIC_COURSES = env_bool("DJANGO_PUBLIC_COURSES", False)


def normalize_site_url(raw: str) -> str:
    """``" https://Cours.example.com/ "`` -> ``"https://cours.example.com"`` ; ``""`` = déduit de chaque requête."""
    value = (raw or "").strip().rstrip("/")
    if not value:
        return ""
    parts = urlsplit(value)
    if parts.scheme not in ("http", "https") or not parts.netloc or parts.path or parts.query or parts.fragment:
        raise ImproperlyConfigured(
            "DJANGO_SITE_URL doit être une adresse sans chemin, ex. https://cours.example.com (schéma http ou https)."
        )
    return f"{parts.scheme}://{parts.netloc.lower()}"


# Adresse publique canonique (liens canoniques, Open Graph, sitemap). À renseigner dès que le site répond sous
# plusieurs noms (www et domaine nu) : sinon chaque nom aurait ses propres adresses « canoniques ».
SITE_URL = normalize_site_url(os.environ.get("DJANGO_SITE_URL", ""))

# ---------------------------------------------------------------------------
# Journaux : sans cette configuration, Django n'écrit AUCUNE erreur 500 sur la console quand DEBUG=0.
# Tout sort sur la sortie d'erreur (stderr), que gunicorn / systemd / Docker collectent.
# ---------------------------------------------------------------------------
LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
LOG_LEVEL = (os.environ.get("DJANGO_LOG_LEVEL", "").strip() or "INFO").upper()
if LOG_LEVEL not in LOG_LEVELS:
    raise ImproperlyConfigured(f"DJANGO_LOG_LEVEL doit valoir l'une de ces valeurs : {', '.join(LOG_LEVELS)}.")
if sys.argv[1:2] == ["test"]:
    LOG_LEVEL = "CRITICAL"  # les erreurs 4xx/5xx provoquées exprès par les tests ne doivent pas polluer leur sortie

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {"standard": {"format": "{asctime} {levelname} {name} {message}", "style": "{"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "standard"}},
    "root": {"handlers": ["console"], "level": "WARNING"},
    "loggers": {
        # Erreurs 5xx (avec trace), avertissements de sécurité, 4xx ; « django.server » garde sa configuration.
        "django": {"handlers": ["console"], "level": LOG_LEVEL, "propagate": False},
        **{app: {"handlers": ["console"], "level": LOG_LEVEL, "propagate": False}
           for app in ("accounts", "editor", "language", "webapp", "seo")},
    },
}

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
    "rest_framework",
    "webapp",
    "accounts",
    "language",
    "editor",
    "seo",
]

MIDDLEWARE = [
    # Compression : une page de cours pèse jusqu'à 4 Mo de HTML (≈ 600 Ko en gzip). En premier : elle compresse la réponse finale.
    "django.middleware.gzip.GZipMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "seo.middleware.RobotsTagMiddleware",  # avant l'authentification : « noindex » aussi sur les redirections de connexion
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "accounts.middleware.StrictLoginRequiredMiddleware",  # après AuthenticationMiddleware : refus par défaut
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # base.html et partials partagés
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "accounts.context_processors.registration",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# ---------------------------------------------------------------------------
# Cache Django : stocke les compteurs de tentatives de connexion.
# Il doit être PARTAGÉ entre tous les processus (sinon chaque worker a son propre compteur
# et la limite est multipliée par leur nombre) et offrir un incr() atomique.
#   DJANGO_CACHE_URL=redis://127.0.0.1:6379/1          (recommandé ; pip install redis)
#   DJANGO_CACHE_URL=memcached://127.0.0.1:11211        (pip install pymemcache)
#   vide = mémoire locale : acceptable en développement, un seul processus.
# ---------------------------------------------------------------------------
def cache_from_url(url: str) -> dict:
    url = (url or "").strip()
    if not url:
        return {"BACKEND": "django.core.cache.backends.locmem.LocMemCache", "LOCATION": "code-learning"}
    scheme, _, rest = url.partition("://")
    if scheme in ("redis", "rediss"):
        return {"BACKEND": "django.core.cache.backends.redis.RedisCache", "LOCATION": url,
                "KEY_PREFIX": "code-learning"}
    if scheme == "memcached" and rest:
        return {"BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
                "LOCATION": [host.strip() for host in rest.split(",") if host.strip()],
                "KEY_PREFIX": "code-learning"}
    raise ImproperlyConfigured("DJANGO_CACHE_URL doit commencer par redis://, rediss:// ou memcached://.")


CACHES = {"default": cache_from_url(os.environ.get("DJANGO_CACHE_URL", ""))}

# SQLite. DJANGO_DB_PATH place la base hors du dossier du code (production : dossier de données dédié, sauvegardé).
# Réglages recommandés par Django pour SQLite avec plusieurs processus : journal WAL (lectures et écriture
# simultanées), attente de 20 s sur un verrou au lieu d'échouer, transactions d'écriture « IMMEDIATE ».
_db_path = os.environ.get("DJANGO_DB_PATH", "").strip()
DB_PATH = Path(_db_path).expanduser() if _db_path else BASE_DIR / "db.sqlite3"
if _db_path and not DB_PATH.parent.is_dir():
    raise ImproperlyConfigured(f"DJANGO_DB_PATH : le dossier {DB_PATH.parent} n'existe pas.")

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": DB_PATH,
        "OPTIONS": {
            "timeout": 20,
            "transaction_mode": "IMMEDIATE",
            "init_command": "PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;",
        },
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ---------------------------------------------------------------------------
# E-mail (réinitialisation du mot de passe). Sans DJANGO_EMAIL_HOST : en développement, les messages
# s'affichent dans la console ; en production, envoi SMTP vers localhost (jamais de lien dans les journaux).
# ---------------------------------------------------------------------------
DEFAULT_FROM_EMAIL = os.environ.get("DJANGO_DEFAULT_FROM_EMAIL", "").strip() or "webmaster@localhost"


def email_config() -> tuple:
    """(backend, options SMTP) d'après l'environnement."""
    host = os.environ.get("DJANGO_EMAIL_HOST", "").strip()
    if not host and DEBUG:
        return "django.core.mail.backends.console.EmailBackend", {}
    return "django.core.mail.backends.smtp.EmailBackend", {
        "host": host or "localhost",
        "port": env_int("DJANGO_EMAIL_PORT", 587 if host else 25),
        "username": os.environ.get("DJANGO_EMAIL_HOST_USER", "").strip(),
        "password": os.environ.get("DJANGO_EMAIL_HOST_PASSWORD", ""),
        "use_tls": env_bool("DJANGO_EMAIL_USE_TLS", bool(host)),
        "timeout": 10,
    }


_email_backend, _email_options = email_config()
if django.VERSION >= (6, 1):
    MAILERS = {"default": {"BACKEND": _email_backend, "OPTIONS": _email_options}}
else:  # Django 5.x et 6.0
    EMAIL_BACKEND = _email_backend
    _EMAIL_NAMES = {"host": "EMAIL_HOST", "port": "EMAIL_PORT", "username": "EMAIL_HOST_USER",
                    "password": "EMAIL_HOST_PASSWORD", "use_tls": "EMAIL_USE_TLS", "timeout": "EMAIL_TIMEOUT"}
    globals().update({_EMAIL_NAMES[key]: value for key, value in _email_options.items()})

LANGUAGE_CODE = "fr"
TIME_ZONE = "Indian/Antananarivo"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [
    BASE_DIR / "static",
    BASE_DIR / "webapp" / "static",
    BASE_DIR / "language" / "static",
    BASE_DIR / "editor" / "static",
]

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---------------------------------------------------------------------------
# API REST : réservée aux utilisateurs connectés, JSON uniquement.
# SessionAuthentication401 : un anonyme reçoit 401 (et non 403) ; le middleware ci-dessus le refuse déjà
# avant la vue, ces réglages DRF sont la seconde barrière.
# ---------------------------------------------------------------------------
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["accounts.authentication.SessionAuthentication401"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
}

# ---------------------------------------------------------------------------
# Import .zip de l'éditeur : plafonds contre les archives piégées (« zip bombs »)
# ---------------------------------------------------------------------------
EDITOR_ZIP_MAX_UPLOAD_BYTES = env_int("EDITOR_ZIP_MAX_UPLOAD_KB", 5 * 1024) * 1024   # fichier envoyé
EDITOR_ZIP_MAX_ENTRIES = env_int("EDITOR_ZIP_MAX_ENTRIES", 100)                       # fichiers dans l'archive
EDITOR_ZIP_MAX_FILE_BYTES = env_int("EDITOR_ZIP_MAX_FILE_KB", 1024) * 1024            # un fichier décompressé
EDITOR_ZIP_MAX_TOTAL_BYTES = env_int("EDITOR_ZIP_MAX_TOTAL_KB", 5 * 1024) * 1024      # total décompressé
