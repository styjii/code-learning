# Avant de commencer : mode d'emploi du cours

*Module d'apprentissage détaillé, rédigé section par section à partir du plan fourni (Django 6.1, octobre 2026)*

**À qui s'adresse ce cours ?** À toute personne qui connaît les bases de Python (variables, fonctions, classes, modules, exceptions, compréhensions de listes, annotations de types) et qui veut apprendre à construire, tester et déployer des applications web professionnelles avec Django.

**Fil rouge.** Tous les exemples s'appuient sur un même projet en français : un **blog** (articles, catégories, commentaires) et une **boutique** (produits, commandes). Vous retrouverez donc toujours les mêmes noms : `Article`, `Categorie`, `Commentaire`, `Produit`, `Commande`, `Utilisateur`.

**Structure de chaque section.** Chaque section suit le même schéma : *objectifs d'apprentissage* → *concepts et définitions* → *exemples commentés* → *pièges et bonnes pratiques* → *à retenir*.

**Légende.** *(ajout)* = notion absente du guide d'origine ; *(à jour)* = pratique moderne qui remplace une ancienne ; *(5.x / 6.x)* = version de Django qui introduit la fonctionnalité.

> **Note sur les nouveautés récentes.** Les fonctionnalités propres à Django 6.0 et 6.1 (framework de tâches, CSP intégrée, `fetch_mode`, `MAILERS`, `on_delete` au niveau base…) sont présentées telles que décrites dans le plan fourni. Comme toute fonctionnalité récente, vérifiez le détail exact de l'API dans les notes de version officielles (docs.djangoproject.com) avant de l'employer en production.

---

# Introduction à Django

## Objectifs d'apprentissage

À la fin de cette section, vous saurez : définir ce qu'est un framework web et situer Django parmi les autres ; décrire le cycle d'une requête HTTP dans Django ; expliquer le motif MTV et les principes de conception du framework ; choisir une version de Django adaptée à votre projet ; décider, argument à l'appui, si Django est le bon outil.

## Rappels indispensables : le web et HTTP

Un site web repose sur un dialogue **client–serveur** :

1. Le **client** (navigateur, application mobile, script) envoie une **requête HTTP** à une adresse (**URL**).
2. Le **serveur** exécute du code, éventuellement interroge une **base de données**, puis renvoie une **réponse HTTP**.
3. Le client affiche ou exploite la réponse (page HTML, données JSON, image…).

Une requête HTTP comprend : une **méthode** (*verbe*), une **URL**, des **en-têtes** (*headers*), et parfois un **corps** (*body*).

| Méthode | Sens habituel | Propriétés |
| --- | --- | --- |
| `GET` | Lire une ressource | **Sûre** (ne modifie rien) et **idempotente** |
| `POST` | Créer / déclencher une action | Ni sûre ni idempotente |
| `PUT` | Remplacer entièrement une ressource | Idempotente |
| `PATCH` | Modifier partiellement | Pas nécessairement idempotente |
| `DELETE` | Supprimer | Idempotente |

> **Définition — idempotence.** Une opération est idempotente quand l'appliquer une fois ou dix fois produit le même état final. Cette notion reviendra pour les tâches en arrière-plan (section « Tâches en arrière-plan ») et les webhooks (section « Django Ninja, GraphQL et API externes »).

La réponse comporte un **code de statut** : `2xx` succès (`200 OK`, `201 Created`, `204 No Content`), `3xx` redirection (`301`, `302`), `4xx` erreur du client (`400`, `401`, `403`, `404`), `5xx` erreur du serveur (`500`, `503`). HTTP est **sans état** (*stateless*) : le serveur ne « se souvient » pas de la requête précédente ; c'est pourquoi on a inventé les **cookies** et les **sessions** (section « Authentification et autorisation » et « Messages, sessions et cache »).

## Qu'est-ce qu'un framework ?

Une **bibliothèque** est un ensemble de fonctions que *vous* appelez. Un **framework** impose une **structure** et c'est *lui* qui appelle votre code (principe d'**inversion de contrôle**, dit « principe d'Hollywood » : *ne nous appelez pas, nous vous appellerons*). Avec Django, vous ne démarrez pas le serveur à la main : vous écrivez des vues, des modèles, des routes, et Django les appelle au bon moment.

**Django** est un framework web Python **« tout inclus »** (*batteries included*), de haut niveau, qui vise un développement **rapide**, **sûr** et **propre**. Sa devise : *« le framework web pour perfectionnistes avec des échéances »*.

| Domaine | Ce que Django apporte nativement |
| --- | --- |
| **Données** | **ORM** (*Object-Relational Mapper*) : manipuler des tables SQL comme des objets Python ; **migrations** automatiques ; validation |
| **Administration** | Back-office complet **généré** à partir de vos modèles |
| **Routage et vues** | Association URL → code ; vues fonctions et classes |
| **Templates** | Langage de gabarits (DTL, *Django Template Language*) sécurisé |
| **Formulaires** | Génération, validation, nettoyage, protection CSRF |
| **Authentification** | Utilisateurs, groupes, permissions, sessions, mots de passe hachés |
| **Sécurité** | Protections contre XSS, CSRF, injection SQL, clickjacking ; HTTPS/HSTS ; CSP (6.0) |
| **Internationalisation** | Traduction, fuseaux horaires, formats régionaux |
| **Outils** | Serveur de développement, tests, commandes de gestion, cache, e-mail, signaux |
| **Asynchrone** | ASGI, vues et ORM asynchrones, framework de tâches (6.0) |

> **Définition — ORM.** Couche logicielle qui fait correspondre des **classes** à des **tables**, des **instances** à des **lignes**, des **attributs** à des **colonnes**. Vous écrivez `Article.objects.filter(statut="publie")` ; Django produit le `SELECT … WHERE statut = 'publie'` adapté à votre base (PostgreSQL, MySQL, SQLite…).

## Histoire

| Année | Événement |
| --- | --- |
| 2003 | Créé par **Adrian Holovaty** et **Simon Willison** au journal *Lawrence Journal-World* (Kansas), pour produire des sites d'actualité sous contrainte de temps |
| 2005 | Publié en **open source** (licence BSD) ; nommé d'après le guitariste **Django Reinhardt** |
| 2008 | Création de la **Django Software Foundation** (DSF), qui porte la gouvernance |
| 2017 | Django **2.0** : Python 3 uniquement ; nouvelle syntaxe `path()` |
| 2019 | Django 3.0 : prise en charge d'**ASGI** |
| 2021–2023 | Django 4.0, puis **4.2 LTS** |
| 2024–2025 | Django 5.0 → **5.2 LTS** (avril 2025) |
| 2025–2026 | **Django 6.0** (décembre 2025), puis **6.1** (5 août 2026) |

Cette origine explique la philosophie : le framework est né d'un besoin **éditorial** (contenu, administration par des non-développeurs, délais courts). D'où l'admin intégrée et l'importance de l'ORM.

## Versions, cycle de publication et support *(à jour)*

Django publie une version « feature » **environ tous les 8 mois** (numérotées `A.B`, ex. 6.1) ; des correctifs (`A.B.C`) paraissent régulièrement entre deux. Certaines versions sont **LTS** (*Long Term Support*) : support de **sécurité** d'au moins trois ans.

| Version | Sortie | Type | Fin du support | Python |
| --- | --- | --- | --- | --- |
| 4.2 | avril 2023 | LTS | terminé (avril 2026) | 3.8 – 3.12 |
| **5.2** | avril 2025 | **LTS** | **avril 2028** | 3.10 – 3.13 |
| 6.0 | déc. 2025 | Standard | 2027 | **3.12 – 3.14** |
| **6.1** | **5 août 2026** | Standard | fin 2027 | 3.12 – 3.14 |
| **6.2** | avril 2027 (prévue) | **LTS** | ≥ 3 ans après sa sortie | 3.12 – 3.14 |

**Politique de dépréciation.** Une fonctionnalité n'est pas supprimée brutalement : elle est d'abord **dépréciée** (avertissement `DeprecationWarning`) pendant au moins deux versions, puis retirée. Conséquence pratique : si votre projet ne produit **aucun avertissement** sur la version N, il fonctionnera sur N+1. D'où l'intérêt de lancer les tests avec `-W error::DeprecationWarning` (voir section « Nouveautés par version, bonnes pratiques et ressources »).

**Que choisir ?**

- **Nouveau projet** : la dernière version stable (6.1).
- **Production à très long terme, équipe réduite** : la **LTS** (5.2, puis 6.2 quand elle sortira).
- **Dans tous les cas** : appliquer *sans délai* les versions de correctifs de sécurité (ex. 6.1.2 du 6 octobre 2026 citée dans le plan).

## Le motif MTV

Django suit le motif **MTV** (**M**odèle – **T**emplate – **V**ue), variante du célèbre MVC.

| Django | Équivalent MVC | Rôle |
| --- | --- | --- |
| **Modèle** (*Model*) | Modèle | Structure des données et accès à la base |
| **Template** | Vue | Présentation (HTML) |
| **Vue** (*View*) | Contrôleur | Logique : reçoit la requête, prépare les données, renvoie la réponse |
| **URLconf** | Routage | Associe une URL à une vue |

> **Attention au vocabulaire.** Ce que Django appelle « vue » correspond au **contrôleur** du MVC. Le « contrôleur » de Django, c'est en réalité le framework lui-même (routage, middleware) ; le **template** joue le rôle de la « vue » MVC.

```text
Requête HTTP
   │
   v
Middleware ──> URLconf (urls.py) ──> Vue (views.py) ──> Modèle (ORM) ──> Base de données
                                          │
                                          v
                                  Template (HTML) ──> Réponse HTTP ──> Middleware ──> Navigateur
```

**Déroulé détaillé d'une requête :**

1. Le serveur d'application (Gunicorn, Uvicorn…) reçoit la requête et construit un objet **`HttpRequest`**.
2. La requête traverse la pile de **middlewares** « en descendant » (sécurité, session, authentification…).
3. Django consulte l'**URLconf** et trouve la **vue** correspondante.
4. La vue interroge éventuellement les **modèles** (donc la base), puis choisit un **template** et un **contexte**.
5. Le template est **rendu** en HTML ; la vue renvoie un **`HttpResponse`**.
6. La réponse remonte la pile de middlewares « en remontant », puis est envoyée au client.

## Principes de conception

- **DRY** (*Don't Repeat Yourself*) : chaque connaissance a une représentation unique. Exemple : le modèle décrit une fois les champs ; formulaire, admin et migration en dérivent.
- **Couplage faible** : les composants ne dépendent pas fortement les uns des autres (le template ne connaît pas la base, l'ORM ne connaît pas HTTP).
- **Explicite plutôt qu'implicite** (hérité de la philosophie de Python) : peu de « magie » cachée.
- **Convention plutôt que configuration** : arborescence et noms standardisés (`models.py`, `urls.py`, `templates/`), pour qu'un développeur s'oriente vite dans un projet inconnu.
- **Sécurité par défaut** : l'échappement HTML, le CSRF, les requêtes paramétrées sont actifs sans effort.
- **Applications réutilisables** : un **projet** est une collection d'**applications** (*apps*) faiblement couplées.

## Django face aux autres frameworks

|  | **Django** | **Flask** | **FastAPI** | **Laravel** (PHP) | **Rails** (Ruby) |
| --- | --- | --- | --- | --- | --- |
| Philosophie | Tout inclus | Micro-framework | API asynchrone + types | Tout inclus | Tout inclus |
| ORM / admin intégrés | Oui / Oui | Non (extensions) | Non | Oui / Non | Oui / Non |
| Idéal pour | Sites complets, back-offices, API (+ DRF/Ninja) | Petits services, prototypes | **API** performantes, validation | Sites PHP | Sites Ruby |
| Courbe d'apprentissage | Moyenne | Faible | Faible à moyenne | Moyenne | Moyenne |

**Quand choisir Django ?** Applications avec **base de données**, **administration**, **authentification**, **contenu** ; équipes qui veulent une **structure éprouvée** et une **sécurité solide**. Il est utilisé par Instagram, Pinterest, Mozilla, Disqus, la NASA…

**Quand hésiter ?** Un micro-service minuscule sans base de données (Flask ou FastAPI suffisent) ; une API purement asynchrone à très haute concurrence (FastAPI est plus naturel, même si Django Ninja et l'async de Django réduisent l'écart) ; un besoin de très grande liberté d'architecture où l'on refuse les conventions.

## Premier contact : « Bonjour » en trois fichiers

```python
# blog/views.py
from django.http import HttpRequest, HttpResponse

def bonjour(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Bonjour, monde !")
```

```python
# blog/urls.py
from django.urls import path
from . import views

urlpatterns = [path("bonjour/", views.bonjour, name="bonjour")]
```

```python
# config/urls.py
from django.urls import include, path

urlpatterns = [path("blog/", include("blog.urls"))]
```

En visitant `/blog/bonjour/`, le middleware laisse passer, l'URLconf racine délègue à `blog.urls`, la vue renvoie le texte : vous venez de parcourir tout le cycle décrit en 1.5.

## À retenir

- Django est un framework **tout inclus**, structuré en **MTV**, qui privilégie **DRY**, la **convention** et la **sécurité par défaut**.
- Une requête traverse : serveur → middlewares → URLconf → vue → (modèle, template) → réponse.
- Choisissez la **dernière version stable** pour un nouveau projet, la **LTS** pour la stabilité, et appliquez toujours les correctifs de sécurité.

---

# Environnement de développement et outillage des éditeurs

## Objectifs d'apprentissage

Mettre en place un environnement isolé et reproductible ; installer Django ; créer un projet et une application ; maîtriser les commandes `manage.py` ; configurer l'éditeur (VS Code, PyCharm, Vim/Neovim) avec **stubs de types**, **linter** et **formateur** ; utiliser les outils de débogage.

## Prérequis

- **Python** compatible avec votre version de Django (3.12 ou plus pour Django 6.x ; voir le tableau de la section « Versions, cycle de publication et support »). Vérifiez : `python --version`.
- **PostgreSQL** pour la production (SQLite, livré avec Python, suffit pour apprendre).
- **Git** (gestion de versions) et un éditeur de code.

## Environnement virtuel et installation *(à jour)*

> **Définition — environnement virtuel.** Dossier contenant un interpréteur Python et un jeu de paquets **propres à un projet**. Il évite que deux projets s'écrasent mutuellement leurs dépendances (le projet A veut Django 5.2, le projet B veut 6.1) et rend l'installation **reproductible**.

**Avec `uv` (moderne, très rapide)** :

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh      # installer uv (ou : pip install uv)
uv init mon-site && cd mon-site
uv add django                                        # ajoute Django à pyproject.toml et crée .venv
uv run django-admin startproject config .
uv run python manage.py runserver
```

`uv add` modifie `pyproject.toml` (la liste des dépendances **souhaitées**) et génère `uv.lock` (les versions **exactes** résolues). `uv run` exécute une commande dans l'environnement du projet sans l'activer manuellement.

**Avec `venv` + `pip` (classique)** :

```bash
python -m venv .venv
source .venv/bin/activate              # Linux/macOS
.venv\Scripts\activate                 # Windows
pip install "django>=6.1,<6.2"
pip freeze > requirements.txt          # ou mieux : pyproject.toml + fichier de verrouillage
django-admin --version
```

**Bonnes pratiques** : épinglez vos dépendances (fichier de verrouillage `uv.lock`, `poetry.lock` ou `requirements.txt` généré) ; **ne versionnez jamais** `.venv/` (ajoutez-le à `.gitignore`) ; documentez la commande d'installation dans le `README`.

## Créer un projet et une application

```bash
django-admin startproject config .            # le « . » crée le projet dans le dossier courant
python manage.py startapp blog                # une application
python manage.py runserver                    # http://127.0.0.1:8000
```

- `django-admin` : outil global d'administration (créer des projets).
- `manage.py` : **enveloppe locale** du projet qui positionne automatiquement la variable `DJANGO_SETTINGS_MODULE` ; c'est elle que vous utiliserez au quotidien.

Enregistrez ensuite l'application dans la configuration :

```python
# config/settings.py
INSTALLED_APPS = [
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles",
    "blog",                                    # ← l'application (ou "blog.apps.BlogConfig")
]
```

```bash
python manage.py migrate                      # crée les tables de base (auth, sessions, admin…)
python manage.py createsuperuser              # compte administrateur
python manage.py check                        # vérifie la configuration
```

## Commandes `manage.py` essentielles

| Commande | Rôle |
| --- | --- |
| `runserver [port]` | Serveur de développement avec **rechargement automatique** (ne jamais l'utiliser en production) |
| `makemigrations` / `migrate` | Créer / appliquer les migrations de schéma |
| `createsuperuser`, `changepassword` | Gestion des comptes |
| `shell` | Console Python avec Django chargé (**importe automatiquement les modèles** depuis 5.2) |
| `startapp`, `startproject` | Générer des squelettes |
| `collectstatic` | Rassembler les fichiers statiques pour la production |
| `test` | Lancer les tests |
| `check [--deploy]` | Contrôles système (et contrôles spécifiques au déploiement) |
| `dumpdata` / `loaddata` | Exporter / importer des **fixtures** (données sérialisées) |
| `makemessages` / `compilemessages` | Traductions (section « Internationalisation et localisation ») |
| `dbshell`, `sqlmigrate`, `showmigrations`, `inspectdb`, `flush` | Base de données |

## Outillage des éditeurs : stubs de types et analyse *(ajout)*

**Le problème.** Django repose beaucoup sur la **métaprogrammation** : les champs de modèle deviennent des attributs d'instance, `objects` est ajouté dynamiquement, les relations inverses (`article.commentaires`) sont créées à l'exécution, `request.user` est ajouté par un middleware. Sans aide, les éditeurs et les vérificateurs de types **ne comprennent pas** `Article.objects.filter(...)`, `article.auteur` ou `request.user` : pas de complétion, faux positifs.

**La solution.** Installer des **stubs de types** (fichiers décrivant les types de Django) et, pour mypy, un **plugin** qui comprend l'ORM ; puis configurer l'éditeur pour qu'il utilise **l'interpréteur du venv du projet**.

```bash
uv add --dev django-stubs[compatible-mypy] djangorestframework-stubs mypy
uv add --dev ruff django-debug-toolbar django-extensions ipython pytest-django
uv add --dev djlint                  # linter/formateur de templates Django
uv add --dev pyright                 # (optionnel) ou basedpyright
uv add --dev django-types            # (optionnel) alternative aux stubs pour pyright / Pylance
```

| Paquet | Rôle |
| --- | --- |
| **`django-stubs`** (+ extra `compatible-mypy`) | Stubs de types de Django et **plugin mypy** (comprend l'ORM, `settings`, `request.user`) |
| **`djangorestframework-stubs`** | Stubs et plugin mypy pour DRF |
| **`mypy`** | Vérificateur de types qui charge les plugins |
| **`pyright`** / **`basedpyright`** + **`django-types`** | Alternative compatible **Pylance (VS Code)** et les clients **LSP** de Vim/Neovim |
| **`ruff`** | Linter **et** formateur ultra-rapide ; règles `DJ` (bonnes pratiques Django) ; remplace flake8, isort, black |
| **`djlint`** | Formatage et analyse des templates `.html` Django |
| **`django-extensions`** | `shell_plus`, `runserver_plus`, `graph_models`, `show_urls` |
| **`django-debug-toolbar`** | Barre de débogage : requêtes SQL, templates, cache |
| **`pre-commit`** | Exécute ruff, mypy, djlint avant chaque commit |

**Configuration de mypy avec `django-stubs`** :

```toml
# pyproject.toml
[tool.mypy]
python_version = "3.13"
strict = true
plugins = ["mypy_django_plugin.main", "mypy_drf_plugin.main"]

[tool.django-stubs]
django_settings_module = "config.settings"   # obligatoire : chemin Python vers settings
```

```bash
mypy .                                       # vérification des types
```

**Annoter son code** : le plugin déduit déjà beaucoup de choses ; les annotations explicites aident le reste.

```python
# apps/blog/models.py
from django.conf import settings
from django.db import models
from django.http import HttpRequest, HttpResponse

class Article(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="articles")

    objects: models.Manager["Article"]       # précise le gestionnaire pour certains outils

def accueil(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Bienvenue")
```

**Pyright / Pylance** :

```json
// pyrightconfig.json  (ou [tool.pyright] dans pyproject.toml)
{
    "include": ["config", "blog"],
    "venvPath": ".",
    "venv": ".venv",
    "pythonVersion": "3.13",
    "typeCheckingMode": "standard"
}
```

Avec **`django-types`** installé, Pyright/Pylance comprend l'ORM sans plugin.

### Vim / Neovim *(ajout)*

Vim ne « comprend » pas Django seul : il faut un **client LSP** (*Language Server Protocol* : protocole qui permet à un éditeur de dialoguer avec un « serveur de langage » fournissant complétion, diagnostics, navigation) et des serveurs installés **dans votre environnement**.

| Besoin | Outil | Remarque |
| --- | --- | --- |
| Complétion / types Python | **Pyright** (`pyright-langserver`), **basedpyright**, ou **Pylsp** + `pylsp-mypy` | Installer `django-stubs` / `django-types` dans le **même venv** |
| Lint et formatage | **`ruff server`** (LSP intégré à ruff) | Remplace `ruff-lsp` |
| Templates Django | **`djlsp`** (*django-template-lsp*) + **`djlint`** | Complétion de balises, filtres, `{% url %}`, `{% static %}` |
| Détection de type de fichier | Associer les `*.html` des templates à `htmldjango` | Voir ci-dessous |
| Plugins | `nvim-lspconfig`, `mason.nvim`, `nvim-cmp`, `conform.nvim`, `nvim-lint` | Neovim ; clients LSP : **coc.nvim**, **vim-lsp**, **ALE** pour Vim |

```lua
-- Neovim (nvim-lspconfig) : exemple minimal
local lsp = require("lspconfig")
lsp.pyright.setup({
    settings = { python = { analysis = { typeCheckingMode = "standard", autoSearchPaths = true, useLibraryCodeForTypes = true } } },
})
lsp.ruff.setup({})                                   -- ruff server (lint + format)
lsp.djlsp.setup({ init_options = { django_settings_module = "config.settings" } })

vim.filetype.add({ pattern = { [".*/templates/.*%.html"] = "htmldjango" } })
```

```vim
" Vim classique (~/.vimrc)
autocmd BufRead,BufNewFile */templates/*.html set filetype=htmldjango
```

> **Trois pièges fréquents.** (1) L'éditeur doit utiliser l'**interpréteur du venv** du projet, sinon les stubs sont introuvables. (2) `DJANGO_SETTINGS_MODULE` doit être renseigné (pour `djlsp`, `django-stubs`, `pytest-django`). (3) Lancez le serveur LSP **depuis la racine du projet** (là où se trouvent `manage.py` et `pyproject.toml`).

### VS Code et PyCharm

- **VS Code** : extensions *Python*, *Pylance*, *Ruff*, une extension *Django* pour la coloration des templates, *djLint*. Réglages utiles :

```json
{ "python.defaultInterpreterPath": ".venv/bin/python",
  "files.associations": { "**/templates/**/*.html": "django-html" },
  "[django-html]": { "editor.defaultFormatter": "monosans.djlint" },
  "[python]": { "editor.defaultFormatter": "charliermarsh.ruff" } }
```

- **PyCharm Professional** : support Django intégré (templates, ORM, console, débogueur, `manage.py`). L'édition Community nécessite les stubs.

### Configuration de Ruff

```toml
# pyproject.toml
[tool.ruff]
target-version = "py313"
line-length = 100
extend-exclude = ["migrations"]

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "DJ", "S", "C4", "SIM"]   # DJ = flake8-django ; S = bandit (sécurité)
ignore = ["S101"]                                             # assert autorisé (tests)
```

- `E`/`F` : erreurs de style et erreurs logiques ; `I` : tri des imports ; `B` : pièges courants ; `UP` : modernisation de la syntaxe ; `DJ` : règles Django ; `S` : sécurité ; `C4`, `SIM` : simplifications.

### Hooks `pre-commit`

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.14.0                       # à ajuster
    hooks: [{ id: ruff-check, args: [--fix] }, { id: ruff-format }]
  - repo: https://github.com/adamchainz/django-upgrade
    rev: 1.25.0                        # à ajuster
    hooks: [{ id: django-upgrade, args: [--target-version, "6.1"] }]
  - repo: https://github.com/djlint/djLint
    rev: v1.36.4                       # à ajuster
    hooks: [{ id: djlint-django }]
```

**`django-upgrade`** réécrit automatiquement votre code vers les API récentes de Django (utile à chaque montée de version, section « Nouveautés par version, bonnes pratiques et ressources »).

## Outils de débogage

```python
# config/urls.py (à la suite de urlpatterns)
from django.conf import settings
from django.urls import include, path

if settings.DEBUG:
    urlpatterns += [path("__debug__/", include("debug_toolbar.urls"))]
```

(N'oubliez pas d'ajouter `"debug_toolbar"` à `INSTALLED_APPS`, son middleware, et `INTERNAL_IPS = ["127.0.0.1"]`.)

```bash
python manage.py shell_plus --print-sql          # shell avec tous les modèles et affichage du SQL
python manage.py show_urls                       # toutes les routes
python manage.py graph_models -a -o modeles.png  # diagramme des modèles
python -m pdb manage.py runserver --noreload     # débogueur ; ou breakpoint() dans le code
```

- `breakpoint()` ouvre le débogueur `pdb` à l'endroit voulu (commandes : `n` suivant, `s` entrer, `c` continuer, `p expr` afficher, `q` quitter).
- `--noreload` évite que le rechargeur automatique ne lance deux processus pendant le débogage.

## Modèles de projet

| Outil | Apport |
| --- | --- |
| **`cookiecutter-django`** | Gabarit **complet pour la production** (Docker, Celery, DRF, Sentry, tests, CI) |
| `django-admin startproject --template` | Votre propre gabarit |
| **`copier`**, **`django-startproject`** | Gabarits pouvant être mis à jour de façon incrémentale |

## À retenir

- **Un environnement virtuel par projet**, dépendances **verrouillées**, `.venv/` jamais versionné.
- `manage.py` est votre porte d'entrée quotidienne ; apprenez `makemigrations`, `migrate`, `shell`, `test`, `check --deploy`.
- Un éditeur bien configuré (stubs + ruff + djlint + interpréteur du venv) fait gagner un temps considérable.

---

# Structure d'un projet et d'applications

## Objectifs d'apprentissage

Distinguer **projet** et **application** ; lire l'arborescence générée par Django et connaître le rôle de chaque fichier ; configurer une classe `AppConfig` ; organiser un projet réel (réglages multiples, dossier `apps/`, services) ; comprendre pourquoi il faut un **modèle utilisateur personnalisé** dès le départ.

## Projet ≠ application

|  | **Projet** | **Application** (*app*) |
| --- | --- | --- |
| Définition | Ensemble de la configuration et des apps qui forment un site | **Module Python** qui fait **une seule chose** (blog, comptes, paiement) |
| Nombre | 1 par site | **Plusieurs**, réutilisables d'un projet à l'autre |
| Contient | `settings.py`, `urls.py`, `wsgi.py`, `asgi.py` | `models.py`, `views.py`, `urls.py`, `admin.py`, `tests`, `migrations/`… |

> **Définition — application Django.** Un paquet Python, enregistré dans `INSTALLED_APPS`, qui regroupe des modèles, des vues, des templates, des fichiers statiques, des migrations, etc. autour d'une **responsabilité unique**. Django charge les apps au démarrage (registre d'applications) pour découvrir leurs modèles, leurs templates, leurs commandes de gestion et leurs traductions.

Un **critère simple pour découper** : si vous pouvez décrire l'app en une phrase sans utiliser le mot « et », elle est bien dimensionnée (« gère les articles et les commentaires » : acceptable ; « gère les articles, les paiements et les e-mails » : à découper).

## Arborescence générée

```text
mon-site/
├── manage.py                    ← outil en ligne de commande
├── pyproject.toml
├── config/                      ← paquet du PROJET (renommé « config » avec startproject config .)
│   ├── __init__.py
│   ├── settings.py              ← configuration
│   ├── urls.py                  ← routes racine
│   ├── wsgi.py                  ← point d'entrée WSGI (serveurs synchrones)
│   └── asgi.py                  ← point d'entrée ASGI (async, WebSockets)
└── blog/                        ← une application
    ├── __init__.py
    ├── admin.py                 ← enregistrement dans l'admin
    ├── apps.py                  ← classe de configuration (AppConfig)
    ├── models.py                ← modèles
    ├── views.py                 ← vues
    ├── tests.py                 ← tests
    ├── urls.py                  ← (à créer) routes de l'app
    ├── forms.py                 ← (à créer) formulaires
    ├── migrations/              ← historique du schéma
    ├── templates/blog/          ← (à créer) templates
    └── static/blog/             ← (à créer) fichiers statiques
```

Le nom `config` pour le paquet du projet (au lieu du nom du site) évite la confusion classique « dossier `mon-site/mon-site/` » et se répète d'un projet à l'autre.

## Rôle des fichiers du projet

| Fichier | Rôle |
| --- | --- |
| `manage.py` | Exécute les commandes (`python manage.py <commande>`) ; définit `DJANGO_SETTINGS_MODULE` |
| `settings.py` | Configuration : applications, base, middleware, templates, sécurité… |
| `urls.py` | Routage racine (`urlpatterns`) |
| `wsgi.py` | Interface **WSGI** (Gunicorn, uWSGI) : expose l'objet `application` |
| `asgi.py` | Interface **ASGI** (Uvicorn, Daphne, Hypercorn) : expose `application` |
| `__init__.py` | Marque un dossier comme **paquet** Python ; sert aussi à initialiser (ex. Celery, section « Tâches en arrière-plan ») |

> **Définition — WSGI / ASGI.** Interfaces standard entre un serveur d'application et un framework Python. **WSGI** est synchrone (une requête occupe un thread/processus) ; **ASGI** est asynchrone et gère aussi WebSockets et SSE (section « Programmation asynchrone, ASGI et WebSockets »).

## La classe `AppConfig`

Chaque application possède une classe de configuration, utilisée au démarrage.

```python
# blog/apps.py
from django.apps import AppConfig

class BlogConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"   # type des clés primaires automatiques
    name = "blog"                                           # chemin Python complet du paquet
    verbose_name = "Blog"                                   # nom lisible (admin)

    def ready(self) -> None:                                # exécuté UNE fois au démarrage, apps toutes chargées
        from . import signals  # noqa: F401  (section « Signaux »)
```

- **`name`** doit être le chemin Python complet (`"apps.blog"` si l'app vit dans `apps/`).
- **`ready()`** sert à brancher les **signaux** et à enregistrer des vérifications. Ne faites **ni requête de base de données ni travail lourd** dans `ready()` : il s'exécute aussi pour `migrate`, `collectstatic`, etc.
- Depuis Django **6.0**, `BigAutoField` est le type **par défaut** des clés automatiques (aucune configuration nécessaire pour les nouveaux projets).

## Organisation recommandée pour un projet réel *(à jour)*

```text
mon-site/
├── manage.py
├── pyproject.toml / uv.lock
├── .env.example                     ← modèle de variables d'environnement (jamais .env lui-même dans Git)
├── Dockerfile · compose.yaml
├── config/
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py                  ← réglages communs
│   │   ├── dev.py                   ← développement
│   │   ├── prod.py                  ← production
│   │   └── test.py                  ← tests
│   ├── urls.py · wsgi.py · asgi.py · celery.py
├── apps/
│   ├── comptes/                     ← utilisateurs, profils
│   ├── blog/
│   └── boutique/
├── templates/                       ← templates globaux (base.html, 404.html…)
├── static/                          ← statiques globaux
├── locale/                          ← traductions
└── tests/                           ← tests d'intégration transverses
```

**Règles d'organisation :**

- **Une app = une responsabilité** ; noms **courts**, au pluriel ou métier (`comptes`, `commandes`).
- Enregistrez-les avec `"apps.blog"` et mettez `name = "apps.blog"` dans `AppConfig`.
- **Réglages scindés** : `base.py` contient l'essentiel ; `dev.py`, `prod.py`, `test.py` font `from .base import *` puis surchargent. On choisit via `DJANGO_SETTINGS_MODULE=config.settings.prod`.
- Mettez la **logique métier** dans des **services** (`services.py`) ou dans les modèles/gestionnaires, **pas dans les vues** : les vues restent minces et testables (voir sections « Vues » et « Modèles »).
- Templates **globaux** (page de base, erreurs) dans `templates/` ; templates **propres à une app** dans `apps/<app>/templates/<app>/` (l'espace de noms évite les collisions de noms entre apps).

```python
# apps/blog/services.py : exemple de service (logique métier hors des vues)
from django.db import transaction
from .models import Article

@transaction.atomic
def publier_article(article: Article) -> Article:
    article.publier()                    # méthode du modèle (section « Méthodes, propriétés et gestionnaires »)
    return article
```

## Un modèle utilisateur personnalisé dès le départ

> **Règle d'or : faites-le avant la **première** migration.** Remplacer le modèle utilisateur en cours de projet oblige à réécrire les clés étrangères, les migrations et les données : c'est très pénible. Créer un modèle *vide* au début ne coûte presque rien.

```python
# apps/comptes/models.py
from django.contrib.auth.models import AbstractUser

class Utilisateur(AbstractUser):
    pass                      # ajoutez ensuite vos champs (avatar, téléphone…)

# settings.py
AUTH_USER_MODEL = "comptes.Utilisateur"
```

Les détails (connexion par e-mail, profil, bonnes pratiques) sont dans la section « Authentification et autorisation ».

## Pièges fréquents

| Piège | Conséquence | Remède |
| --- | --- | --- |
| Application oubliée dans `INSTALLED_APPS` | Modèles ignorés, templates introuvables | L'enregistrer |
| Une seule « super-app » | Code impossible à réutiliser et à tester | Découper par responsabilité |
| `import` circulaires entre apps | `ImportError` au démarrage | Référencer les modèles par chaîne (`"blog.Article"`), utiliser `apps.get_model` |
| Travail dans `ready()` | Démarrage lent, erreurs en `migrate` | Limiter à l'enregistrement de signaux |
| `.env` versionné | Fuite de secrets | `.gitignore` + `.env.example` |

## À retenir

- **Projet** = configuration ; **app** = fonctionnalité réutilisable. Une app, une responsabilité.
- Scindez les réglages (`base`/`dev`/`prod`/`test`) et gardez les vues minces.
- **Modèle utilisateur personnalisé avant la première migration.**

---

# Configuration (`settings.py`)

## Objectifs d'apprentissage

Comprendre ce qu'est un *réglage* et comment Django le charge ; maîtriser les réglages essentiels (sécurité, base de données, templates, statiques, cache, e-mail, journalisation) ; externaliser les secrets dans des **variables d'environnement** ; définir ses propres réglages.

## Principe

La configuration est un **module Python** (`config/settings.py`) dont les noms **en MAJUSCULES** sont lus par Django. Le module à utiliser est indiqué par la variable d'environnement **`DJANGO_SETTINGS_MODULE`** (renseignée par `manage.py`). On y accède dans le code via `django.conf.settings`, jamais par import direct du module.

```python
# config/settings/base.py
from pathlib import Path
import environ

BASE_DIR = Path(__file__).resolve().parent.parent.parent
env = environ.Env(DEBUG=(bool, False))
environ.Env.read_env(BASE_DIR / ".env")          # django-environ : lit le fichier .env

SECRET_KEY = env("SECRET_KEY")                   # jamais dans le code ni dans Git
DEBUG = env("DEBUG")                             # False en production !
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=[])

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

LANGUAGE_CODE = "fr"
TIME_ZONE = "Europe/Paris"
USE_I18N = True
USE_TZ = True                                    # datetimes en UTC en base, convertis à l'affichage
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
```

| Réglage | Rôle |
| --- | --- |
| `SECRET_KEY` | Signature des sessions, jetons, liens de réinitialisation : **secrète et unique** par environnement |
| `DEBUG` | Pages d'erreur détaillées : **`False` en production** (sinon fuite d'informations : code, variables, réglages) |
| `ALLOWED_HOSTS` | Noms d'hôte autorisés (obligatoire quand `DEBUG = False`) : protection contre les attaques par en-tête `Host` |
| `ROOT_URLCONF` | Module des routes racine |
| `USE_TZ` | Datetimes **aware** (avec fuseau) ; recommandé et `True` par défaut depuis Django 5.0 |

> **Définition — datetime « aware ».** Date-heure qui connaît son fuseau horaire, par opposition à *naive* (sans fuseau). Stockez en UTC, affichez dans le fuseau de l'utilisateur (section « Fuseaux horaires »).

## Applications installées et middleware

```python
INSTALLED_APPS = [
    # Django
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles",
    # Tiers
    "rest_framework", "corsheaders", "django_filters", "django_htmx",
    # Vos applications
    "apps.comptes", "apps.blog",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",             # statiques en production (juste après Security)
    "corsheaders.middleware.CorsMiddleware",                  # CORS (avant CommonMiddleware)
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django.middleware.csp.ContentSecurityPolicyMiddleware",  # (6.0) en-tête CSP
    "django_htmx.middleware.HtmxMiddleware",
]
```

- **`INSTALLED_APPS`** : l'ordre compte pour la résolution des templates et des fichiers statiques (la première app qui fournit un fichier gagne), et pour les surcharges (placez vos apps avant celles que vous souhaitez surcharger).
- **`MIDDLEWARE`** : **l'ordre compte** (descente à la requête, remontée à la réponse ; section « Middleware »). `LoginRequiredMiddleware` (5.1), qui rend toutes les vues privées par défaut, n'est pas activé ici (section « Contrôle d'accès »).

## Base de données

```python
import dj_database_url

# Variante 1 : à partir de DATABASE_URL
DATABASES = {
    "default": dj_database_url.config(default=env("DATABASE_URL"), conn_max_age=600, conn_health_checks=True),
}
# Variante 2 : configuration explicite (à utiliser à la place de la variante 1)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("DB_NAME"), "USER": env("DB_USER"), "PASSWORD": env("DB_PASSWORD"),
        "HOST": env("DB_HOST", default="localhost"), "PORT": "5432",
        "CONN_MAX_AGE": 0,                     # avec un pool, laisser à 0
        "OPTIONS": {"pool": True},             # (5.1) pool de connexions psycopg 3
    }
}
```

| Base | Moteur | Pilote |
| --- | --- | --- |
| **PostgreSQL** (recommandée) | `django.db.backends.postgresql` | **`psycopg[binary,pool]`** (psycopg **3**) |
| MySQL / MariaDB | `django.db.backends.mysql` | `mysqlclient` |
| SQLite | `django.db.backends.sqlite3` | intégré (développement, petits sites) |
| Oracle | `django.db.backends.oracle` | `oracledb` |
| SQL Server | `mssql-django` | `mssql-django` |

- **`CONN_MAX_AGE`** : durée (secondes) pendant laquelle une connexion est réutilisée entre requêtes ; `0` = fermer après chaque requête (comportement historique). **Un pool** (`"pool": True`) gère les connexions de façon plus fine : ne cumulez pas les deux.
- **PostgreSQL** est le choix de production : types riches (JSONB, tableaux), recherche plein texte, index avancés, `django.contrib.postgres`.

## Templates, fichiers statiques, médias, stockage

```python
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],              # dossiers de templates globaux
    "APP_DIRS": True,                             # cherche aussi dans <app>/templates/
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request",
        "django.template.context_processors.csp",   # (6.0) expose csp_nonce
        "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"            # cible de collectstatic (production)
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

STORAGES = {                                       # (4.2+) remplace DEFAULT_FILE_STORAGE / STATICFILES_STORAGE
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
```

Un **processeur de contexte** (*context processor*) est une fonction qui ajoute des variables à tous les templates (section « Processeurs de contexte »). Le réglage `STORAGES` décrit où et comment sont stockés les fichiers : « default » pour les médias, « staticfiles » pour les statiques (section « Fichiers statiques et médias »).

## Cache, e-mail, journalisation

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",   # intégré depuis Django 4.0
        "LOCATION": env("REDIS_URL", default="redis://127.0.0.1:6379/1"),
    }
}

# E-mail (configuration classique, valable jusqu'à Django 7.0)
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = env("EMAIL_HOST"); EMAIL_PORT = 587; EMAIL_USE_TLS = True
EMAIL_HOST_USER = env("EMAIL_USER"); EMAIL_HOST_PASSWORD = env("EMAIL_PASSWORD")
DEFAULT_FROM_EMAIL = "Mon site <noreply@exemple.fr>"
# En développement : EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
```

> **Django 6.1** introduit le réglage **`MAILERS`** (plusieurs « expéditeurs » nommés, chacun avec son backend et ses options) qui **remplace** `EMAIL_BACKEND`, `EMAIL_HOST`… ; les anciens réglages **fonctionnent jusqu'à Django 7.0**. Consultez la page officielle *Migrating email to mailers*. Pour un service d'envoi (Mailgun, SES, Brevo…), utilisez **`django-anymail`**.

Le **backend console** affiche les e-mails dans le terminal : idéal en développement, aucun serveur SMTP requis.

```python
LOGGING = {
    "version": 1, "disable_existing_loggers": False,
    "formatters": {"simple": {"format": "{asctime} {levelname} {name} {message}", "style": "{"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "simple"}},
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {"django.request": {"handlers": ["console"], "level": "WARNING", "propagate": False}},
}
```

La journalisation de Django repose sur le module standard `logging` : un **logger** émet des messages, un **handler** les envoie quelque part, un **formatter** les met en forme. En conteneur ou PaaS, journalisez **sur la sortie standard** : la plateforme les collecte.

## Sécurité (aperçu)

```python
# config/settings/prod.py
from .base import *

DEBUG = False
SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")   # derrière un proxy (Nginx, load balancer)
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
CSRF_TRUSTED_ORIGINS = ["https://exemple.fr"]                   # schéma obligatoire
SECURE_CONTENT_TYPE_NOSNIFF = True
```

- **HSTS** (*HTTP Strict Transport Security*) indique au navigateur de ne contacter le site qu'en HTTPS pendant la durée donnée.
- **`SECURE_PROXY_SSL_HEADER`** : à n'activer que si votre proxy **écrase** cet en-tête ; sinon un client pourrait le falsifier.

## Variables d'environnement et réglages multiples

```bash
# .env  (jamais versionné ; fournir .env.example)
SECRET_KEY=change-me
DEBUG=True
DATABASE_URL=postgres://utilisateur:motdepasse@localhost:5432/monsite
REDIS_URL=redis://localhost:6379/0
ALLOWED_HOSTS=localhost,127.0.0.1
```

| Bibliothèque | Rôle |
| --- | --- |
| **`django-environ`** | Lit `.env`, convertit les types (`env.bool`, `env.list`, `env.db`) |
| **`python-decouple`** | Alternative simple |
| **`dj-database-url`** | Analyse `DATABASE_URL` |
| **`pydantic-settings`** | Configuration typée et validée (approche moderne) |

```bash
DJANGO_SETTINGS_MODULE=config.settings.prod python manage.py check --deploy
```

`check --deploy` signale les réglages dangereux pour la production (HTTPS, cookies, HSTS, `DEBUG`…). Principe des *douze facteurs* : la configuration qui varie entre environnements vit **dans l'environnement**, pas dans le code.

## Réglages personnalisés

```python
# settings.py
ARTICLES_PAR_PAGE = env.int("ARTICLES_PAR_PAGE", default=10)

# Utilisation (par exemple dans python manage.py shell)
from django.conf import settings
print(settings.ARTICLES_PAR_PAGE)        # 10 (valeur par défaut)
```

Préfixez vos réglages par le nom de l'app si vous publiez un paquet réutilisable (`BLOG_ARTICLES_PAR_PAGE`) pour éviter les collisions.

## Réglages de bibliothèques tierces

Chaque bibliothèque a son dictionnaire ou son préfixe : `REST_FRAMEWORK`, `SIMPLE_JWT`, `CELERY_*`, `CORS_ALLOWED_ORIGINS`, `SPECTACULAR_SETTINGS`… Ils sont détaillés dans les sections concernées (19, 20, 23).

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| `DEBUG = True` en production | Lire `DEBUG` depuis l'environnement, défaut `False` |
| `ALLOWED_HOSTS = ["*"]` | Lister les domaines réels |
| `SECRET_KEY` committée | La changer immédiatement (elle est compromise), utiliser l'environnement |
| Importer `settings.py` directement | Toujours `from django.conf import settings` |
| Mélanger `CONN_MAX_AGE` et pool | Choisir l'un ou l'autre |

## À retenir

- La configuration est du Python ; ce qui varie selon l'environnement vient de **variables d'environnement**.
- `DEBUG`, `SECRET_KEY`, `ALLOWED_HOSTS`, HTTPS/cookies/HSTS sont les réglages à ne jamais négliger ; `check --deploy` les vérifie.
- Préférez PostgreSQL, Redis pour le cache, et `STORAGES` pour fichiers statiques et médias.

---

# URLs et routage

## Objectifs d'apprentissage

Expliquer comment Django associe une URL à une vue ; écrire des `URLconf` modulaires avec `path()`, `include()` et espaces de noms ; utiliser les convertisseurs (intégrés et personnalisés) et `re_path` ; **nommer** et **inverser** les URL ; gérer redirections, pages d'erreur, fichiers médias en développement, URL internationalisées et routes d'API ; diagnostiquer un problème de routage.

## Principe

Django associe chaque **URL** à une **vue** grâce à des **URLconfs** (fichiers `urls.py`). Il parcourt la liste `urlpatterns` **dans l'ordre** et retient la **première** correspondance ; si aucune ne convient, il renvoie une erreur 404. Seul le **chemin** compte : le nom de domaine, la chaîne de requête (`?a=1`) et la méthode HTTP ne participent pas à la recherche.

```python
# config/urls.py
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("blog/", include("apps.blog.urls")),        # délègue à l'application
    path("", include("apps.accueil.urls")),
]
```

`include()` **retire** le préfixe déjà reconnu et transmet le reste à l'URLconf de l'app : l'app ne connaît pas son point de montage, ce qui la rend réutilisable (**couplage faible**).

```python
# apps/blog/urls.py
from django.urls import path
from . import views

app_name = "blog"                                    # espace de noms : blog:detail

urlpatterns = [
    path("", views.ListeArticles.as_view(), name="liste"),
    path("nouveau/", views.CreerArticle.as_view(), name="creer"),
    path("<int:pk>/", views.DetailArticle.as_view(), name="detail"),
    path("archives/<int:annee>/<int:mois>/", views.archives, name="archives"),
    path("<slug:slug>/", views.detail_par_slug, name="detail-slug"),   # motif générique : en dernier
]
```

```python
# apps/accueil/urls.py
from django.urls import path
from .views import Accueil, ExportCsv

urlpatterns = [
    path("", Accueil.as_view(), name="accueil"),
    path("export.csv", ExportCsv.as_view(), name="export-csv"),
]
```

- **`app_name`** définit un **espace de noms** : deux apps peuvent avoir chacune une route nommée `detail` sans conflit (`blog:detail`, `boutique:detail`).
- **L'ordre compte** : placez les motifs **les plus spécifiques d'abord** (`nouveau/` avant `<slug:slug>/`, sinon `nouveau` serait pris pour un slug).
- Une **vue basée sur une classe** se branche toujours avec `.as_view()`.

## `path()`, `re_path()` et `include()` en détail *(ajout)*

### Comment Django résout une requête

1. Django détermine l'**URLconf racine** : la valeur de `ROOT_URLCONF`, **sauf** si la requête porte un attribut `request.urlconf` (posé par un middleware) qui la remplace.
2. Il charge ce module et cherche la variable **`urlpatterns`** : une **liste** d'instances de `django.urls.path()` et/ou `re_path()`.
3. Il parcourt les motifs **dans l'ordre** et s'arrête au **premier** qui correspond au **`path_info`** de la requête (sans domaine, sans chaîne de requête, sans méthode).
4. Il appelle la vue avec : la **`HttpRequest`**, les valeurs capturées (en **arguments nommés** pour `path()` et les groupes nommés de `re_path()`), puis les éventuels `kwargs` supplémentaires.
5. Si aucun motif ne convient, ou si la vue lève `Http404`, Django appelle la vue d'erreur `handler404`.

### Signatures

```python
path(route, view, kwargs=None, name=None)
re_path(route, view, kwargs=None, name=None)
include(module, namespace=None)                      # module (chaîne ou objet), liste de motifs, ou tuple (liste, app_name)
```

| Paramètre | Rôle |
| --- | --- |
| `route` | Motif de l'URL. Pour `path()` : une chaîne avec convertisseurs `<type:nom>`, **sans** barre oblique initiale (`"blog/"`, pas `"/blog/"`). Pour `re_path()` : une expression régulière. Peut être une chaîne « paresseuse » traduite (`gettext_lazy`) |
| `view` | Une vue (fonction ou `Classe.as_view()`), le résultat de `include(...)`, ou une liste de motifs |
| `kwargs` | Dictionnaire d'**arguments supplémentaires** transmis à la vue (valeurs fixes) |
| `name` | Nom de la route, pour l'**inversion** (`reverse`, `{% url %}`) ; à rendre **unique** dans son espace de noms |

```python
# apps/blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # kwargs supplémentaires : la même vue sert deux URL avec un paramètre fixe différent
    path("brouillons/", views.ListeArticles.as_view(), {"statut": "brouillon"}, name="brouillons"),
    path("publies/", views.ListeArticles.as_view(), {"statut": "publie"}, name="publies"),
]
```

```python
# apps/blog/views.py
class ListeArticles(ListView):
    def get_queryset(self):
        return Article.objects.filter(statut=self.kwargs["statut"])   # les kwargs de l'URL sont dans self.kwargs
```

En cas de **conflit** entre un argument capturé et un `kwargs` supplémentaire de même nom, c'est la valeur **supplémentaire** qui l'emporte.

### `re_path()` : règles précises

- Le motif est une expression régulière Python **appliquée avec `re.search`** : écrivez explicitement `^` (début) et `$` (fin) quand vous voulez une correspondance exacte.
- **Groupes nommés** `(?P<annee>[0-9]{4})` → arguments **nommés** de la vue, en `str` (aucune conversion). **Groupes non nommés** `([0-9]{4})` → arguments **positionnels** ; si le motif contient au moins un groupe nommé, les groupes non nommés sont **ignorés**.
- Pas de conversion de type : `annee` reste une chaîne.
- Une URL contenant une alternative `|` peut être **reconnue** mais pas **inversée** (`reverse` ne sait pas choisir).
- Un `re_path` qui sert de préfixe à `include()` ne doit **pas** se terminer par `$` (le reste de l'URL ne pourrait plus être résolu).

```python
from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r"^archives/(?P<annee>[0-9]{4})/(?P<mois>0[1-9]|1[0-2])/$", views.archives, name="archives-mois"),
]
```

### `include()` : formes acceptées

| Forme | Effet |
| --- | --- |
| `include("apps.blog.urls")` | Charge le module ; son `app_name` (s'il existe) devient l'**espace de noms d'application** |
| `include([path(...), path(...)])` | Liste de motifs **en ligne** (utile pour factoriser un préfixe) |
| `include((liste, "blog"))` | Tuple *(motifs, app_name)* : définit l'espace de noms d'application sans `app_name` dans le module |
| `include("apps.blog.urls", namespace="blog-v2")` | Définit l'**espace de noms d'instance** ; le module doit déclarer un `app_name` (sinon `ImproperlyConfigured`) |

```python
# config/urls.py
from django.urls import include, path

urlpatterns = [
    path("blog/", include("apps.blog.urls")),
    path("articles/<int:article_pk>/", include([                    # préfixe commun factorisé
        path("commentaires/", views.commentaires, name="commentaires"),
        path("commentaires/<int:pk>/", views.commentaire, name="commentaire"),
    ])),
    path("api/v1/", include("apps.blog.urls_api"), {"version": 1}),  # kwargs transmis à CHAQUE route incluse
]
```

- Les paramètres capturés par le **préfixe** (`article_pk`) sont **transmis** à toutes les vues incluses : celles-ci doivent les accepter.
- Les `kwargs` supplémentaires d'un `include()` sont passés à **chaque** vue de l'URLconf incluse (elles doivent tous les accepter, sinon `TypeError`).
- Un module peut être inclus **plusieurs fois** sous des préfixes différents ; combinez alors `namespace=` pour distinguer les instances.

### Espaces de noms : application et instance

> **Définition.** Un **espace de noms d'application** (`app_name`) identifie *l'application* qui fournit des routes (`blog`). Un **espace de noms d'instance** (`namespace=`) identifie *un déploiement particulier* de cette application (par exemple deux sites d'administration). Par défaut, l'instance porte le même nom que l'application.

```python
# config/urls.py : deux instances de la même application
urlpatterns = [
    path("blog-public/", include("apps.blog.urls", namespace="blog-public")),
    path("blog-interne/", include("apps.blog.urls", namespace="blog-interne")),
]
```

Pour résoudre `reverse("blog:detail", kwargs={"pk": 1})`, Django applique cette **stratégie** :

1. Il cherche l'**application** `blog`. Si aucune n'existe : `NoReverseMatch`.
2. Si un **indice d'application courante** est fourni (`current_app="blog-interne"`, ou `request.current_app`, que la balise `{% url %}` utilise automatiquement), il choisit **cette instance**.
3. Sinon, il prend l'**instance par défaut** : celle dont l'espace de noms d'instance **égale** l'`app_name`.
4. Sinon, la **dernière** instance déployée (la dernière du `urlpatterns`).

Les espaces de noms peuvent s'**imbriquer** (`admin:blog:article_changelist` : `admin` contient `blog` qui contient la route). Avec le site d'administration, `AdminSite(name="admin-interne")` crée une instance qui s'atteint par `admin-interne:index`.

```python
# Dans une vue d'une instance précise : orienter la résolution
from django.shortcuts import render

def vue(request):
    request.current_app = "blog-interne"          # {% url "blog:liste" %} dans le template ciblera cette instance
    return render(request, "blog/liste.html")
```

### URLconf et `django.contrib.auth.urls`

`include("django.contrib.auth.urls")` fournit des routes **sans espace de noms**, nommées `login`, `logout`, `password_change`, `password_change_done`, `password_reset`, `password_reset_done`, `password_reset_confirm` (avec `<uidb64>` et `<token>`) et `password_reset_complete` (voir « Authentification et autorisation »).

## Convertisseurs de chemin

Les parties entre chevrons `<convertisseur:nom>` capturent un segment de l'URL et le transmettent à la vue **comme argument nommé**, déjà converti en type Python.

| Convertisseur | Reconnaît | Type Python |
| --- | --- | --- |
| `str` (défaut) | Chaîne non vide **sans** `/` | `str` |
| `int` | Entier ≥ 0 | `int` |
| `slug` | Lettres, chiffres, `-`, `_` | `str` |
| `uuid` | UUID formaté | `uuid.UUID` |
| `path` | Chaîne **avec** `/` | `str` |

```python
# apps/blog/urls.py (extrait)
from django.http import HttpResponse
from django.urls import path
from . import views

def fichier(request, chemin: str) -> HttpResponse:
    return HttpResponse(f"Fichier demandé : {chemin}")

urlpatterns = [
    path("articles/<int:pk>/", views.detail_article),      # /articles/42/ → detail_article(request, pk=42)
    path("fichiers/<path:chemin>", fichier),               # /fichiers/a/b/c.txt → "a/b/c.txt"
]
```

> `<int:pk>` ne reconnaît que les entiers positifs : `/articles/abc/` donne directement une 404 sans que votre vue ne s'exécute.

### Convertisseur personnalisé

Un convertisseur est une classe avec un attribut `regex` et deux méthodes : `to_python` (URL → Python) et `to_url` (Python → URL, pour l'inversion).

```python
# apps/blog/converters.py
class AnneeQuatreChiffres:
    regex = r"[0-9]{4}"

    def to_python(self, valeur: str) -> int:
        return int(valeur)

    def to_url(self, valeur: int) -> str:
        return f"{valeur:04d}"
```

```python
# apps/blog/urls.py
from django.urls import path, register_converter
from . import views
from .converters import AnneeQuatreChiffres

register_converter(AnneeQuatreChiffres, "annee")

urlpatterns = [
    path("archives/<annee:annee>/", views.archives, name="archives-annee"),
]
```

### Expressions régulières : `re_path`

```python
from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r"^articles/(?P<annee>[0-9]{4})/$", views.archives),   # pour les cas complexes seulement
]
```

Préférez `path()` : plus lisible, plus sûr. Réservez `re_path` aux motifs impossibles à exprimer autrement.

## Noms d'URL et inversion

> **Règle : ne codez jamais une URL en dur.** Nommez la route (`name=`) et **inversez-la**. Si l'URL change, tout le site se met à jour sans modification.

```python
# python manage.py shell
from django.urls import reverse

print(reverse("blog:detail", kwargs={"pk": 42}))   # /blog/42/
print(reverse("blog:liste"))                      # /blog/
```

```django
<a href="{% url 'blog:detail' pk=article.pk %}">{{ article.titre }}</a>
```

```python
# apps/blog/models.py : URL canonique
from django.db import models
from django.urls import reverse

class Article(models.Model):
    def get_absolute_url(self) -> str:
        return reverse("blog:detail", kwargs={"pk": self.pk})
```

`get_absolute_url()` est une convention reconnue par l'admin (bouton « voir sur le site »), par `redirect(objet)` et par les sitemaps. Dans le code chargé à l'import (attributs de classe, `success_url`), utilisez **`reverse_lazy`** : l'inversion est alors différée jusqu'à l'utilisation.

## `reverse()`, `reverse_lazy()`, `resolve()` et `ResolverMatch` *(ajout)*

### `reverse()` : de la route à l'URL

```python
reverse(viewname, urlconf=None, args=None, kwargs=None, current_app=None, *, query=None, fragment=None)
```

| Paramètre | Rôle |
| --- | --- |
| `viewname` | Nom de route (`"blog:detail"`, espace de noms compris) ou **objet vue** (fonction ; déconseillé, car les routes à espace de noms ne peuvent pas être inversées ainsi) |
| `args` / `kwargs` | Arguments **positionnels** *ou* **nommés** de l'URL (**pas les deux** à la fois) |
| `urlconf` | URLconf à utiliser (par défaut : celui de la requête en cours, sinon `ROOT_URLCONF`) |
| `current_app` | Indice d'instance d'application (voir « Espaces de noms ») |
| `query` *(5.2)* | Paramètres de chaîne de requête : `dict`, `QueryDict`, liste de couples ou toute valeur acceptée par `urllib.parse.urlencode` ; encodés et ajoutés après `?` |
| `fragment` *(5.2)* | Ancre ajoutée après `#`, **sans encodage** |

Si aucune route ne correspond : **`NoReverseMatch`**. Le résultat est **déjà encodé** (`reverse("villes", args=["Orléans"])` donne `/Orl%C3%A9ans/`) : ne le ré-encodez pas avec `quote()`.

```python
# python manage.py shell
from django.urls import reverse

reverse("blog:detail", kwargs={"pk": 42})                          # '/blog/42/'
reverse("blog:archives", args=[2026, 11])                          # '/blog/archives/2026/11/'
reverse("blog:liste", query={"q": "orm", "page": 2}, fragment="resultats")
# '/blog/?q=orm&page=2#resultats'
reverse("blog:liste", query=[("tag", "python"), ("tag", "django")])  # '/blog/?tag=python&tag=django'
```

Avant 5.2, on assemblait la chaîne à la main (`reverse(...) + "?" + urlencode(...)`). Les convertisseurs personnalisés jouent un rôle : `to_url()` produit le segment, et s'il lève `ValueError`, la route est écartée de l'inversion.

### `reverse_lazy()`

Même signature, mais **évaluation différée** jusqu'à la première utilisation. Indispensable quand l'inversion a lieu **avant** le chargement des URLconf :

- attribut de classe d'une vue générique (`success_url = reverse_lazy("blog:liste")`) ;
- argument d'un décorateur (`@login_required(login_url=reverse_lazy("connexion"))`, `@permission_required(..., login_url=...)`) ;
- valeur par défaut d'un paramètre de fonction ou réglage (`LOGIN_URL` accepte directement un **nom** de route).

### `resolve()` : de l'URL à la route

```python
resolve(path, urlconf=None) -> ResolverMatch          # lève Resolver404 (sous-classe de Http404) si aucune route
```

| Attribut de `ResolverMatch` | Contenu |
| --- | --- |
| `func` | La vue appelée (pour une CBV : la fonction renvoyée par `as_view()`, qui expose `view_class` et `view_initkwargs`) |
| `args`, `kwargs` | Arguments transmis à la vue (capturés **et** supplémentaires) |
| `captured_kwargs` | Arguments **capturés dans l'URL** seulement |
| `extra_kwargs` | Arguments **supplémentaires** déclarés dans `path(..., kwargs={...})` |
| `url_name` | Nom de la route (`"detail"`) |
| `view_name` | Nom complet avec espaces de noms (`"blog:detail"`) |
| `route` | Motif de la route (`"<int:pk>/"`) |
| `app_name`, `app_names` | Espace de noms d'application (`"blog"`) et ses composantes |
| `namespace`, `namespaces` | Espace de noms d'instance et ses composantes |
| `tried` | Motifs essayés avant la correspondance |

Un `ResolverMatch` se « déplie » aussi en triplet : `vue, args, kwargs = resolve("/blog/42/")`.

```python
# Test : la bonne vue est branchée sur la bonne URL
from django.test import SimpleTestCase
from django.urls import resolve, reverse

from apps.blog import views

class RoutageTests(SimpleTestCase):
    def test_detail(self):
        correspondance = resolve("/blog/42/")
        self.assertEqual(correspondance.view_name, "blog:detail")
        self.assertIs(correspondance.func.view_class, views.DetailArticle)    # CBV
        self.assertEqual(correspondance.kwargs, {"pk": 42})

    def test_aller_retour(self):
        self.assertEqual(reverse("blog:detail", kwargs={"pk": 42}), "/blog/42/")
```

```python
# apps/accueil/context_processors.py : mettre en évidence l'entrée de menu active
def navigation(request):
    correspondance = request.resolver_match          # None avant la résolution (ex. middleware d'entrée)
    return {"route_active": correspondance.view_name if correspondance else None}
```

```django
<a class="{% if route_active == 'blog:liste' %}actif{% endif %}" href="{% url 'blog:liste' %}">Blog</a>
```

### Autres fonctions de `django.urls`

| Fonction | Rôle |
| --- | --- |
| `register_converter(classe, "nom")` | Enregistre un convertisseur de chemin |
| `get_script_prefix()` | Préfixe sous lequel l'application est montée (`"/"` à la racine). Utilisable **uniquement dans le cycle requête-réponse**. Normalement inutile : `reverse()` s'en charge |
| `is_valid_path(chemin, urlconf=None)` | `True` si le chemin correspond à une route (sans lever d'exception) |
| `translate_url(url, lang_code)` | Traduit une URL vers une autre langue (utilisé par le sélecteur de langue) |
| `get_resolver(urlconf=None)`, `set_urlconf()`, `get_urlconf()` | Accès bas niveau au résolveur courant |
| `NoReverseMatch`, `Resolver404` | Exceptions d'inversion et de résolution |

### Dans les templates

```django
{% url 'blog:detail' pk=article.pk %}                    {# affiche l'URL #}
{% url 'blog:detail' pk=article.pk as url_article %}     {# stocke l'URL dans une variable : pas d'erreur si la route n'existe pas #}
{% if url_article %}<a href="{{ url_article }}">Lire</a>{% endif %}
```

Sans `as`, une route introuvable lève `NoReverseMatch` (erreur 500) ; avec `as`, la variable reste vide.

## Redirections et raccourcis

```python
# apps/blog/views.py
from django.shortcuts import get_object_or_404, redirect
from .models import Article

def vers_liste(request):
    return redirect("blog:liste")                   # par nom d'URL

def vers_detail(request):
    return redirect("blog:detail", pk=42)           # par nom, avec arguments

def vers_article(request, pk: int):
    article = get_object_or_404(Article, pk=pk)
    return redirect(article)                        # utilise get_absolute_url()

def vers_site_externe(request):
    return redirect("https://exemple.com")          # URL absolue
```

```python
from django.urls import path
from django.views.generic import RedirectView

urlpatterns = [
    path("ancienne-page/", RedirectView.as_view(pattern_name="blog:liste", permanent=True)),
]
```

- `permanent=True` envoie un **301** (les moteurs de recherche transfèrent le référencement) ; sinon **302** (temporaire).
- Après un `POST` réussi, redirigez toujours (motif **Post/Redirect/Get**, section « Vues basées sur des fonctions (FBV) »).

## Pages d'erreur personnalisées

```python
# config/urls.py
handler404 = "apps.accueil.views.page_introuvable"
handler500 = "apps.accueil.views.erreur_serveur"
handler403 = "apps.accueil.views.acces_refuse"
handler400 = "apps.accueil.views.mauvaise_requete"
```

```python
# apps/accueil/views.py
from django.shortcuts import render

def page_introuvable(request, exception):
    return render(request, "404.html", status=404)

def erreur_serveur(request):
    return render(request, "500.html", status=500)

def acces_refuse(request, exception):
    return render(request, "403.html", status=403)

def mauvaise_requete(request, exception):
    return render(request, "400.html", status=400)
```

Plus simple : créez `templates/404.html` et `templates/500.html` ; Django les utilise automatiquement quand `DEBUG = False`. Attention : en `DEBUG = True`, Django affiche sa page technique à la place.

## Fichiers statiques et médias en développement

```python
# config/urls.py (à la suite de urlpatterns)
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

Cet utilitaire ne fonctionne **qu'avec `DEBUG = True`** : en production, un serveur web frontal ou un stockage cloud sert les médias (section « Fichiers statiques et médias »).

## Internationalisation des URL

```python
from django.conf.urls.i18n import i18n_patterns
from django.urls import path
from django.utils.translation import gettext_lazy as _

from apps.accueil import views

urlpatterns += i18n_patterns(
    path(_("a-propos/"), views.a_propos, name="a-propos"),   # /fr/a-propos/ · /en/about/
    prefix_default_language=False,
)
```

`i18n_patterns` ajoute un préfixe de langue (`/en/…`) et permet de traduire les segments eux-mêmes ; `prefix_default_language=False` laisse la langue par défaut sans préfixe.

## URL pour les API REST

```python
# apps/blog/urls_api.py (détails : section « API REST avec Django REST Framework »)
from rest_framework.routers import DefaultRouter
from .views_api import ArticleViewSet

router = DefaultRouter()
router.register("articles", ArticleViewSet, basename="article")
urlpatterns = router.urls

# config/urls.py
urlpatterns += [path("api/v1/", include("apps.blog.urls_api"))]
```

**Conventions REST** : noms de ressources au **pluriel** (`/articles/`), **verbes HTTP** pour les actions (plutôt que `/supprimer-article/`), **versionnement** dans l'URL (`/api/v1/`).

## Diagnostiquer les problèmes de routage

| Symptôme | Piste |
| --- | --- |
| `404` inattendue | Ordre des motifs, `/` final manquant (`APPEND_SLASH = True` par défaut redirige `/blog` vers `/blog/`, mais pas pour les `POST`), `include` mal placé |
| `NoReverseMatch` | Nom ou espace de noms incorrect, arguments manquants ou de mauvais type |
| Un motif en « masque » un autre | Placer le motif **le plus spécifique** en premier |
| URL non reconnue avec `i18n_patterns` | Préfixe de langue manquant |

```bash
python manage.py show_urls            # (django-extensions) liste toutes les routes
```

## À retenir

- URLconf = liste ordonnée ; **première correspondance gagnante**.
- `include` + `app_name` = routage modulaire ; **nommez** et **inversez** toujours (`reverse`, `{% url %}`, `get_absolute_url`).
- Les convertisseurs typent les arguments ; `re_path` en dernier recours.

- `path(route, view, kwargs=None, name=None)` ; `include()` accepte un module, une liste ou un tuple `(motifs, app_name)` ; `app_name` désigne l'**application**, `namespace` l'**instance**.
- `reverse()` accepte `args` **ou** `kwargs`, plus `query` et `fragment` *(5.2)* ; `reverse_lazy()` sert à tout ce qui est évalué avant le chargement des URLconf ; `resolve()` renvoie un `ResolverMatch` (`view_name`, `kwargs`, `route`…).

---

# Requête et réponse HTTP : `HttpRequest` et `HttpResponse` *(ajout)*

## Objectifs d'apprentissage

Savoir d'où vient chaque information de l'objet `request` et lui accorder le bon niveau de confiance ; lire correctement `GET`, `POST`, `FILES`, `COOKIES`, `headers` et `META` ; comprendre les attributs ajoutés par les middlewares (`user`, `session`, `site`…) ; manipuler les méthodes utiles (`get_host`, `build_absolute_uri`, `accepts`, `get_preferred_type`…) ; construire des réponses (`HttpResponse`, `JsonResponse`, `FileResponse`, `StreamingHttpResponse`, redirections) avec en-têtes et cookies ; connaître les précautions de sécurité propres à chaque donnée entrante.

## Vue d'ensemble

> **Définition.** Un objet **`HttpRequest`** (module `django.http`) est la représentation Python d'**une** requête HTTP. Il est **créé par Django** (jamais par vous, hors tests) à partir de ce que fournit le serveur d'application : un dictionnaire d'environnement **WSGI** (*PEP 3333*) ou une *scope* **ASGI**. Chaque vue le reçoit en **premier argument**. Une **`HttpResponse`**, à l'inverse, est **votre responsabilité** : la vue doit en construire une et la renvoyer.

Sous WSGI, la classe concrète est `WSGIRequest` ; sous ASGI, `ASGIRequest`. Les deux héritent de `HttpRequest` et exposent la même API. Tous les attributs sont à considérer comme **en lecture seule**, sauf mention contraire.

```text
Serveur (Gunicorn / Uvicorn)  ──environ / scope──>  WSGIRequest / ASGIRequest
                                                         │
          middlewares (ajoutent session, user, site…)  <─┘
                                                         │
                                                         v
                                                       vue(request, *args, **kwargs)
```

> **Principe de défiance.** Presque tout ce que contient `request` vient **du client** et peut être **falsifié** : paramètres, corps, cookies, la plupart des en-têtes (dont `User-Agent`, `Referer`, `Host`, `X-Forwarded-For`), nom et type MIME d'un fichier envoyé. Seuls quelques éléments sont fournis par le serveur (`REMOTE_ADDR` sous réserve de proxys, `wsgi.url_scheme`) ou par vos propres middlewares (`user`, `session`). **Validez** tout ce qui entre (formulaires, convertisseurs d'URL), **n'autorisez** jamais sur la foi d'une donnée client.

## Attributs de `HttpRequest` *(ajout)*

| Attribut | Type | Origine | Utilité et remarques |
| --- | --- | --- | --- |
| `request.method` | `str` | Ligne de requête | Toujours **en majuscules** (`"GET"`, `"POST"`…). Testez `request.method == "POST"`, **pas** `if request.POST` (un `POST` sans données donne un dictionnaire vide) |
| `request.path` | `str` | URL | Chemin complet, **sans** domaine ni chaîne de requête, **préfixe de script inclus** (ex. `/minfo/blog/42/`) |
| `request.path_info` | `str` | URL | Chemin **sans** préfixe de script (celui que l'URLconf voit). Préférez-le pour la logique de routage |
| `request.scheme` | `str` | Serveur / `SECURE_PROXY_SSL_HEADER` | `"http"` ou `"https"` |
| `request.encoding` | `str` ou `None` | Réglage | Encodage utilisé pour décoder `GET`/`POST` ; `None` signifie `DEFAULT_CHARSET`. **Modifiable** (à faire avant le premier accès à `GET`/`POST`) |
| `request.content_type` | `str` | En-tête `Content-Type` | Type MIME **sans** paramètres (`"multipart/form-data"`, `"application/json"`) |
| `request.content_params` | `dict` | En-tête `Content-Type` | Paramètres du type (`{"charset": "utf-8", "boundary": …}`) |
| `request.GET` | `QueryDict` | Chaîne de requête (`?a=1&b=2`) | Immuable (voir plus bas) |
| `request.POST` | `QueryDict` | Corps du formulaire | **Uniquement** pour `application/x-www-form-urlencoded` et `multipart/form-data`. Pour du JSON, lisez `request.body` |
| `request.FILES` | `MultiValueDict` | Corps `multipart/form-data` | Fichiers téléversés (objets `UploadedFile`). Vide si le `<form>` n'a pas `enctype="multipart/form-data"` ou si la méthode n'est pas `POST` |
| `request.COOKIES` | `dict[str, str]` | En-tête `Cookie` | Clés et valeurs sont des **chaînes**, **non signées** : le client en est maître |
| `request.body` | `bytes` | Corps de la requête | Corps **brut** (JSON, XML, binaire). Lu **en entier en mémoire** |
| `request.META` | `dict` | Serveur (environnement WSGI/ASGI) | Variables CGI et en-têtes `HTTP_*` (voir section suivante) |
| `request.headers` | `HttpHeaders` | Dérivé de `META` | En-têtes **insensibles à la casse** (voir plus bas) |
| `request.resolver_match` | `ResolverMatch` | URLconf | Informations sur la route trouvée (`url_name`, `view_name`, `namespace`, `kwargs`, `route`…). **Absent dans un middleware avant résolution** ; disponible dans `process_view()` et dans les vues |
| `request.multipart_parser_class` | classe | Réglage *(6.1)* | Classe qui analyse `multipart/form-data` (par défaut `django.http.multipartparser.MultiPartParser`). On peut la remplacer **par requête** (middleware ou vue) pour un traitement spécifique |

### Attributs posés par les middlewares

Ces attributs n'existent **que si le middleware correspondant** figure dans `MIDDLEWARE` (sinon `AttributeError`).

| Attribut | Middleware | Contenu |
| --- | --- | --- |
| `request.session` | `SessionMiddleware` | Objet de session, lisible et modifiable, de type dictionnaire (voir « Sessions » dans la section « Authentification et autorisation ») |
| `request.user` | `AuthenticationMiddleware` | Instance de `AUTH_USER_MODEL` ou `AnonymousUser` ; **paresseux** (la base n'est interrogée qu'au premier accès). Distinguez avec `request.user.is_authenticated` |
| `request.site` | `CurrentSiteMiddleware` | `Site` ou `RequestSite` du framework `django.contrib.sites` |
| `request.LANGUAGE_CODE` | `LocaleMiddleware` | Langue active retenue pour la requête (`"fr"`) |
| `request._messages` *(interne)* | `MessageMiddleware` | Stockage des messages ; utilisez l'API `django.contrib.messages`, pas cet attribut |

`request.htmx`, `request.tenant`… proviennent de **bibliothèques tierces** (`django-htmx`, `django-tenants`) et ne font pas partie de Django.

### Attributs que **votre** code peut poser

Django ne les crée pas, mais les **utilise** s'ils existent :

| Attribut | Effet |
| --- | --- |
| `request.current_app` | Utilisé par la balise `{% url %}` comme argument `current_app` de `reverse()` (résolution des espaces de noms d'instance) |
| `request.urlconf` | Remplace `ROOT_URLCONF` **pour cette requête** (URLconf selon le domaine, le locataire…). `None` rétablit `ROOT_URLCONF` |
| `request.exception_reporter_filter` | Remplace `DEFAULT_EXCEPTION_REPORTER_FILTER` (masquage de données dans les rapports d'erreur) |
| `request.exception_reporter_class` | Remplace `DEFAULT_EXCEPTION_REPORTER` |

```python
# apps/accueil/middleware.py : URLconf différente selon le sous-domaine
class UrlconfParHoteMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.get_host().startswith("api."):           # get_host() valide ALLOWED_HOSTS
            request.urlconf = "config.urls_api"             # module d'URL alternatif
        return self.get_response(request)
```

## `GET`, `POST` et `QueryDict` *(ajout)*

`request.GET` et `request.POST` sont des **`QueryDict`** (`django.http.QueryDict`) : un dictionnaire qui accepte **plusieurs valeurs par clé** (`<select multiple>`, cases à cocher de même nom, `?tag=a&tag=b`). Ils sont **immuables** pendant le cycle requête-réponse ; `copy()` renvoie une version **modifiable** (copie profonde).

```python
# python manage.py shell
from django.http import QueryDict

q = QueryDict("tag=python&tag=django&page=2")
print(q["tag"])                 # 'django'  → __getitem__ renvoie la DERNIÈRE valeur
print(q.get("page"))            # '2'       → toujours une chaîne
print(q.get("absent", "1"))     # '1'       → valeur par défaut
print(q.getlist("tag"))         # ['python', 'django']
print(q.dict())                 # {'tag': 'django', 'page': '2'} (dernière valeur de chaque clé)
print(list(q.lists()))          # [('tag', ['python', 'django']), ('page', ['2'])]
print(q.urlencode())            # 'tag=python&tag=django&page=2'

modifiable = q.copy()           # q lui-même est immuable
modifiable["page"] = "3"        # __setitem__ remplace par une liste d'un élément
modifiable.appendlist("tag", "orm")
print(modifiable.urlencode())
```

| Méthode | Rôle |
| --- | --- |
| `q[clé]` | **Dernière** valeur ; lève `MultiValueDictKeyError` (sous-classe de `KeyError`) si la clé est absente |
| `q.get(clé, défaut=None)` | Même logique avec valeur par défaut |
| `q.getlist(clé, défaut=None)` | **Toutes** les valeurs (liste ; vide si absente) |
| `q.lists()`, `q.items()`, `q.values()` | `lists()` : toutes les valeurs par clé ; `items()` / `values()` : **dernière** valeur seulement |
| `q.dict()` | Dictionnaire ordinaire (dernière valeur par clé) |
| `q.copy()` | Copie **modifiable** |
| `q.setlist()`, `q.appendlist()`, `q.update()`, `q.pop()`… | Modification (uniquement sur une copie modifiable) ; `update()` **ajoute** aux valeurs existantes |
| `q.urlencode(safe=None)` | Rend la chaîne de requête (utile pour conserver des filtres dans une pagination) |

**Précautions.**

- Toutes les valeurs sont des **chaînes** : convertissez et validez (`int(request.GET.get("page", "1"))` lève `ValueError` sur `?page=abc`). Mieux : passez par un **formulaire** ou un **convertisseur d'URL**.
- `request.GET.get("q")` n'est **jamais** un indicateur de confiance : échappez à l'affichage (automatique dans les templates), paramétrez les requêtes SQL (automatique avec l'ORM).
- Ne placez **pas** de secrets (jetons, mots de passe) dans l'URL : ils finissent dans les journaux, l'historique et l'en-tête `Referer`.
- Les limites `DATA_UPLOAD_MAX_NUMBER_FIELDS` (1000 par défaut) et `DATA_UPLOAD_MAX_MEMORY_SIZE` (2,5 Mo par défaut, corps hors fichiers) protègent contre les requêtes démesurées : dépassées, elles produisent une erreur **400**.

```python
# apps/blog/views.py : pagination qui conserve les filtres de la requête
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Article

def liste(request):
    parametres = request.GET.copy()          # copie modifiable
    parametres.pop("page", None)             # on retire l'ancienne page
    paginator = Paginator(Article.objects.publies(), 10)
    page = paginator.get_page(request.GET.get("page"))   # tolère les valeurs invalides (renvoie une page valide)
    return render(request, "blog/liste.html", {
        "page_obj": page,
        "filtres": parametres.urlencode(),   # « q=django&tag=orm » à réinjecter dans les liens
    })
```

```django
{# Alternative moderne (5.1) : la balise {% querystring %} fait ce travail #}
<a href="{% querystring page=page_obj.next_page_number %}">Suivant</a>
```

## `request.body`, JSON et flux *(ajout)*

`request.body` renvoie le corps brut (`bytes`). Une fois lu, il est **mis en cache** : on peut le relire. À l'inverse, lire le flux avec `request.read()`, `readline()`, `readlines()` ou en **itérant** sur la requête *consomme* le corps ; accéder ensuite à `request.body` lève `RawPostDataException`. Ce mode « fichier » permet de traiter de gros volumes sans tout charger (ex. `ET.iterparse(request)` pour un XML volumineux).

```python
# apps/blog/views_api.py : recevoir du JSON « à la main » (sans DRF)
import json

from django.http import HttpRequest, HttpResponseNotAllowed, JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST

from .models import Article, Commentaire

@require_POST
def ajouter_commentaire(request: HttpRequest, pk: int) -> JsonResponse:
    if request.content_type != "application/json":
        return JsonResponse({"erreur": "Content-Type attendu : application/json"}, status=415)
    try:
        donnees = json.loads(request.body)               # bytes → dict (UTF-8 attendu)
    except json.JSONDecodeError:
        return JsonResponse({"erreur": "JSON invalide"}, status=400)
    if not isinstance(donnees, dict) or not isinstance(donnees.get("texte"), str):
        return JsonResponse({"erreur": "Champ « texte » requis"}, status=422)

    article = get_object_or_404(Article.objects.publies(), pk=pk)
    commentaire = Commentaire.objects.create(article=article, auteur=request.user, texte=donnees["texte"][:2000])
    return JsonResponse({"id": commentaire.pk}, status=201)
```

> **CSRF et JSON.** Un `POST` JSON envoyé par le navigateur d'un utilisateur **connecté par cookie de session** reste soumis au contrôle CSRF : le client doit envoyer l'en-tête `X-CSRFToken` (section « Sécurité »). Ne désactivez pas `CsrfViewMiddleware` « parce que c'est du JSON ».

## `request.FILES` et `UploadedFile` *(ajout)*

Chaque valeur de `request.FILES` est un objet `UploadedFile` (`InMemoryUploadedFile` si le fichier est petit, `TemporaryUploadedFile` au-delà de `FILE_UPLOAD_MAX_MEMORY_SIZE`, 2,5 Mo par défaut).

| Attribut / méthode | Signification | Fiabilité |
| --- | --- | --- |
| `name` | Nom de fichier fourni par le client (déjà nettoyé de ses répertoires par Django) | **Falsifiable** |
| `size` | Taille en octets | Mesurée par Django |
| `content_type` | Type MIME **déclaré** par le client | **Falsifiable** |
| `charset`, `content_type_extra` | Paramètres du type déclaré | Falsifiables |
| `read()`, `chunks()`, `multiple_chunks()` | Lecture ; `chunks()` pour parcourir **sans tout charger** | — |

`request.FILES.getlist("pieces_jointes")` renvoie tous les fichiers d'un champ à sélection multiple. Les précautions (validation du contenu réel, renommage, stockage hors racine web) sont détaillées dans « Téléversement de fichiers » et « Sécurité des fichiers téléversés ».

## `request.COOKIES` et cookies signés *(ajout)*

```python
# apps/accueil/views.py
from django.http import HttpResponse

def theme(request):
    choix = request.COOKIES.get("theme", "clair")            # lecture : chaîne non fiable
    if choix not in {"clair", "sombre"}:                      # liste blanche
        choix = "clair"
    reponse = HttpResponse(f"Thème : {choix}")
    reponse.set_cookie("theme", choix, max_age=60 * 60 * 24 * 365, secure=True,
                       httponly=False, samesite="Lax")        # lisible par JS : préférence non sensible
    return reponse

def avec_cookie_signe(request):
    reponse = HttpResponse("ok")
    reponse.set_signed_cookie("visite", "1", salt="accueil.visite", max_age=3600, httponly=True, secure=True)
    return reponse

def lire_cookie_signe(request):
    # BadSignature si altéré ; SignatureExpired si plus vieux que max_age ; défaut fourni → exceptions supprimées
    valeur = request.get_signed_cookie("visite", default=None, salt="accueil.visite", max_age=3600)
    return HttpResponse(valeur or "absent ou invalide")
```

Un **cookie signé** est *authentifié* (toute altération est détectée) mais **pas chiffré** : le client peut le **lire**. N'y mettez ni secret ni donnée personnelle. Pour de vraies données de session, utilisez `request.session`.

## `request.headers` : les en-têtes HTTP *(ajout)*

`request.headers` est un objet de type dictionnaire (`HttpHeaders`), **insensible à la casse**, construit à partir des clés `HTTP_*` de `META` plus `Content-Length` et `Content-Type`. À l'affichage, les noms sont en casse « titre » (`User-Agent`).

```python
ua = request.headers.get("User-Agent")
ua = request.headers["user-agent"]          # même résultat ; KeyError si absent
if "Authorization" in request.headers: ...
est_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"   # convention (jQuery) : non garantie
```

```django
{# Dans un template : tirets remplacés par des soulignés #}
{{ request.headers.user_agent }}
```

| En-tête usuel | Sens | Précaution |
| --- | --- | --- |
| `Host` | Nom de domaine demandé | Utilisez `request.get_host()` (validé par `ALLOWED_HOSTS`), **pas** l'en-tête brut |
| `User-Agent` | Logiciel client | Falsifiable ; ne servez pas à autoriser |
| `Accept`, `Accept-Language`, `Accept-Encoding` | Préférences du client | Voir `accepts()` / `get_preferred_type()` ; si la réponse en dépend, ajoutez `Vary` |
| `Referer` | Page d'origine | Falsifiable, souvent absent ; ne pas s'y fier pour la sécurité |
| `Origin` | Origine de la requête (CORS, CSRF) | Contrôlé par le navigateur, mais absent hors navigateur |
| `Authorization` | Identifiants (Basic, Bearer) | **Ne jamais journaliser** |
| `Cookie` | Cookies | Déjà analysés dans `request.COOKIES` |
| `X-Forwarded-For`, `X-Forwarded-Proto`, `X-Forwarded-Host` | Ajoutés par les proxys | **Falsifiables** si le proxy ne les réécrit pas (voir `META` et section « Sécurité ») |
| `If-None-Match`, `If-Modified-Since` | Requêtes conditionnelles | Utilisés par `ConditionalGetMiddleware` et `@condition` |
| `X-CSRFToken` | Jeton CSRF (AJAX) | Nom configurable (`CSRF_HEADER_NAME`) |

## `request.META` : variables du serveur et en-têtes bruts *(ajout)*

> **Définition.** `request.META` est un **dictionnaire Python ordinaire** contenant les variables que le serveur d'application transmet à Django. Sous **WSGI**, c'est (une copie de) l'`environ` de la *PEP 3333* ; sous **ASGI**, Django le **reconstitue** à partir de la *scope* pour offrir les mêmes clés. Il mêle trois familles : variables de style **CGI** (fournies par le serveur), **en-têtes HTTP** (préfixés `HTTP_`) et clés techniques **`wsgi.*`**.

**Conversion des en-têtes en clés `META`.** Sauf `Content-Length` et `Content-Type` (clés `CONTENT_LENGTH` et `CONTENT_TYPE`, **sans** préfixe), un en-tête devient une clé en **majuscules**, **tirets → soulignés**, préfixée par **`HTTP_`** : `X-Bender` → `HTTP_X_BENDER`. Conséquence : `X-Forwarded-For` et `X_Forwarded_For` donneraient la **même** clé ; pour éviter cette usurpation, le serveur de développement (`runserver`), Nginx et Apache ≥ 2.4 **suppriment** les en-têtes contenant un souligné.

| Clé | Famille / origine | Type | Signification | Fiabilité et précautions |
| --- | --- | --- | --- | --- |
| `REQUEST_METHOD` | CGI / serveur | `str` | Verbe HTTP | Fiable (préférez `request.method`) |
| `SCRIPT_NAME` | CGI / serveur | `str` | Préfixe sous lequel l'application est montée (souvent `""`) | Défini par le déploiement |
| `PATH_INFO` | CGI / serveur | `str` | Chemin après `SCRIPT_NAME` | Utilisez `request.path_info` |
| `QUERY_STRING` | CGI / serveur | `str` | Chaîne de requête **non analysée** | Préférez `request.GET` |
| `CONTENT_TYPE` | En-tête | `str` | Type du corps | Client |
| `CONTENT_LENGTH` | En-tête | `str` | Taille **déclarée** du corps (chaîne, parfois vide) | Client ; Django ne lit pas plus que la taille déclarée |
| `SERVER_NAME`, `SERVER_PORT` | CGI / serveur | `str` | Nom et port **du serveur** (le port est une chaîne) | Dépendent de la configuration du serveur |
| `SERVER_PROTOCOL` | CGI / serveur (WSGI) | `str` | Ex. `"HTTP/1.1"` | Fiable |
| `REMOTE_ADDR` | CGI / serveur | `str` | Adresse IP du **correspondant TCP direct** | Derrière un proxy, c'est **l'IP du proxy** (voir ci-dessous) |
| `REMOTE_HOST`, `REMOTE_PORT` | CGI / serveur | `str` | Nom d'hôte (souvent vide) et port du client | Informatifs ; `REMOTE_PORT` selon le serveur |
| `REMOTE_USER` | CGI / serveur | `str` | Utilisateur authentifié **par le serveur web** (Apache, SSO) | Utilisé par `RemoteUserMiddleware` ; ne le faites confiance que si le serveur est la seule porte d'entrée |
| `HTTP_HOST` | En-tête | `str` | Domaine demandé | **Non validé** dans `META` ; utilisez `get_host()` |
| `HTTP_USER_AGENT` | En-tête | `str` | Identification du client | Falsifiable |
| `HTTP_ACCEPT`, `HTTP_ACCEPT_LANGUAGE`, `HTTP_ACCEPT_ENCODING` | En-tête | `str` | Préférences de contenu, langue, compression | Préférences, pas des ordres |
| `HTTP_REFERER` | En-tête | `str` | Page précédente | Falsifiable, facultatif |
| `HTTP_ORIGIN` | En-tête | `str` | Origine de la requête | Posé par les navigateurs ; vérifié par `CsrfViewMiddleware` |
| `HTTP_COOKIE` | En-tête | `str` | Cookies bruts | Utilisez `request.COOKIES` |
| `HTTP_AUTHORIZATION` | En-tête | `str` | Identifiants | Sensible ; **certains serveurs ne le transmettent pas** (Apache + mod_wsgi : `WSGIPassAuthorization On`) |
| `HTTP_X_FORWARDED_FOR` | En-tête (proxy) | `str` | Liste d'IP « client, proxy1, proxy2 » | **Falsifiable** : le client peut en fournir une valeur de départ |
| `HTTP_X_FORWARDED_PROTO` / `_HOST` / `_PORT` | En-tête (proxy) | `str` | Schéma, hôte, port d'origine | N'ont d'effet dans Django que via `SECURE_PROXY_SSL_HEADER`, `USE_X_FORWARDED_HOST`, `USE_X_FORWARDED_PORT` |
| `HTTP_X_CSRFTOKEN` | En-tête | `str` | Jeton CSRF envoyé en AJAX | Comparé au jeton attendu |
| `HTTP_IF_NONE_MATCH`, `HTTP_IF_MODIFIED_SINCE` | En-tête | `str` | Validation de cache | Gérés par `ConditionalGetMiddleware` |
| `wsgi.url_scheme` | WSGI | `str` | `"http"` ou `"https"` selon le serveur | Base de `is_secure()` |
| `wsgi.input`, `wsgi.errors` | WSGI | flux | Flux du corps et des erreurs | Utilisez `request.read()` / les journaux |
| `wsgi.version`, `wsgi.multithread`, `wsgi.multiprocess`, `wsgi.run_once` | WSGI | divers | Capacités du serveur | Informatif ; **absents sous ASGI** |

**Autres variables possibles.** Selon le serveur, des **variables d'environnement du processus** peuvent s'y retrouver : le serveur de développement (`runserver`) y copie l'environnement du processus ; certains serveurs (Apache) y ajoutent leurs propres variables. Les clés `META` ne sont donc **pas** identiques d'un serveur à l'autre : n'écrivez pas de code qui dépend de clés exotiques sans les tester.

```python
# apps/accueil/reseau.py : adresse IP du client, de façon défendable
from django.conf import settings
from django.http import HttpRequest

def adresse_client(request: HttpRequest) -> str:
    """IP du client réel, en ne croyant que les proxys que VOUS exploitez.

    TRUSTED_PROXY_COUNT = nombre d'adresses que VOTRE infrastructure ajoute à X-Forwarded-For
    (Nginx seul : 1 ; CDN puis Nginx : 2). 0 = pas de proxy : on prend REMOTE_ADDR.
    """
    nombre = getattr(settings, "TRUSTED_PROXY_COUNT", 0)
    if nombre:
        parties = [p.strip() for p in request.META.get("HTTP_X_FORWARDED_FOR", "").split(",") if p.strip()]
        if len(parties) >= nombre:
            return parties[-nombre]          # on compte depuis la DROITE : la gauche est contrôlée par le client
    return request.META.get("REMOTE_ADDR", "")
```

```python
# settings.py
TRUSTED_PROXY_COUNT = 1                      # réglage personnalisé (n'existe pas dans Django)
```

**Précautions essentielles avec `META`.**

1. **`REMOTE_ADDR` derrière un proxy** vaut l'adresse **du proxy**. Lire l'IP dans `X-Forwarded-For` **sans** précaution est une faille classique : un client peut envoyer son propre `X-Forwarded-For: 1.2.3.4` pour contourner une limitation de débit ou une liste d'adresses autorisées. Django **n'a pas** de réglage « faire confiance à X-Forwarded-For » ; la règle sûre est de compter les valeurs **depuis la droite**, comme ci-dessus.
2. **Hôte** : `request.META["HTTP_HOST"]` n'est **pas** validé ; `request.get_host()` l'est (`ALLOWED_HOSTS`, lève `DisallowedHost`). Pour construire des liens absolus (e-mails), utilisez `request.build_absolute_uri()` ou `get_current_site()`, jamais l'en-tête brut.
3. **Plusieurs proxys** : `get_host()` ne gère pas seul une chaîne de proxys qui accumulent des valeurs séparées par des virgules ; la documentation propose un middleware qui ne garde que la valeur du proxy le plus proche, placé **avant** `CommonMiddleware` et `CsrfViewMiddleware`.
4. **Ne jamais exposer `META`** : l'afficher dans une page publique, un journal partagé ou un rapport d'erreur peut divulguer cookies, jetons `Authorization`, adresses internes et, selon le serveur, variables d'environnement (secrets). La page technique de `DEBUG = True` affiche `META` : une raison de plus de ne **jamais** l'activer en production.
5. **Écriture** : on peut lire `META` librement ; y **écrire** (par exemple pour « réécrire » un en-tête dans un middleware) est possible mais doit rester l'exception, documentée et placée en tête de pile.
6. **Valeurs de type `str`** même pour les nombres (`SERVER_PORT`, `CONTENT_LENGTH`) : convertissez prudemment.
7. **Préférez les accesseurs de haut niveau** (`headers`, `get_host()`, `get_port()`, `is_secure()`, `scheme`) : ils sont portables entre WSGI et ASGI et gèrent les cas particuliers.

## Méthodes de `HttpRequest` *(ajout)*

| Méthode | Rôle | Remarques |
| --- | --- | --- |
| `get_host()` | Hôte d'origine (avec port éventuel) à partir de `X-Forwarded-Host` (**si** `USE_X_FORWARDED_HOST = True`) puis `Host`, sinon `SERVER_NAME` + `SERVER_PORT` | Lève `DisallowedHost` si absent de `ALLOWED_HOSTS` ou invalide |
| `get_port()` | Port d'origine (`X-Forwarded-Port` si `USE_X_FORWARDED_PORT`, sinon `SERVER_PORT`) | Renvoie une chaîne |
| `get_full_path()` | `path` + chaîne de requête (`/blog/?q=a`) | Idéal pour `?next=` |
| `get_full_path_info()` | Idem avec `path_info` | |
| `build_absolute_uri(location=None)` | URI absolue (schéma + hôte + chemin) | Sans argument : URL de la requête ; un chemin (`"/bands/"`) est complété ; une URL absolue est inchangée. **Garde toujours le schéma de la requête courante** |
| `is_secure()` | `True` si la requête est en HTTPS | Dépend du serveur et, derrière un proxy, de `SECURE_PROXY_SSL_HEADER` |
| `accepts(mime_type)` | `True` si l'en-tête `Accept` admet ce type | Avec `Accept: */*` (navigateurs), renvoie `True` pour tout |
| `get_preferred_type(media_types)` | Type préféré **parmi ceux que vous proposez**, selon `Accept` et les pondérations `q` ; `None` si aucun ne convient | Avec `*/*`, renvoie le **premier** de la liste. Combinez avec `vary_on_headers("Accept")` si un cache est actif |
| `get_signed_cookie(key, default=RAISE_ERROR, salt="", max_age=None)` | Lit un cookie signé | Voir plus haut ; `BadSignature` / `SignatureExpired` |
| `read(size=None)`, `readline()`, `readlines()`, `__iter__()` | Lecture « fichier » du corps | Consomme le flux (ne combinez pas avec `body`) |
| `auser()` | **Coroutine** : équivalent asynchrone de `request.user` | À utiliser dans les vues `async` : `user = await request.auser()` |

```python
# apps/blog/views.py : une même URL, HTML ou JSON selon l'en-tête Accept
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.vary import vary_on_headers

from .models import Article

@vary_on_headers("Accept")                                   # le cache doit distinguer les variantes
def detail(request, pk: int):
    article = get_object_or_404(Article.objects.publies(), pk=pk)
    type_prefere = request.get_preferred_type(["text/html", "application/json"])
    if type_prefere == "application/json":
        return JsonResponse({"id": article.pk, "titre": article.titre})
    if type_prefere == "text/html":
        return render(request, "blog/detail.html", {"article": article})
    return JsonResponse({"erreur": "Format non acceptable"}, status=406)
```

## `HttpResponse` *(ajout)*

Constructeur (signature de la documentation officielle) :

```python
HttpResponse(content=b"", content_type=None, status=200, reason=None, charset=None, headers=None)
```

| Paramètre | Valeurs / rôle |
| --- | --- |
| `content` | `str`, `bytes`, `memoryview` ou **itérateur** de chaînes/octets (consommé immédiatement ; pour un vrai flux, voir `StreamingHttpResponse`) |
| `content_type` | Type MIME éventuellement suivi du charset ; par défaut `text/html; charset=utf-8` |
| `status` | Code HTTP ; on peut utiliser `http.HTTPStatus` (`HTTPStatus.NO_CONTENT`) |
| `reason` | Phrase d'état (par défaut, la phrase standard du code) |
| `charset` | Encodage de la réponse ; sinon déduit de `content_type`, sinon `DEFAULT_CHARSET` |
| `headers` | Dictionnaire d'en-têtes |

| Attribut | Rôle |
| --- | --- |
| `response.content` | Contenu en `bytes` |
| `response.text` | Contenu décodé (`str`) |
| `response.status_code`, `response.reason_phrase` | Code et phrase d'état (la phrase suit le code tant qu'elle n'est pas fixée explicitement) |
| `response.headers` | En-têtes (insensibles à la casse) **sauf `Set-Cookie`** |
| `response.cookies` | `http.cookies.SimpleCookie` des cookies à envoyer |
| `response.charset` | Encodage utilisé |
| `response.streaming` | `False` (toujours) ; `True` pour une réponse en flux |
| `response.closed` | `True` une fois la réponse fermée |

```python
# apps/accueil/views.py
from http import HTTPStatus
from django.http import HttpResponse
from django.utils.cache import patch_cache_control, patch_vary_headers

def exemple(request):
    r = HttpResponse("Bonjour", content_type="text/plain; charset=utf-8", status=HTTPStatus.OK)
    r.headers["X-Mon-En-Tete"] = "valeur"            # ou r["X-Mon-En-Tete"] = "valeur"
    patch_vary_headers(r, ["Accept-Language"])        # ajoute à Vary sans écraser les valeurs des middlewares
    patch_cache_control(r, max_age=60, public=True)   # idem pour Cache-Control
    r.write("\nDeuxième ligne")                      # la réponse est un objet « fichier »
    return r
```

> Un en-tête contenant un retour à la ligne (CR ou LF) lève `BadHeaderError` : protection contre l'**injection d'en-têtes** (*header injection*). Ne copiez jamais une valeur utilisateur dans un en-tête sans la valider.

### Cookies : `set_cookie`, `set_signed_cookie`, `delete_cookie`

```python
response.set_cookie(key, value="", max_age=None, expires=None, path="/", domain=None,
                    secure=False, httponly=False, samesite=None)
```

| Paramètre | Rôle |
| --- | --- |
| `max_age` | Durée de vie en secondes (ou `timedelta`) ; `None` = cookie de **session de navigateur** ; `expires` est alors calculé |
| `expires` | Date d'expiration (`datetime` UTC ou chaîne HTTP) ; `max_age` est alors calculé |
| `path` | Chemin auquel le cookie s'applique (`"/"` par défaut) |
| `domain` | `None` = domaine exact ; `"exemple.fr"` rend le cookie lisible par les sous-domaines |
| `secure` | `True` : envoyé en **HTTPS uniquement** |
| `httponly` | `True` : **illisible** par JavaScript (atténue le vol par XSS) |
| `samesite` | `"Lax"`, `"Strict"` ou `"None"` (la chaîne) : limite l'envoi dans les requêtes inter-sites ; défense en profondeur, **pas** un remplacement du CSRF |

`set_signed_cookie` accepte les mêmes paramètres plus `salt` ; `delete_cookie(key, path="/", domain=None, samesite=None)` doit recevoir les **mêmes** `path` et `domain` que lors de la création, sinon le cookie n'est pas supprimé. Taille maximale réaliste d'un cookie : **4096 octets** (Django ne lève pas d'erreur, mais de nombreux navigateurs ignorent les cookies trop gros).

### Sous-classes de réponse

| Classe | Statut | Usage |
| --- | --- | --- |
| `HttpResponseRedirect(url)` | 302 (307 si `preserve_request=True`) | Redirection temporaire ; attribut `url` ; paramètre `max_length` *(6.1)* pour surcharger la longueur maximale de l'URL (le raccourci `redirect()` l'accepte aussi) |
| `HttpResponsePermanentRedirect(url)` | 301 (308 si `preserve_request=True`) | Redirection permanente |
| `HttpResponseNotModified()` | 304 | Sans contenu |
| `HttpResponseBadRequest()` | 400 | |
| `HttpResponseForbidden()` | 403 | |
| `HttpResponseNotFound()` | 404 | |
| `HttpResponseNotAllowed(["GET", "POST"])` | 405 | Le premier argument (méthodes permises) est **obligatoire** |
| `HttpResponseGone()` | 410 | |
| `HttpResponseServerError()` | 500 | |

*302/301 transforment un `POST` redirigé en `GET` ; 307/308 conservent la méthode et le corps (`preserve_request=True`).* Pour un code sans classe dédiée, créez la vôtre :

```python
from http import HTTPStatus
from django.http import HttpResponse

class HttpResponseNoContent(HttpResponse):
    status_code = HTTPStatus.NO_CONTENT
```

### `JsonResponse`

```python
JsonResponse(data, encoder=DjangoJSONEncoder, safe=True, json_dumps_params=None, **kwargs)
```

- `data` doit être un `dict` ; pour une liste ou autre, passez `safe=False` (une API basée sur des objets `dict` est toutefois plus évolutive).
- `DjangoJSONEncoder` gère en plus `datetime`, `date`, `time`, `Decimal`, `UUID`, `timedelta` et les chaînes « paresseuses » (traductions).
- `json_dumps_params={"ensure_ascii": False, "indent": 2}` règle `json.dumps`.

### `StreamingHttpResponse` et `FileResponse`

```python
# apps/accueil/views.py : export CSV en flux (gros volumes)
import csv

from django.http import FileResponse, StreamingHttpResponse
from django.shortcuts import get_object_or_404

from apps.blog.models import Article, Document

class Tampon:
    def write(self, valeur):                       # csv.writer attend un objet doté de write()
        return valeur

def export_streaming(request):
    ecrivain = csv.writer(Tampon())
    lignes = (ecrivain.writerow([a.pk, a.titre]) for a in Article.objects.publies().iterator(chunk_size=2000))
    return StreamingHttpResponse(lignes, content_type="text/csv",
                                 headers={"Content-Disposition": 'attachment; filename="articles.csv"'})

def telecharger(request, pk: int):
    document = get_object_or_404(Document, pk=pk, proprietaire=request.user)       # contrôle de propriété
    return FileResponse(document.fichier.open("rb"), as_attachment=True, filename="rapport.pdf")
```

- **`StreamingHttpResponse`** : n'a ni `content` ni `text` ; on itère sur `streaming_content`. Sous **WSGI** il occupe un *worker* pendant toute la durée du flux ; sous **ASGI**, l'itérateur doit être **asynchrone**. Les middlewares qui ont besoin du contenu (ETag, `Content-Length`) ne peuvent pas fonctionner dessus.
- **`FileResponse(open_file, as_attachment=False, filename="")`** : sous-classe optimisée pour les fichiers binaires ; déduit `Content-Length` et `Content-Type`. **Ne l'ouvrez pas avec `with`** (la réponse ferme le fichier). Avec `io.BytesIO`, faites `seek(0)` avant. `as_attachment=True` force le téléchargement (`Content-Disposition: attachment`).
- **Sécurité des téléchargements** : ne construisez **jamais** un chemin de fichier à partir d'une valeur utilisateur sans contrôle (traversée de chemin) ; vérifiez le droit d'accès avant de servir.

### `TemplateResponse`

```python
# apps/blog/views.py
from django.template.response import TemplateResponse

def liste(request):
    return TemplateResponse(request, "blog/liste.html", {"articles": Article.objects.publies()})
```

Une `TemplateResponse` (module `django.template.response`) **retarde le rendu** : un décorateur ou un middleware (`process_template_response`) peut encore modifier `response.context_data` ou `response.template_name` **avant** le rendu final. `response.render()` effectue le rendu, `response.is_rendered` l'indique, `add_post_render_callback(fn)` enregistre un rappel exécuté après le rendu. Les vues génériques (`TemplateView`, `ListView`…) renvoient des `TemplateResponse`.

## Exceptions HTTP utiles *(ajout)*

| Exception | Module | Réponse |
| --- | --- | --- |
| `Http404` | `django.http` | 404 |
| `PermissionDenied` | `django.core.exceptions` | 403 |
| `BadRequest` | `django.core.exceptions` | 400 |
| `SuspiciousOperation` (et sous-classes : `DisallowedHost`, `RequestDataTooBig`, `TooManyFieldsSent`, `SuspiciousFileOperation`…) | `django.core.exceptions` | 400, journalisée dans le logger `django.security.*` |
| `Resolver404` | `django.urls` | 404 (sous-classe de `Http404`) |

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| Tester `if request.POST:` pour détecter un envoi | `if request.method == "POST":` |
| Lire un corps JSON dans `request.POST` | `json.loads(request.body)` |
| Se fier à `HTTP_X_FORWARDED_FOR` ou à `HTTP_HOST` bruts | `get_host()` ; compter depuis la droite derrière des proxys de confiance |
| `request.user` absent (`AttributeError`) | Vérifier `MIDDLEWARE` (`SessionMiddleware` puis `AuthenticationMiddleware`) |
| Modifier `request.GET` / `request.POST` | `request.GET.copy()` |
| Faire confiance à `UploadedFile.content_type` ou `name` | Valider le contenu réel (section « Sécurité des fichiers téléversés ») |
| Cookie « supprimé » qui persiste | Réutiliser les mêmes `path` et `domain` dans `delete_cookie` |
| `request.body` après `request.read()` | `RawPostDataException` : choisissez un seul mode de lecture |

## À retenir

- `HttpRequest` est construit par Django à partir de l'environnement WSGI/ASGI ; **presque tout vient du client** et doit être validé.
- `GET`/`POST` sont des `QueryDict` immuables à valeurs multiples ; `FILES` contient des `UploadedFile` ; `body` sert au JSON et au binaire.
- `META` regroupe variables CGI, en-têtes `HTTP_*` et clés `wsgi.*` ; préférez `headers`, `get_host()`, `is_secure()`, et ne faites confiance à `X-Forwarded-*` que derrière **vos** proxys.
- `user`, `session`, `site`, `LANGUAGE_CODE` n'existent que si le middleware correspondant est actif.
- Côté réponse : `HttpResponse` (en-têtes, cookies `secure`/`httponly`/`samesite`), `JsonResponse`, `FileResponse`, `StreamingHttpResponse`, `TemplateResponse`, redirections 301/302/307/308.

---

# Vues

## Objectifs d'apprentissage

Définir ce qu'est une vue ; écrire des vues fonctions (FBV) et classes (CBV) ; gérer les méthodes HTTP, le motif Post/Redirect/Get et les erreurs ; maîtriser les vues génériques et les mixins ; choisir FBV ou CBV ; écrire une vue asynchrone ; organiser les vues d'une grosse application.

## Qu'est-ce qu'une vue ?

> **Définition.** Une **vue** est un *appelable* Python qui reçoit un objet **`HttpRequest`** (et les paramètres capturés dans l'URL) et renvoie un objet **`HttpResponse`** (HTML, JSON, redirection, fichier, erreur…) ou lève une exception HTTP.

Django convertit les exceptions `Http404` et `PermissionDenied` en réponses 404 et 403 ; toute autre exception non gérée produit une 500.

## Vues basées sur des fonctions (FBV)

```python
# apps/blog/views.py
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from .models import Article

def liste_articles(request: HttpRequest) -> HttpResponse:
    articles = Article.objects.publies().select_related("auteur")
    return render(request, "blog/liste.html", {"articles": articles})

def detail_article(request: HttpRequest, pk: int) -> HttpResponse:
    article = get_object_or_404(Article.objects.publies(), pk=pk)    # 404 automatique si absent
    return render(request, "blog/detail.html", {"article": article})

def detail_par_slug(request: HttpRequest, slug: str) -> HttpResponse:
    article = get_object_or_404(Article.objects.publies(), slug=slug)
    return render(request, "blog/detail.html", {"article": article})

def archives(request: HttpRequest, annee: int, mois: int | None = None) -> HttpResponse:
    articles = Article.objects.publies().filter(publie_le__year=annee)
    if mois is not None:
        articles = articles.filter(publie_le__month=mois)
    return render(request, "blog/liste.html", {"articles": articles})

def api_articles(request: HttpRequest) -> JsonResponse:
    return JsonResponse({"articles": list(Article.objects.values("id", "titre"))})
```

- **`render(request, gabarit, contexte)`** charge un template, le rend avec le contexte et renvoie un `HttpResponse`.
- **`get_object_or_404`** évite le `try/except DoesNotExist` répétitif. Lui passer un **QuerySet filtré** (`Article.objects.publies()`) applique la règle métier : un brouillon donne 404.
- Un `QuerySet` étant paresseux, rien ne s'exécute tant que le template ne l'itère pas.

### Gérer les méthodes HTTP : le motif Post/Redirect/Get

```python
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from .forms import ArticleForm

@require_http_methods(["GET", "POST"])
def creer_article(request):
    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.auteur = request.user
            article.save()
            form.save_m2m()                     # nécessaire après commit=False (relations ManyToMany)
            return redirect(article)            # Post/Redirect/Get
    else:
        form = ArticleForm()
    return render(request, "blog/formulaire.html", {"form": form})
```

**Post/Redirect/Get (PRG)** : après un `POST` valide, on **redirige** vers une page en `GET`. Ainsi, rafraîchir la page ne renvoie pas le formulaire (pas de double création) et le bouton « précédent » se comporte normalement.

### Objets `request` et réponses utiles

| `request` | Contenu |
| --- | --- |
| `request.method` | `"GET"`, `"POST"`… |
| `request.GET`, `request.POST` | Dictionnaires de paramètres (`QueryDict`, accepte plusieurs valeurs par clé : `getlist`) |
| `request.FILES` | Fichiers envoyés |
| `request.body`, `request.headers`, `request.COOKIES`, `request.META` | Corps brut, en-têtes, cookies, variables d'environnement WSGI |
| `request.user`, `request.session` | Utilisateur et session (ajoutés par les middlewares) |
| `request.htmx` | Requête HTMX (avec `django-htmx`) |

Réponses : `HttpResponse`, `JsonResponse`, `HttpResponseRedirect`, `FileResponse`, `StreamingHttpResponse`, `HttpResponseNotFound`, `HttpResponseForbidden`, `HttpResponseNotAllowed`, et le raccourci `render()`.

> **Pour aller plus loin.** Chaque attribut de `request` (origine, type, fiabilité), le détail de `request.META` et de `request.headers`, les cookies, les fichiers et toutes les classes de réponse sont décrits dans la section « Requête et réponse HTTP : `HttpRequest` et `HttpResponse` », qui précède ce chapitre.

## Décorateurs de vue

```python
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponse
from django.views.decorators.cache import cache_page

@login_required                                                 # redirige vers LOGIN_URL
@permission_required("blog.publish_article", raise_exception=True)
@cache_page(60 * 15)
def tableau_de_bord(request):
    return HttpResponse("Tableau de bord")
```

Décorateurs usuels : `require_GET`, `require_POST`, `require_http_methods`, `login_required`, `permission_required`, `cache_page`, `never_cache`, `vary_on_headers`. `csrf_exempt` (désactivation de la protection CSRF) est **à éviter** : voir la section « Sécurité ». Avec **`LoginRequiredMiddleware`** (5.1), toutes les vues exigent la connexion **par défaut** ; exemptez les vues publiques avec `@login_not_required`.

## Vues basées sur des classes (CBV)

Une CBV regroupe la logique **par méthode HTTP** (méthodes `get`, `post`…) et permet l'**héritage** et les **mixins**.

```python
# apps/accueil/views.py
import csv

from django.http import HttpResponse
from django.views import View
from django.views.generic import TemplateView

from apps.blog.models import Article

class Accueil(TemplateView):
    template_name = "accueil.html"

    def get_context_data(self, **kwargs):
        contexte = super().get_context_data(**kwargs)
        contexte["derniers"] = Article.objects.publies()[:5]
        return contexte

class ExportCsv(View):
    def get(self, request, *args, **kwargs):
        reponse = HttpResponse(content_type="text/csv")
        ecrivain = csv.writer(reponse)
        ecrivain.writerow(["id", "titre"])
        for article in Article.objects.publies():
            ecrivain.writerow([article.pk, article.titre])
        return reponse

    def post(self, request, *args, **kwargs):
        return HttpResponse(status=204)
```

Manœuvre interne : `as_view()` crée une fonction qui **instancie la classe à chaque requête**, appelle `setup()` puis `dispatch()`, qui route vers la méthode correspondant au verbe HTTP (ou renvoie 405). **N'enregistrez donc pas d'état par requête dans des attributs de classe** : ils seraient partagés.

## Vues génériques

| Vue | Usage |
| --- | --- |
| `TemplateView` | Page statique avec contexte |
| `ListView` | Liste d'objets (pagination incluse) |
| `DetailView` | Un objet |
| `CreateView` / `UpdateView` / `DeleteView` | Formulaires CRUD |
| `FormView` | Formulaire sans modèle |
| `RedirectView` | Redirection |
| `ArchiveIndexView`, `YearArchiveView`, `MonthArchiveView`… | Archives par date |

```python
# apps/blog/views.py
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from .forms import ArticleForm
from .models import Article

class ListeArticles(ListView):
    model = Article
    template_name = "blog/liste.html"
    context_object_name = "articles"
    paginate_by = 10
    ordering = ["-publie_le"]

    def get_queryset(self):
        qs = super().get_queryset().publies().select_related("auteur")
        if q := self.request.GET.get("q"):
            qs = qs.filter(titre__icontains=q)
        return qs

class DetailArticle(DetailView):
    model = Article                                  # template par défaut : blog/article_detail.html

    def get_queryset(self):
        return Article.objects.publies()             # évalué à chaque requête (et non à l'import)

class CreerArticle(LoginRequiredMixin, CreateView):
    model = Article
    form_class = ArticleForm
    success_url = reverse_lazy("blog:liste")

    def form_valid(self, form):
        form.instance.auteur = self.request.user
        return super().form_valid(form)

class ModifierArticle(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Article
    fields = ["titre", "contenu"]

    def test_func(self) -> bool:
        return self.get_object().auteur == self.request.user   # seul l'auteur peut modifier
```

**Points clés des vues génériques :**

- Les noms de templates par défaut suivent une convention : `<app>/<modèle>_list.html`, `_detail.html`, `_form.html`, `_confirm_delete.html`.
- **Points d'extension** : `get_queryset()` (quelles données), `get_context_data()` (quel contexte), `form_valid()` / `form_invalid()` (traitement du formulaire), `get_success_url()`.
- Dans l'objet, le contexte contient `object` / `object_list` et le nom explicite si `context_object_name` est défini ; avec `paginate_by`, les variables `page_obj`, `paginator`, `is_paginated`.
- **Mixins d'accès** (`LoginRequiredMixin`, `PermissionRequiredMixin`, `UserPassesTestMixin`) : **placez-les avant la vue générique** dans la liste d'héritage, car l'ordre de résolution des méthodes (MRO) fait que le mixin doit intercepter `dispatch()` en premier.
- Référence indispensable : *Classy Class-Based Views* (ccbv.co.uk) montre toutes les méthodes et attributs de chaque vue générique.

## Anatomie d'une vue basée sur une classe *(ajout)*

### Le cycle de vie : `as_view()` → `setup()` → `dispatch()` → méthode HTTP

```text
URLconf : path("x/", MaVue.as_view(**initkwargs))
        │  (une seule fois, au chargement) as_view() crée et renvoie une FONCTION « view »
        v
Requête → view(request, *args, **kwargs)
        │  1. self = MaVue(**initkwargs)          ← nouvelle INSTANCE à chaque requête
        │  2. self.setup(request, *args, **kwargs) ← pose self.request, self.args, self.kwargs
        │  3. self.dispatch(request, *args, **kwargs)
        │         └─ choisit get / post / put / … selon request.method.lower()
        │            (absent ou non listé dans http_method_names → http_method_not_allowed → 405)
        v
     réponse
```

| Élément de `django.views.View` | Rôle |
| --- | --- |
| `http_method_names` | Liste des méthodes acceptées (par défaut : `get`, `post`, `put`, `patch`, `delete`, `head`, `options`, `trace`). Restreindre : `http_method_names = ["get", "post"]` |
| `as_view(**initkwargs)` | Fabrique la fonction de vue. Les `initkwargs` **doivent correspondre à des attributs existants** de la classe (sinon `TypeError`) ; ils servent à configurer une instance sans sous-classer (`TemplateView.as_view(template_name="a-propos.html")`). La fonction obtenue expose `view_class` et `view_initkwargs` |
| `setup(request, *args, **kwargs)` | Initialise `self.request`, `self.args`, `self.kwargs` (et fait de `head()` un alias de `get()` si `head` n'est pas défini). **Si vous la surchargez, appelez `super().setup(...)`** |
| `dispatch(request, ...)` | Aiguille vers le gestionnaire ; **point d'accroche idéal** pour des contrôles communs à toutes les méthodes (authentification, propriété) |
| `http_method_not_allowed()` | Renvoie un `HttpResponseNotAllowed` (405) avec la liste des méthodes permises |
| `options()` | Répond à `OPTIONS` avec l'en-tête `Allow` |
| `view_is_async` | `True` si tous les gestionnaires sont des coroutines (voir plus bas) |

> **Attention à l'état.** L'instance est recréée à chaque requête, donc `self.article = ...` dans `dispatch()` est sûr (propre à la requête). En revanche, un **attribut de classe mutable** (liste, dictionnaire) est **partagé** entre toutes les requêtes et tous les threads : ne l'utilisez jamais pour stocker de l'état de requête.

```python
# apps/blog/views.py : une CBV « à la main » sur View
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.views import View

from .models import Article

class ArticleApi(View):
    http_method_names = ["get", "delete", "options"]          # le reste donne 405 automatiquement

    def setup(self, request, *args, **kwargs):
        super().setup(request, *args, **kwargs)
        self.article = None                                    # état propre à CETTE requête

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({"erreur": "Authentification requise"}, status=401)
        self.article = get_object_or_404(Article, pk=kwargs["pk"])
        return super().dispatch(request, *args, **kwargs)     # n'oubliez pas de poursuivre

    def get(self, request, pk):
        return JsonResponse({"id": self.article.pk, "titre": self.article.titre})

    def delete(self, request, pk):
        if self.article.auteur_id != request.user.pk:
            return JsonResponse({"erreur": "Interdit"}, status=403)
        self.article.delete()
        return HttpResponse(status=204)
```

### Les briques de `django.views.generic` : attributs et méthodes

Les vues génériques sont des **assemblages de mixins**. Connaître chaque brique permet de savoir *quelle méthode surcharger*.

| Brique | Attributs principaux | Méthodes principales |
| --- | --- | --- |
| `ContextMixin` | `extra_context` (dictionnaire ajouté au contexte) | `get_context_data(**kwargs)` : ajoute `view` (l'instance de la vue) et `extra_context` |
| `TemplateResponseMixin` | `template_name`, `template_engine`, `response_class` (défaut `TemplateResponse`), `content_type` | `get_template_names()`, `render_to_response(context, **response_kwargs)` |
| `SingleObjectMixin` | `model`, `queryset`, `slug_field` (`"slug"`), `slug_url_kwarg` (`"slug"`), `pk_url_kwarg` (`"pk"`), `query_pk_and_slug`, `context_object_name` | `get_queryset()`, `get_object(queryset=None)` (**404** si absent), `get_context_object_name(obj)`, `get_context_data()` : ajoute `object` et le nom explicite |
| `MultipleObjectMixin` | `model`, `queryset`, `ordering`, `paginate_by`, `paginate_orphans`, `page_kwarg` (`"page"`), `paginator_class`, `allow_empty` (`True`), `context_object_name` | `get_queryset()`, `get_ordering()`, `paginate_queryset(qs, taille)`, `get_paginate_by(qs)`, `get_context_data()` : ajoute `object_list`, `paginator`, `page_obj`, `is_paginated` |
| `FormMixin` | `form_class`, `initial`, `prefix`, `success_url` | `get_form_class()`, `get_form()`, `get_form_kwargs()` (ajoute `initial`, `prefix`, et `data`/`files` pour `POST`/`PUT`), `get_initial()`, `get_success_url()`, `form_valid(form)` (redirige vers `success_url`), `form_invalid(form)` (réaffiche) |
| `ModelFormMixin` | + `model`, `fields`, `form_class` | `get_form_kwargs()` ajoute `instance`, `form_valid()` **enregistre** (`self.object = form.save()`), `get_success_url()` retombe sur `self.object.get_absolute_url()` |
| `DeletionMixin` / `DeleteView` | `success_url` (**obligatoire** : l'objet n'existe plus) | `form_valid()` supprime l'objet (depuis Django 4.0, `DeleteView` repose sur un formulaire vide) |
| `RedirectView` | `url`, `pattern_name`, `permanent` (`False`), `query_string` (`False`), `preserve_request` *(6.1 : redirection 307/308 qui conserve méthode et corps)* | `get_redirect_url(*args, **kwargs)` ; répond à tous les verbes ; sans URL, renvoie **410 Gone** |

**Qui assemble quoi ?**

| Vue | Composée de |
| --- | --- |
| `TemplateView` | `TemplateResponseMixin` + `ContextMixin` + `View` |
| `ListView` | `MultipleObjectTemplateResponseMixin` + `BaseListView` (suffixe de template `_list`) |
| `DetailView` | `SingleObjectTemplateResponseMixin` + `BaseDetailView` (suffixe `_detail`) |
| `FormView` | `TemplateResponseMixin` + `BaseFormView` (`FormMixin` + `ProcessFormView`) |
| `CreateView` / `UpdateView` | `SingleObjectTemplateResponseMixin` + `BaseCreateView` / `BaseUpdateView` (`ModelFormMixin` + `ProcessFormView`) ; suffixe `_form` |
| `DeleteView` | `SingleObjectTemplateResponseMixin` + `BaseDeleteView` ; suffixe `_confirm_delete` |
| Vues d'archives (`ArchiveIndexView`, `YearArchiveView`, `MonthArchiveView`, `WeekArchiveView`, `DayArchiveView`, `TodayArchiveView`, `DateDetailView`) | `date_field`, `allow_future`, `year_format`, `month_format`, `day_format`, `week_format`… |

**Chaîne d'appels d'une `ListView` (requête `GET /blog/?page=2`) :**

```text
dispatch → get
   → self.object_list = self.get_queryset()           (filtrage, tri via get_ordering())
   → (allow_empty False et liste vide → 404)
   → context = self.get_context_data()
         → paginate_queryset(object_list, get_paginate_by(...))     (page invalide → 404)
         → ajoute page_obj, paginator, is_paginated, object_list, <context_object_name>
   → self.render_to_response(context)
         → get_template_names() → TemplateResponse(...)             (rendu différé)
```

**Chaîne d'un `CreateView` (`POST` valide) :** `post` → `self.object = None` → `form = self.get_form()` (via `get_form_class()` et `get_form_kwargs()`) → `form.is_valid()` → `form_valid(form)` → `self.object = form.save()` → redirection vers `get_success_url()`. `POST` invalide → `form_invalid(form)` → réaffichage avec erreurs (code 200).

```python
# apps/blog/views.py : exploiter les points d'extension à bon escient
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView

from .forms import CommentaireForm
from .models import Article

class CommenterArticle(LoginRequiredMixin, CreateView):
    form_class = CommentaireForm
    template_name = "blog/commentaire_form.html"
    extra_context = {"titre_page": "Nouveau commentaire"}              # ContextMixin

    def dispatch(self, request, *args, **kwargs):
        self.article = get_object_or_404(Article.objects.publies(), pk=kwargs["pk"])   # propre à la requête
        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["auteur"] = self.request.user                           # transmis au __init__ du formulaire
        return kwargs

    def form_valid(self, form):
        form.instance.article = self.article
        form.instance.auteur = self.request.user
        reponse = super().form_valid(form)                             # enregistre puis prépare la redirection
        messages.success(self.request, "Commentaire publié.")
        return reponse

    def get_success_url(self):
        return reverse("blog:detail", kwargs={"pk": self.article.pk})

    def get_context_data(self, **kwargs):
        contexte = super().get_context_data(**kwargs)
        contexte["article"] = self.article
        return contexte
```

### Décorer une CBV

On décore la **fonction** renvoyée par `as_view()` (dans l'URLconf), ou on adapte un décorateur de fonction à une méthode avec `method_decorator` :

```python
# apps/blog/views.py
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.generic import TemplateView

@method_decorator(login_required, name="dispatch")                    # appliqué à TOUTES les méthodes HTTP
@method_decorator(never_cache, name="dispatch")
class TableauDeBord(TemplateView):
    template_name = "blog/tableau_de_bord.html"

# Ou dans l'URLconf (décore l'instance de vue entière) :
# path("tableau-de-bord/", login_required(TableauDeBord.as_view()))
```

Préférez les **mixins d'accès** (`LoginRequiredMixin`…) pour l'authentification ; `method_decorator` sert surtout aux décorateurs de **cache**, de **CSRF** ou de **débogage**.

### CBV asynchrones

```python
class StatutApi(View):
    async def get(self, request):                                    # toutes les méthodes déclarées doivent être async
        total = await Article.objects.acount()
        return JsonResponse({"total": total})
```

Mélanger gestionnaires synchrones et asynchrones dans la **même** classe est interdit (`ImproperlyConfigured`) : tous les gestionnaires doivent être des coroutines **ou** aucun.

## Le module `django.shortcuts` *(ajout)*

| Fonction | Signature | Rôle et remarques |
| --- | --- | --- |
| `render` | `render(request, template_name, context=None, content_type=None, status=None, using=None)` | Rend un template (nom ou liste de noms : le premier trouvé) avec `RequestContext` (les **processeurs de contexte** s'appliquent) et renvoie une `HttpResponse`. `using` choisit le moteur de template |
| `redirect` | `redirect(to, *args, permanent=False, **kwargs)` | `to` peut être : un **modèle** (utilise `get_absolute_url()`), un **nom de route** (arguments via `*args` / `**kwargs`), une **URL** ou un chemin (s'il contient `/` ou `.`). `permanent=True` → 301, sinon 302 |
| `get_object_or_404` | `get_object_or_404(klass, *args, **kwargs)` | `klass` : modèle, gestionnaire ou **QuerySet** ; lève `Http404` si l'objet n'existe pas. Lève toujours `MultipleObjectsReturned` si plusieurs correspondances |
| `get_list_or_404` | `get_list_or_404(klass, *args, **kwargs)` | Renvoie une **liste** ; `Http404` si elle est **vide** |
| `aget_object_or_404`, `aget_list_or_404` | idem | Versions **asynchrones** (`await`) |
| `resolve_url` | `resolve_url(to, *args, **kwargs)` | Même logique que `redirect()` mais renvoie la **chaîne** d'URL |

```python
# apps/blog/views.py
from django.shortcuts import aget_object_or_404, get_list_or_404, get_object_or_404, redirect, render

def par_categorie(request, slug):
    articles = get_list_or_404(Article.objects.publies().filter(categories__slug=slug))   # 404 si aucune
    return render(request, "blog/liste.html", {"articles": articles}, status=200)

def nouvel_onglet(request, pk):
    article = get_object_or_404(Article.objects.publies(), pk=pk)
    return redirect("blog:detail", pk=article.pk, permanent=False)

async def detail_async(request, pk):
    article = await aget_object_or_404(Article.objects.publies(), pk=pk)
    ...
```

## Décorateurs de vue en détail *(ajout)*

| Module | Décorateurs | Rôle |
| --- | --- | --- |
| `django.views.decorators.http` | `require_http_methods([...])`, `require_GET`, `require_POST`, `require_safe` (GET et HEAD) | Renvoient **405** sinon |
| | `condition(etag_func, last_modified_func)`, `etag(func)`, `last_modified(func)` | Requêtes **conditionnelles** (réponse 304 sans régénérer la page) |
| `django.views.decorators.cache` | `cache_page(timeout, *, cache=None, key_prefix=None)`, `cache_control(**directives)`, `never_cache` | Cache côté serveur / en-têtes `Cache-Control` |
| `django.views.decorators.vary` | `vary_on_headers(*en_têtes)`, `vary_on_cookie` | En-tête `Vary` (le cache distingue les variantes) |
| `django.views.decorators.csrf` | `csrf_protect`, `csrf_exempt`, `requires_csrf_token`, `ensure_csrf_cookie` | Contrôle CSRF par vue (voir « Sécurité ») |
| `django.views.decorators.clickjacking` | `xframe_options_deny`, `xframe_options_sameorigin`, `xframe_options_exempt` | En-tête `X-Frame-Options` par vue |
| `django.views.decorators.debug` | `sensitive_variables(*noms)`, `sensitive_post_parameters(*noms)` | Masquent des valeurs dans les rapports d'erreur |
| `django.views.decorators.gzip` | `gzip_page` | Compresse la réponse |
| `django.views.decorators.common` | `no_append_slash` | Désactive `APPEND_SLASH` pour cette vue |
| `django.contrib.auth.decorators` | `login_required(redirect_field_name="next", login_url=None)`, `login_not_required`, `permission_required(perm, login_url=None, raise_exception=False)`, `user_passes_test(test_func, login_url=None, redirect_field_name="next")` | Contrôle d'accès |
| `django.contrib.admin.views.decorators` | `staff_member_required` | Réservé au personnel (`is_staff`) |

**Ordre des décorateurs.** Ils s'appliquent **de bas en haut** : le plus proche de la fonction s'exécute en dernier. Placez les contrôles d'accès (`login_required`) **au-dessus** du cache (`cache_page`) pour ne jamais servir une page protégée depuis le cache à un visiteur non connecté.

```python
# apps/accueil/decorateurs.py : écrire son propre décorateur de vue
from functools import wraps

from django.http import HttpResponseBadRequest

def parametre_get_requis(nom: str):
    """Renvoie 400 si le paramètre GET `nom` est absent ou vide."""
    def decorateur(vue):
        @wraps(vue)                                           # conserve __name__, __doc__… (important pour le débogage)
        def enveloppe(request, *args, **kwargs):
            if not request.GET.get(nom):
                return HttpResponseBadRequest(f"Paramètre « {nom} » requis")
            return vue(request, *args, **kwargs)
        return enveloppe
    return decorateur

# Usage :
# @parametre_get_requis("q")
# def recherche(request): ...
```

*(Pour une vue `async def`, le décorateur doit lui-même être une coroutine ; `asgiref.sync.iscoroutinefunction` permet de gérer les deux cas.)*

## Vues intégrées de Django *(ajout)*

| Vue | Module | Usage |
| --- | --- | --- |
| `page_not_found`, `server_error`, `permission_denied`, `bad_request` | `django.views.defaults` | Vues d'erreur par défaut (templates `404.html`, `500.html`, `403.html`, `400.html`) |
| `csrf_failure` | `django.views.csrf` | Page affichée sur échec CSRF (remplaçable par `CSRF_FAILURE_VIEW`) |
| `serve` | `django.views.static` | Sert des fichiers **en développement uniquement** |
| `JavaScriptCatalog`, `set_language` | `django.views.i18n` | Catalogue de traductions JS ; changement de langue |
| `LoginView`, `LogoutView`, `PasswordChangeView`, `PasswordResetView`… | `django.contrib.auth.views` | Voir « Authentification et autorisation » |

## FBV ou CBV ?

|  | **FBV** | **CBV** |
| --- | --- | --- |
| Lisibilité | **Explicite, simple** | Plus abstraite (héritage) |
| Réutilisation | Décorateurs, fonctions | **Mixins, héritage** |
| CRUD standard | Plus de code | **Très concis** |
| Cas particuliers | **Plus souple** | Peut devenir complexe |

> **Règle pratique** : **CBV génériques** pour le CRUD standard, **FBV** pour la logique atypique. Les deux se mélangent librement dans un même projet.

## Vues asynchrones *(ajout)*

```python
# apps/blog/views.py
from django.http import JsonResponse
from .models import Article

async def statut(request):
    articles = [a async for a in Article.objects.publies()[:5]]   # ORM asynchrone
    total = await Article.objects.acount()
    return JsonResponse({"total": total, "titres": [a.titre for a in articles]})
```

Une vue déclarée `async def` s'exécute dans la boucle d'événements (sous ASGI) et peut `await` des opérations d'E/S. Voir la section « Programmation asynchrone, ASGI et WebSockets » pour les règles (ne jamais bloquer la boucle).

## Gestion des erreurs dans les vues

```python
from django.core.exceptions import PermissionDenied
from django.http import Http404, HttpResponse
from .models import Article

def vue(request, pk):
    try:
        article = Article.objects.get(pk=pk)
    except Article.DoesNotExist:
        raise Http404("Article introuvable")
    if not request.user.has_perm("blog.view_article"):
        raise PermissionDenied                       # → 403
    return HttpResponse(article.titre)
```

Codes de réponse à connaître : **400** requête invalide, **401** non authentifié, **403** interdit, **404** introuvable, **405** méthode non autorisée, **409** conflit, **422** données non traitables, **429** trop de requêtes, **500** erreur serveur.

## Organiser les vues

- Une app avec beaucoup de vues : **un paquet** `views/` (`views/articles.py`, `views/commentaires.py`) dont `__init__.py` réexporte les noms utiles.
- **Vues minces** : la **validation** va dans les **formulaires**, les **requêtes** dans les **gestionnaires / QuerySets**, la **logique métier** dans des **services**. Une vue ne devrait pas dépasser quelques dizaines de lignes.
- Testez la logique métier comme de simples fonctions, et les vues via le client de test (section « Tests »).

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| Requête non paginée renvoyant des milliers de lignes | `paginate_by`, pagination par curseur |
| `get_queryset` évalué à l'import (`queryset = Article.objects.all()` pour des données temporelles) | Surcharger `get_queryset()` |
| Oublier `form.save_m2m()` après `commit=False` | Toujours l'appeler |
| Mixin placé après la vue générique | Mixins d'abord |
| Logique métier dans la vue | La déplacer dans un service ou le modèle |

## À retenir

- Une vue transforme une `HttpRequest` en `HttpResponse` ; gardez-la **mince**.
- **PRG** après chaque `POST` réussi ; `get_object_or_404` avec un QuerySet filtré.
- CBV génériques pour le CRUD, FBV pour le spécifique ; mixins d'accès **avant** la vue générique.

- Une CBV est instanciée **à chaque requête** : `as_view()` → `setup()` → `dispatch()` → `get()`/`post()`. Ne stockez jamais d'état de requête dans un attribut de **classe**.
- Les vues génériques sont des assemblages de mixins (`ContextMixin`, `SingleObjectMixin`, `MultipleObjectMixin`, `FormMixin`…) : sachez quelle méthode surcharger (`get_queryset`, `get_context_data`, `get_form_kwargs`, `form_valid`, `get_success_url`).

---

# Templates

## Objectifs d'apprentissage

Lire et écrire le langage de templates Django (variables, balises, filtres) ; structurer les pages par **héritage** et **inclusion** ; employer les balises et filtres intégrés, y compris `querystring` (5.1) et les **fragments** `partialdef` (6.0) ; créer ses propres balises, filtres et processeurs de contexte ; comprendre l'échappement automatique ; savoir quand envisager Jinja2 ; déboguer un template.

## Le langage de templates Django (DTL)

Un **template** est un fichier texte (le plus souvent HTML) contenant des **variables** `{{ }}`, des **balises** `{% %}` et des **filtres** `|`. Le moteur le **rend** en combinant le template et un **contexte** (dictionnaire de variables fourni par la vue).

| Syntaxe | Rôle |
| --- | --- |
| `{{ variable }}` | Affiche une valeur (échappée) |
| `{{ valeur\|filtre:arg }}` | Transforme une valeur avant affichage |
| `{% balise %}` | Logique (condition, boucle, héritage…) |
| `{# commentaire #}` | Commentaire non rendu |

```django
{# Commentaire #}
<h1>{{ article.titre|title }}</h1>
<p>Publié le {{ article.publie_le|date:"d/m/Y" }} par {{ article.auteur.get_full_name|default:"anonyme" }}</p>

{% if articles %}
    <ul>
    {% for a in articles %}
        <li class="{% cycle 'pair' 'impair' %}">{{ forloop.counter }}. <a href="{% url 'blog:detail' pk=a.pk %}">{{ a.titre }}</a></li>
    {% empty %}
        <li>Aucun article.</li>
    {% endfor %}
    </ul>
{% else %}
    <p>Rien à afficher.</p>
{% endif %}
```

**Résolution d'une variable** : pour `article.titre`, Django essaie dans l'ordre : recherche par clé de dictionnaire, par attribut, par appel de méthode sans argument, puis par indice de liste. Cette « notation pointée » unifie dictionnaires, objets et listes. **Un template ne peut pas appeler une méthode avec arguments** : c'est voulu, la logique reste dans le code Python. La variable spéciale `forloop` fournit `counter`, `counter0`, `first`, `last`, `revcounter`, `parentloop`.

> **Échappement automatique.** `{{ variable }}` convertit `<`, `>`, `&`, `'`, `"` en entités HTML : c'est la protection contre le **XSS** (*Cross-Site Scripting*, injection de script). N'utilisez `|safe`, `mark_safe` ou `{% autoescape off %}` que pour du contenu **de confiance** que *vous* avez produit ou assaini.

## Héritage de templates

L'héritage applique le principe **DRY** à la présentation : un template **parent** définit le squelette et des **blocs** surchargeables ; les **enfants** ne remplissent que les blocs.

```django
{# templates/base.html #}
{% load static %}
<!DOCTYPE html>
<html lang="{{ LANGUAGE_CODE }}">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{% block titre %}Mon site{% endblock %}</title>
    <link rel="stylesheet" href="{% static 'css/site.css' %}">
    {% block extra_head %}{% endblock %}
</head>
<body>
    {% include "partials/navigation.html" %}
    {% if messages %}{% for m in messages %}<div class="alerte {{ m.tags }}">{{ m }}</div>{% endfor %}{% endif %}
    <main>{% block contenu %}{% endblock %}</main>
    {% block scripts %}{% endblock %}
</body>
</html>
```

```django
{# apps/blog/templates/blog/liste.html #}
{% extends "base.html" %}
{% block titre %}Articles — {{ block.super }}{% endblock %}
{% block contenu %}
    {% for article in articles %}{% include "blog/_carte.html" with article=article only %}{% endfor %}
{% endblock %}
```

- `{% extends %}` doit être la **première** balise du fichier.
- `{{ block.super }}` inclut le contenu du bloc parent au lieu de le remplacer.
- `{% include "x.html" with a=1 only %}` : `with` passe des variables ; `only` **limite** le contexte à celles-ci (plus prévisible et plus rapide).
- **Organisation** : `templates/` (global) et `app/templates/app/` (**espace de noms** : évite que `blog/liste.html` n'entre en collision avec `boutique/liste.html`).
- Convention : préfixez par `_` les fragments destinés à `include` (`_carte.html`).

## Balises et filtres intégrés

| Balises | Rôle |
| --- | --- |
| `if / elif / else`, `for / empty`, `with`, `block`, `extends`, `include` | Contrôle et structure |
| `url`, `static`, `csrf_token`, `load`, `now`, `cycle`, `firstof`, `ifchanged`, `regroup`, `spaceless`, `verbatim`, `widthratio`, `comment`, `autoescape` | Utilitaires |
| **`querystring`** *(5.1)* | Construire / modifier la chaîne de requête (pagination, filtres) |
| **`partialdef` / `partial`** *(6.0)* | **Fragments** nommés de template réutilisables |

| Filtres courants | Catégorie |
| --- | --- |
| `default`, `default_if_none`, `length`, `first`, `last`, `join`, `slice`, `dictsort` | Valeurs et listes |
| `lower`, `upper`, `title`, `capfirst`, `truncatechars`, `truncatewords`, `slugify`, `linebreaks`, `urlize`, `wordcount` | Texte |
| `date`, `time`, `timesince`, `timeuntil` | Dates |
| `floatformat`, `intcomma`, `filesizeformat`, `pluralize` | Nombres |
| `safe`, `escape`, `escapejs`, `json_script` | Sécurité / JavaScript |

```django
{# Pagination qui conserve les autres paramètres : balise querystring (5.1) #}
<a href="{% querystring page=page_obj.next_page_number %}">Suivant</a>

{# Passer des données à JavaScript en toute sécurité #}
{{ donnees|json_script:"donnees-page" }}
<script>const donnees = JSON.parse(document.getElementById("donnees-page").textContent);</script>
```

- `{% querystring page=3 %}` reprend les paramètres actuels (`?q=django&statut=publie`) et ne remplace que `page` : fini les liens de pagination qui perdent les filtres.
- `json_script` est la méthode **sûre** pour transmettre du JSON à JavaScript sans XSS, et elle est compatible avec une CSP stricte.

## Fragments de template : `partialdef` *(6.0, à jour)*

Définissez un **fragment nommé** dans un template et **rendez-le seul** : idéal avec **HTMX**, qui attend des réponses HTML partielles.

```django
{# apps/blog/templates/blog/liste.html #}
{% extends "base.html" %}
{% block contenu %}
    {% partialdef liste-articles inline %}
        <ul id="articles">{% for a in articles %}<li>{{ a.titre }}</li>{% endfor %}</ul>
    {% endpartialdef %}
{% endblock %}
```

```python
# apps/blog/views.py
from django.shortcuts import render
from .models import Article

def liste(request):
    articles = Article.objects.publies()
    return render(request, "blog/liste.html#liste-articles", {"articles": articles})   # ne rend QUE le fragment
```

```django
{% partial liste-articles %}        {# réutiliser le fragment ailleurs #}
```

L'option `inline` fait que le fragment est rendu à sa place **et** reste appelable seul via la syntaxe `nom_du_template#nom_du_fragment`. Avant Django 6.0, le paquet `django-template-partials` offrait cette fonction.

## Balises et filtres personnalisés

```python
# apps/blog/templatetags/blog_extras.py
from django import template
from apps.blog.models import Article

register = template.Library()

@register.filter
def temps_de_lecture(texte: str) -> int:
    return max(1, len(texte.split()) // 200)

@register.simple_tag(takes_context=True)
def url_page(context, page: int) -> str:
    requete = context["request"].GET.copy()
    requete["page"] = page
    return f"?{requete.urlencode()}"

@register.inclusion_tag("blog/_derniers.html")
def derniers_articles(n: int = 5):
    return {"articles": Article.objects.publies()[:n]}
```

```django
{% load blog_extras %}
{{ article.contenu|temps_de_lecture }} min · {% derniers_articles 3 %}
```

| Type | Décorateur | Usage |
| --- | --- | --- |
| **Filtre** | `@register.filter` | Transformer une valeur (`valeur\|filtre`) |
| **Balise simple** | `@register.simple_tag` | Calculer et afficher une valeur |
| **Balise d'inclusion** | `@register.inclusion_tag(gabarit)` | Rendre un sous-template avec son propre contexte |
| **Balise de bloc** | `Node` / `parser` | Structures avec corps (avancé) |

> Ajoutez un fichier `__init__.py` dans `templatetags/` et **redémarrez** le serveur après la création du module (il n'est chargé qu'au démarrage).

## Processeurs de contexte

Un **processeur de contexte** est une fonction qui reçoit la requête et renvoie un dictionnaire injecté dans **tous** les templates rendus avec `RequestContext`.

```python
# apps/accueil/context_processors.py
from django.utils import timezone

def site(request):
    return {"NOM_SITE": "Mon site", "ANNEE": timezone.now().year}

# settings.py → TEMPLATES[0]["OPTIONS"]["context_processors"] += ["apps.accueil.context_processors.site"]
```

Utilisez-les **avec parcimonie** : ils s'exécutent à **chaque** rendu. Pas de requête coûteuse ici sans cache. Exemples intégrés : `request`, `auth` (donne `user` et `perms`), `messages`, `csp` (6.0, donne `csp_nonce`).

## Fichiers statiques, formulaires, internationalisation

```django
{% load static i18n %}
<img src="{% static 'img/logo.png' %}" alt="">
<form method="post">{% csrf_token %}{{ form }}<button>Envoyer</button></form>
{% translate "Bienvenue" %} · {% blocktranslate with nom=user.first_name %}Bonjour {{ nom }}{% endblocktranslate %}
```

`{% load %}` doit être répété dans **chaque** template qui utilise une bibliothèque de balises (il n'est pas hérité du parent).

## Résolution des variables et rendu depuis Python *(ajout)*

### Comment `{{ a.b }}` est résolu

Pour `{{ article.titre }}`, Django essaie **dans cet ordre** : (1) recherche par **clé de dictionnaire** (`article["titre"]`), (2) recherche par **attribut** (`article.titre`), (3) recherche par **index** de liste (`article[0]`). Si le résultat est **appelable**, il est **appelé sans argument**. Si rien ne convient : chaîne vide (ou `string_if_invalid`).

| Particularité | Effet |
| --- | --- |
| Méthode avec paramètres | **Inappelable** depuis un template : écrivez une propriété, un filtre ou une balise |
| `fonction.alters_data = True` | Django **refuse** de l'appeler depuis un template (déjà vrai pour `delete()` et `save()` des modèles) |
| `fonction.do_not_call_in_templates = True` | Le template **n'appelle pas** l'objet (utile pour une classe ou un objet appelable à passer tel quel) |
| `TemplateSyntaxError` | Erreur de syntaxe de balise (balise non fermée, filtre inconnu) |
| Variable inexistante | Silencieux par défaut ; **filtres** sur une valeur manquante : voir `default` |

### Rendre un template depuis du code Python

```python
# python manage.py shell
from django.template import Context, Template, engines
from django.template.loader import get_template, render_to_string, select_template

# 1) Template défini dans une chaîne (jamais construit à partir de saisies utilisateur)
t = Template("Bonjour {{ nom|upper }} !")
print(t.render(Context({"nom": "alice"})))                       # 'Bonjour ALICE !'

# 2) Template chargé depuis les dossiers configurés (le moteur Django par défaut)
html = render_to_string("blog/_carte.html", {"article": article}, request=request)   # `request` active les processeurs de contexte
modele = get_template("blog/liste.html")                          # TemplateDoesNotExist si absent
modele2 = select_template(["blog/liste_{}.html".format("fr"), "blog/liste.html"])   # le premier qui existe
print(modele.render({"articles": []}, request))                   # backend DjangoTemplates : render(context=dict, request=None)

# 3) Le moteur lui-même
moteur = engines["django"]
```

| Fonction | Rôle |
| --- | --- |
| `render_to_string(template_name, context=None, request=None, using=None)` | Rend et renvoie une **chaîne** (e-mails HTML, fragments AJAX, tests) |
| `get_template(name, using=None)` | Charge un template ; `TemplateDoesNotExist` sinon |
| `select_template(liste)` | Premier template existant de la liste |
| `Context(dict)` | Contexte **nu** (aucun processeur de contexte) |
| `RequestContext(request, dict)` | Contexte **avec** les processeurs de contexte (c'est ce que `render()` utilise) |

> **Injection de template.** Ne construisez **jamais** un `Template(...)` à partir d'une chaîne fournie par un utilisateur : le langage de templates donne accès à des attributs de vos objets. Les templates modifiables par les utilisateurs doivent passer par un moteur sandboxé (Jinja2 `SandboxedEnvironment`).

## Configuration du moteur : `TEMPLATES` et ses options *(ajout)*

```python
# settings.py
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],                      # dossiers cherchés en premier
    "APP_DIRS": True,                                     # puis <app>/templates/ (ordre d'INSTALLED_APPS)
    "NAME": "django",                                     # nom du moteur (pour engines[...] et `using=`)
    "OPTIONS": {
        "context_processors": [                           # fonctions qui enrichissent TOUS les contextes
            "django.template.context_processors.request",
            "django.contrib.auth.context_processors.auth",
            "django.contrib.messages.context_processors.messages",
        ],
        "debug": False,                                   # défaut : valeur de DEBUG
        "string_if_invalid": "",                          # texte affiché pour une variable inexistante
        "autoescape": True,                               # NE PAS désactiver globalement
        "builtins": ["apps.blog.templatetags.blog_extras"],   # bibliothèques chargées sans {% load %}
        "libraries": {"extras": "apps.blog.templatetags.blog_extras"},   # alias pour {% load extras %}
        # "loaders": [...],                               # incompatible avec APP_DIRS=True
    },
}]
```

| Option | Défaut | Rôle |
| --- | --- | --- |
| `context_processors` | `[]` | Processeurs appliqués par `RequestContext` |
| `debug` | `DEBUG` | Pages d'erreur de template détaillées |
| `loaders` | cache + système de fichiers + applications | Chargeurs de templates |
| `string_if_invalid` | `""` | Valeur pour les variables inexistantes |
| `autoescape` | `True` | Échappement HTML automatique |
| `file_charset` | `"utf-8"` | Encodage des fichiers de templates |
| `libraries`, `builtins` | `{}`, `[]` | Bibliothèques de balises personnalisées |

**Processeurs de contexte fournis :** `django.template.context_processors.` + `debug` (variables SQL en mode debug si `INTERNAL_IPS`), `request` (la variable `request`), `i18n` (`LANGUAGES`, `LANGUAGE_CODE`…), `media` (`MEDIA_URL`), `static` (`STATIC_URL`), `tz` (`TIME_ZONE`), `csrf` (toujours actif, intégré) et `csp` *(6.0, `csp_nonce`)* ; `django.contrib.auth.context_processors.auth` (`user`, `perms`) ; `django.contrib.messages.context_processors.messages` (`messages`, `DEFAULT_MESSAGE_LEVELS`).

**Chargeur à cache.** Les templates sont **compilés une fois** puis mis en cache par le chargeur `django.template.loaders.cached.Loader`, **activé par défaut** (même en développement depuis Django 4.1, avec rechargement automatique des fichiers modifiés par le serveur de développement). Si vous définissez `loaders` vous-même, **retirez** `APP_DIRS` et enveloppez vos chargeurs dans `cached.Loader` pour la production.

## Balises et filtres intégrés : compléments *(ajout)*

| Balise | Usage |
| --- | --- |
| `{% with total=panier.total_ttc %}…{% endwith %}` | Variable locale (évite de recalculer une propriété coûteuse) |
| `{% include "x.html" with a=1 only %}` | Inclut un template ; `only` **isole** le contexte (pas de fuite de variables) |
| `{% regroup articles by categorie as groupes %}` | Regroupe une liste **déjà triée** par un attribut |
| `{% firstof a b c "défaut" %}` | Premier argument « vrai » (échappé) |
| `{% cycle "pair" "impair" %}` | Alterne des valeurs (lignes de tableau) ; `{% resetcycle %}` |
| `{% ifchanged %}` | Affiche si la valeur a changé depuis la boucle précédente |
| `{% now "d/m/Y H:i" %}` | Date/heure courante formatée |
| `{% verbatim %}…{% endverbatim %}` | Affiche tel quel (frameworks JS qui utilisent `{{ }}`) |
| `{% comment %}…{% endcomment %}` / `{# … #}` | Commentaires |
| `{% url 'nom' arg %}`, `{% static 'x.css' %}` | URL inversée ; fichier statique (avec `{% load static %}`) |
| `{% querystring page=2 %}` *(5.1)* | Reconstruit la chaîne de requête courante en modifiant des paramètres |
| `{% csrf_token %}` | Jeton CSRF (dans tout `<form method="post">`) |
| `{% lorem %}`, `{% widthratio a b 100 %}`, `{% templatetag openblock %}` | Texte factice, proportions, caractères spéciaux |

| Filtre | Usage |
| --- | --- |
| `default:"-"`, `default_if_none:"-"` | Valeur de remplacement (`default` : valeur « fausse » ; `default_if_none` : `None` seulement) |
| `length` | Taille d'une liste ou d'une chaîne (`{% if liste\|length == 3 %}`) |
| `date:"d/m/Y"`, `time`, `timesince`, `timeuntil`, `naturaltime` (`humanize`) | Dates |
| `floatformat:2`, `intcomma` (`humanize`), `filesizeformat`, `pluralize` | Nombres et pluriels |
| `truncatechars:80`, `truncatewords:20`, `slice:":5"`, `join:", "`, `first`, `last` | Textes et listes |
| `dictsort:"nom"`, `dictsortreversed`, `unordered_list` | Tri et rendu de listes |
| `yesno:"oui,non,peut-être"` | Booléens lisibles |
| `linebreaks`, `linebreaksbr`, `urlize`, `urlencode`, `slugify` | Mises en forme et URL |
| `escape`, `force_escape`, `safe`, `escapejs`, `json_script` | Échappement (voir « Sécurité ») |

*(Le filtre `length_is` a été retiré de Django ; utilisez la comparaison avec `length` dans `{% if %}`.)*

```django
{# Regrouper des articles par catégorie (la liste doit être triée par catégorie) #}
{% regroup articles by categorie as groupes %}
<ul>
{% for groupe in groupes %}
  <li>{{ groupe.grouper }} ({{ groupe.list|length }})
    <ul>{% for a in groupe.list %}<li>{{ a.titre }} — {{ a.publie_le|date:"d/m/Y" }}</li>{% endfor %}</ul>
  </li>
{% endfor %}
</ul>
```

```python
# La liste doit être triée sur la clé de regroupement :
articles = Article.objects.publies().select_related("categorie").order_by("categorie__nom", "-publie_le")
```

## Jinja2 et autres moteurs

Django peut utiliser **Jinja2** (`django.template.backends.jinja2.Jinja2`) : plus rapide et plus expressif (appels de méthodes avec arguments, macros), mais **incompatible** avec les templates de l'admin et de nombreuses bibliothèques tierces, et il faut réécrire les balises. **Gardez le DTL** sauf besoin précis. Alternatives orientées **composants** : `django-cotton`, `django-components`, `django-slippers`.

## Déboguer les templates

- `TEMPLATES[0]["OPTIONS"]["debug"]` (déduit de `DEBUG`) : page d'erreur détaillée indiquant la ligne fautive.
- Une `{{ variable }}` **absente** produit une **chaîne vide silencieuse** : utilisez `string_if_invalid` en développement ou `django-debug-toolbar` (onglets *Templates* et *Context*).
- `{% debug %}` affiche tout le contexte ; le filtre `|pprint` formate un objet.

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| Logique métier ou requêtes dans le template | Préparer les données dans la vue ; `select_related` / `prefetch_related` |
| `\|safe` sur du contenu utilisateur | Laisser l'échappement ; assainir (`nh3`) si HTML riche |
| Oubli de `{% csrf_token %}` | Erreur 403 à l'envoi du formulaire |
| Oubli de `{% load static %}` | `TemplateSyntaxError` sur `{% static %}` |
| Balise personnalisée introuvable | `__init__.py` manquant, serveur non redémarré, `{% load %}` oublié |

## À retenir

- Le DTL **sépare** présentation et logique ; il **échappe** par défaut.
- Héritage (`extends`/`block`) + inclusion (`include`) + fragments (`partialdef`) = pages DRY.
- Balises personnalisées et processeurs de contexte : à utiliser avec mesure.

---

# Modèles

## Objectifs d'apprentissage

Définir des modèles et choisir les bons types de champs et options ; modéliser des relations (`ForeignKey`, `OneToOneField`, `ManyToManyField` avec table intermédiaire) et comprendre `on_delete` ; gérer le schéma par **migrations** (y compris migrations de données) ; valider, ajouter des méthodes et gestionnaires ; maîtriser l'héritage de modèles ; utiliser du SQL brut en sécurité.

## Définir un modèle

> **Définition.** Un **modèle** est une classe Python héritant de `django.db.models.Model` qui décrit une **table** : chaque attribut de type `Field` devient une **colonne**, chaque instance une **ligne**. Le modèle est la **source unique de vérité** (principe DRY) : migrations, formulaires, admin et API en dérivent.

```python
# apps/blog/models.py
from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone

class Categorie(models.Model):
    nom = models.CharField("nom", max_length=100, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name = "catégorie"
        verbose_name_plural = "catégories"
        ordering = ["nom"]

    def __str__(self) -> str:
        return self.nom

class ArticleQuerySet(models.QuerySet):
    def publies(self):
        return self.filter(statut=Article.Statut.PUBLIE, publie_le__lte=timezone.now())

class Article(models.Model):
    class Statut(models.TextChoices):                         # énumération de choix
        BROUILLON = "brouillon", "Brouillon"
        PUBLIE = "publie", "Publié"
        ARCHIVE = "archive", "Archivé"

    titre = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique_for_date="publie_le")
    contenu = models.TextField()
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="articles")
    categories = models.ManyToManyField(Categorie, blank=True, related_name="articles")
    statut = models.CharField(max_length=10, choices=Statut, default=Statut.BROUILLON)
    note = models.PositiveSmallIntegerField(db_default=0)      # valeur par défaut côté BASE (5.0)
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)
    publie_le = models.DateTimeField(default=timezone.now)

    objects = ArticleQuerySet.as_manager()

    class Meta:
        ordering = ["-publie_le"]
        permissions = [("publish_article", "Peut publier un article")]
        indexes = [models.Index(fields=["statut", "-publie_le"])]
        constraints = [
            models.CheckConstraint(condition=models.Q(note__gte=0, note__lte=5), name="article_note_0_5"),
        ]

    def __str__(self) -> str:
        return self.titre

    def get_absolute_url(self) -> str:
        return reverse("blog:detail", kwargs={"pk": self.pk})
```

**Lecture guidée :**

- `class Meta` regroupe les **méta-données** : `ordering` (tri par défaut), `permissions` (permissions personnalisées), `indexes`, `constraints`, `verbose_name`, `db_table`, `unique_together` (préférez `UniqueConstraint`).
- `TextChoices` / `IntegerChoices` : énumérations de choix ; la valeur stockée est le premier élément, le libellé le second.
- `unique_for_date="publie_le"` : le slug doit être unique **pour un jour donné**.
- Depuis Django 5.1, `CheckConstraint` utilise le paramètre **`condition=`** (l'ancien `check=` est déprécié).
- `__str__` définit la représentation textuelle (admin, shell, listes déroulantes) : **toujours le définir**.

## Types de champs

| Catégorie | Champs |
| --- | --- |
| **Texte** | `CharField(max_length)`, `TextField`, `SlugField`, `EmailField`, `URLField`, `UUIDField` |
| **Nombres** | `IntegerField`, `BigIntegerField`, `SmallIntegerField`, `PositiveIntegerField`, `FloatField`, `DecimalField(max_digits, decimal_places)` (recommandé pour l'argent) |
| **Booléen** | `BooleanField` |
| **Dates** | `DateField`, `DateTimeField`, `TimeField`, `DurationField` (`auto_now`, `auto_now_add`) |
| **Fichiers** | `FileField`, `ImageField` (nécessite **Pillow**) |
| **Structurés** | **`JSONField`** (JSON natif, requêtes sur les clés), `GenericIPAddressField`, `BinaryField` |
| **Relations** | `ForeignKey`, `OneToOneField`, `ManyToManyField` |
| **Calculé** | **`GeneratedField`** *(5.0)* : valeur calculée par la **base** |
| **PostgreSQL** | `ArrayField`, `HStoreField`, `DateRangeField`, `SearchVectorField` (`django.contrib.postgres`) |

**Pourquoi `DecimalField` pour l'argent ?** Les `float` sont binaires et inexacts (`0.1 + 0.2 != 0.3`) ; `Decimal` est exact. `auto_now_add` fixe la date à la création ; `auto_now` la met à jour à chaque `save()`.

### Options communes

| Option | Rôle |
| --- | --- |
| `null=True` | Stocke `NULL` en base (évitez pour `CharField`/`TextField` : préférez la chaîne vide `""`, sinon deux « vides » coexistent) |
| `blank=True` | Champ **facultatif dans les formulaires** (c'est de la validation, pas du stockage) |
| `default`, `db_default` | Valeur par défaut côté Python / côté **base** (5.0) |
| `unique`, `db_index` | Unicité, index |
| `choices` | Liste, énumération `TextChoices` / `IntegerChoices`, ou **dictionnaire** (5.0) |
| `validators`, `help_text`, `verbose_name`, `editable`, `db_column` | Validation, aide, libellés, visibilité dans les formulaires, nom de colonne |

> **`null` vs `blank`** : `null` concerne la **base** ; `blank` concerne la **validation**. Un `DateField(null=True, blank=True)` est facultatif partout ; un `CharField(blank=True)` sans `null` stocke `""`.

```python
# apps/boutique/models.py
from decimal import Decimal

from django.db import models

class Produit(models.Model):
    nom = models.CharField(max_length=150)
    prix_ht = models.DecimalField(max_digits=10, decimal_places=2)
    tva = models.DecimalField(max_digits=4, decimal_places=3, default=Decimal("0.200"))
    prix_ttc = models.GeneratedField(                         # colonne calculée par la base (5.0)
        expression=models.F("prix_ht") * (1 + models.F("tva")),
        output_field=models.DecimalField(max_digits=12, decimal_places=2),
        db_persist=True,
    )
    quantite = models.PositiveIntegerField(default=0)         # stock disponible
    metadonnees = models.JSONField(default=dict, blank=True)
```

## Clés primaires

Par défaut, Django ajoute un champ `id` (**`BigAutoField`**). Autres choix :

```python
# apps/boutique/models.py
import uuid

from django.db import models

class Commande(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)    # ou UUID7 côté base (6.1)

class LigneCommande(models.Model):                                                 # clé composite (5.2)
    pk = models.CompositePrimaryKey("commande_id", "produit_id")
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
```

- **UUID** : identifiants non devinables, pratiques pour les API publiques et la génération côté client ; légèrement plus coûteux qu'un entier.
- **Clé composite** (`CompositePrimaryKey`, 5.2) : la clé est formée de plusieurs colonnes, utile pour les tables d'association ; certaines fonctions (admin, `ForeignKey` vers un tel modèle) ont des limites, consultez la documentation.

## Relations

```python
# apps/blog/models.py
from django.conf import settings
from django.db import models

class Commentaire(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="commentaires")  # plusieurs → un
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    texte = models.TextField()
    cree_le = models.DateTimeField(auto_now_add=True)
    valide = models.BooleanField(default=True)

class Etiquette(models.Model):
    nom = models.CharField(max_length=50)
    articles = models.ManyToManyField(Article, through="Classement")                              # plusieurs → plusieurs

class Classement(models.Model):                                                                    # table intermédiaire
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    etiquette = models.ForeignKey(Etiquette, on_delete=models.CASCADE)
    rang = models.PositiveSmallIntegerField(default=0)
```

```python
# apps/comptes/models.py
class Profil(models.Model):
    utilisateur = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)       # un → un
```

| Relation | Champ | Exemple |
| --- | --- | --- |
| **Plusieurs → un** | `ForeignKey` (sur le côté « plusieurs ») | Un article a un auteur, un auteur a plusieurs articles |
| **Un → un** | `OneToOneField` | Utilisateur ↔ profil |
| **Plusieurs → plusieurs** | `ManyToManyField` (+ `through` pour porter des données) | Article ↔ catégories |

`related_name` nomme la **relation inverse** (`article.commentaires`) ; sans lui, Django utilise `commentaire_set`. On peut référencer un modèle par chaîne (`"blog.Article"`) pour éviter les imports circulaires.

| `on_delete` | Comportement à la suppression de l'objet référencé |
| --- | --- |
| `CASCADE` | Supprime aussi les objets liés |
| `PROTECT` | Interdit la suppression (`ProtectedError`) |
| `RESTRICT` | Interdit, sauf suppression en cascade par un autre chemin |
| `SET_NULL` / `SET_DEFAULT` / `SET(valeur)` | Remplace la référence (`SET_NULL` exige `null=True`) |
| `DO_NOTHING` | Rien (la base peut refuser) |
| **`DB_CASCADE`**, **`DB_SET_NULL`**, **`DB_SET_DEFAULT`** *(6.1)* | **Délégué à la base de données** (contraintes `ON DELETE`) : plus rapide, sans charger les objets |

```python
# python manage.py shell
article = Article.objects.first()
categorie = Categorie.objects.first()

print(article.commentaires.all())                       # relation inverse (related_name)
article.categories.add(categorie)                       # ManyToMany : add / remove / set / clear
print(Article.objects.filter(categories__slug="python"))
```

## Migrations

> **Définition.** Une **migration** est un fichier Python qui décrit une **évolution du schéma** (créer une table, ajouter une colonne…). L'ensemble forme l'**historique** versionné du schéma, applicable de façon reproductible sur toute base.

```bash
python manage.py makemigrations                 # détecte les changements de modèles → fichiers dans migrations/
python manage.py makemigrations blog -n ajout_note
python manage.py migrate                        # applique
python manage.py showmigrations
python manage.py sqlmigrate blog 0002           # voir le SQL
python manage.py migrate blog 0001              # revenir en arrière
python manage.py makemigrations --check --dry-run   # (CI) échoue s'il manque une migration
python manage.py squashmigrations blog 0001 0020    # condenser l'historique
```

Cycle de travail : **1)** modifier `models.py` ; **2)** `makemigrations` ; **3)** relire le fichier généré ; **4)** `migrate` ; **5)** committer modèles **et** migrations ensemble.

**Migration de données** (`RunPython`) :

```python
# apps/blog/migrations/0004_remplir_slugs.py
from django.db import migrations
from django.utils.text import slugify

def remplir_slugs(apps, schema_editor):
    Article = apps.get_model("blog", "Article")        # modèle HISTORIQUE, jamais l'import direct
    for a in Article.objects.filter(slug=""):
        a.slug = slugify(a.titre)
        a.save(update_fields=["slug"])

class Migration(migrations.Migration):
    dependencies = [("blog", "0003_article_slug")]
    operations = [migrations.RunPython(remplir_slugs, migrations.RunPython.noop)]
```

- Le **modèle historique** (`apps.get_model`) reflète le schéma **à ce point de l'historique** ; l'importer directement casserait la migration dès que le modèle évolue.
- Le second argument de `RunPython` (ici `noop`) est l'opération **inverse**, nécessaire pour pouvoir annuler la migration.

> **Règles d'or** : **versionnez** les migrations dans Git ; **ne modifiez jamais** une migration déjà appliquée en production (créez-en une nouvelle) ; ajoutez une colonne `NOT NULL` en **plusieurs étapes** (nullable → remplissage → contrainte) pour ne pas verrouiller de grosses tables (voir section « Déploiements sans interruption »).

## Validation et nettoyage

```python
# apps/blog/models.py : méthode à ajouter dans la classe Article
from django.core.exceptions import ValidationError

class Article(models.Model):
    # ... champs de la section « Définir un modèle » ...

    def clean(self):        # validation globale (appelée par full_clean et les ModelForm)
        if self.statut == self.Statut.PUBLIE and len(self.contenu) < 100:
            raise ValidationError({"contenu": "Un article publié doit contenir au moins 100 caractères."})
```

> **Piège capital** : `save()` n'appelle **pas** `full_clean()` automatiquement. La validation s'exécute dans les **formulaires** (`ModelForm`) et l'admin, pas lors d'un `Article.objects.create(...)`. Les **contraintes de base** (`CheckConstraint`, `UniqueConstraint`) sont plus fiables que la seule validation Python, car elles protègent aussi contre les écritures directes et les accès concurrents.

## Méthodes, propriétés et gestionnaires

```python
class Article(models.Model):
    # ... champs de la section « Définir un modèle » ...

    @property
    def temps_de_lecture(self) -> int:
        return max(1, len(self.contenu.split()) // 200)

    def publier(self) -> None:                                   # logique métier dans le modèle
        self.statut = self.Statut.PUBLIE
        self.publie_le = timezone.now()
        self.save(update_fields=["statut", "publie_le"])
```

```python
class ArticleManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().select_related("auteur")
```

- Un **gestionnaire** (*manager*, `objects`) est l'interface de requête d'un modèle ; on peut en définir de personnalisés. Pour des méthodes chaînables, préférez un **QuerySet personnalisé** converti en gestionnaire par `as_manager()` (section « Gestionnaires et QuerySets personnalisés »).
- Modèle **« gras »** (*fat model*) : la logique propre à une entité vit dans le modèle ; la logique **transverse** (plusieurs modèles, services externes) dans des services.

## Héritage de modèles

| Type | Table(s) | Usage |
| --- | --- | --- |
| **Classe abstraite** (`Meta: abstract = True`) | Aucune table pour le parent ; les champs sont **copiés** dans chaque enfant | **Champs communs** (horodatage) |
| **Multi-table** | Une table par modèle, liées par un `OneToOne` implicite | Hiérarchie avec requêtes sur le parent (attention aux jointures) |
| **Proxy** (`proxy = True`) | Aucune nouvelle | Changer le **comportement** (gestionnaire, méthodes, tri) sans changer le schéma |

```python
from django.db import models

class Horodate(models.Model):
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Note(Horodate):                                           # hérite de cree_le et modifie_le
    texte = models.TextField()
```

## Performances (aperçu)

`select_related` / `prefetch_related` (problème N+1), `only()` / `defer()`, index, `bulk_create` : voir la section « ORM : requêtes et optimisation ».

## SQL brut

```python
# python manage.py shell
from django.db import connection

# paramètres : toujours liés (%s), jamais de f-string
for article in Article.objects.raw("SELECT * FROM blog_article WHERE note > %s", [3]):
    print(article.titre)

with connection.cursor() as curseur:
    curseur.execute("SELECT COUNT(*) FROM blog_article WHERE statut = %s", ["publie"])
    print(curseur.fetchone())                                   # (nombre,)
```

> **Ne construisez jamais du SQL avec des f-strings ou l'opérateur `%`** sur des données utilisateur : c'est l'**injection SQL**. Les paramètres liés (`%s` + liste) sont transmis séparément au pilote, qui les protège.

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| `null=True` sur `CharField` | Préférer `""` |
| Float pour de l'argent | `DecimalField` |
| Compter sur `save()` pour valider | `full_clean()` ou contraintes de base |
| Modèle utilisateur importé directement | `settings.AUTH_USER_MODEL` |
| Migration modifiée après déploiement | Nouvelle migration |

## À retenir

- Le modèle est la **source de vérité** ; choisissez types, options, contraintes et index avec soin.
- `ForeignKey` + `on_delete` réfléchi ; `through` pour les relations portant des données.
- Les migrations sont du code **versionné** : relues, committées, jamais réécrites après déploiement.

---

# ORM : requêtes et optimisation

## Objectifs d'apprentissage

Effectuer toutes les opérations CRUD avec l'ORM ; comprendre la **paresse** et le **cache** des QuerySets ; composer des filtres avec lookups, `Q` et `F` ; agréger et annoter (expressions, sous-requêtes, fenêtrage) ; **éliminer le problème N+1** (`select_related`, `prefetch_related`, `fetch_mode`) ; optimiser ; gérer les transactions, l'asynchrone, plusieurs bases, les gestionnaires personnalisés et la recherche plein texte.

## Opérations de base

Un **QuerySet** est une requête *en cours de construction* ; un **gestionnaire** (`Article.objects`) en produit. Les exemples ci-dessous se tapent dans `python manage.py shell` (les modèles y sont importés automatiquement depuis Django 5.2).

```python
from datetime import timedelta
from django.utils import timezone

user = Utilisateur.objects.first()                      # un auteur existant

# Créer
article = Article.objects.create(titre="Bonjour", slug="bonjour", contenu="…", auteur=user)
a = Article(titre="X", slug="x", contenu="…", auteur=user)
a.save()
Article.objects.bulk_create(
    [Article(titre=f"T{i}", slug=f"t{i}", contenu="…", auteur=user) for i in range(100)], batch_size=500
)

# Lire
print(Article.objects.all())
print(Article.objects.get(pk=article.pk))               # DoesNotExist / MultipleObjectsReturned
print(Article.objects.filter(statut="publie").exclude(auteur=user))
print(Article.objects.first(), Article.objects.last(), Article.objects.exists(), Article.objects.count())
print(Article.objects.get_or_create(slug="x2", defaults={"titre": "X2", "contenu": "…", "auteur": user}))  # (objet, créé)
print(Article.objects.update_or_create(slug="x2", defaults={"titre": "Y"}))

# Modifier
article.titre = "Nouveau"
article.save(update_fields=["titre"])
print(Article.objects.filter(statut="brouillon").update(statut="archive"))   # UPDATE en une requête : nb de lignes
objets = list(Article.objects.filter(titre__startswith="T"))
for objet in objets:
    objet.note = 3
Article.objects.bulk_update(objets, ["note"])

# Supprimer
article.delete()
limite = timezone.now() - timedelta(days=365)
print(Article.objects.filter(cree_le__lt=limite).delete())                   # (nombre total, détail par modèle)
```

**Comprendre les méthodes :**

- `get()` renvoie **un seul** objet et lève `DoesNotExist` ou `MultipleObjectsReturned` ; `filter()` renvoie toujours un QuerySet (éventuellement vide).
- `save(update_fields=[...])` n'écrit que les colonnes citées (plus rapide, évite d'écraser des modifications concurrentes).
- `update()` et `delete()` sur un QuerySet s'exécutent en **une seule requête SQL** et **ne déclenchent ni `save()` ni les signaux `post_save`** (voir section « Signaux »).
- `bulk_create` / `bulk_update` regroupent les écritures ; eux non plus n'appellent pas `save()`.

> **Un QuerySet est paresseux.** Le SQL n'est exécuté qu'à l'**évaluation** : itération, `list()`, `len()`, découpage avec pas, `bool()`, `repr`. Une fois évalué, il est **mis en cache** (le deuxième parcours ne refait pas de requête). Chaîner `.filter().exclude().order_by()` ne crée que des objets de requête : une seule requête part, tout à la fin.

## Filtres et lookups

Un **lookup** s'écrit `champ__opérateur=valeur`.

| Lookup | SQL | Exemple |
| --- | --- | --- |
| `exact`, `iexact` | `=` | `titre__iexact="django"` |
| `contains`, `icontains` | `LIKE '%…%'` | `titre__icontains="py"` |
| `startswith`, `endswith` | `LIKE` | `titre__startswith="Dj"` |
| `in` | `IN (…)` | `pk__in=[1, 2, 3]` |
| `gt`, `gte`, `lt`, `lte` | `>`, `>=`… | `note__gte=4` |
| `range` | `BETWEEN` | `cree_le__range=(debut, fin)` |
| `isnull` | `IS NULL` | `auteur__isnull=True` |
| `year`, `month`, `day`, `date`, `week_day` | dates | `publie_le__year=2026` |
| `regex`, `iregex` | expression régulière | `titre__regex=r"^Dj"` |
| Relations | `__` | `auteur__username="alice"`, `categories__slug="python"` |
| JSON | `__clé` | `metadonnees__couleur="rouge"` |

```python
from django.db.models import F, Q

print(Article.objects.filter(Q(titre__icontains="django") | Q(contenu__icontains="django")))   # OR
print(Article.objects.filter(~Q(statut="brouillon"), note__gte=3))                               # NOT + AND
print(Article.objects.filter(modifie_le__gt=F("cree_le")))                                       # comparer deux champs
Article.objects.filter(note__lt=5).update(note=F("note") + 1)                                    # incrément atomique
```

- Plusieurs arguments dans un même `filter()` s'**associent par AND** ; `Q` permet `|` (OR), `&` (AND) et `~` (NOT).
- **`F()`** référence la valeur d'une colonne **dans la base** : l'opération est atomique et évite la « course » lecture-modification-écriture en Python.
- Attention aux filtres sur des relations *plusieurs* : `filter(categories__slug="a", categories__nom="B")` dans **un seul** `filter` exige la même catégorie ; dans deux `filter` chaînés, des catégories potentiellement différentes.

## Tri, découpage, valeurs

```python
print(Article.objects.order_by("-publie_le", "titre"))
print(Article.objects.order_by("?"))                    # aléatoire (coûteux)
print(Article.objects.all()[:10])                       # LIMIT 10 (pagination : [20:30])
print(Article.objects.values("id", "titre"))            # dictionnaires
print(Article.objects.values_list("titre", flat=True))  # liste de valeurs
print(Article.objects.in_bulk([1, 2]))                  # {id: objet}
print(Article.objects.distinct(), Article.objects.reverse(), Article.objects.none())
```

Le découpage `[a:b]` se traduit par `LIMIT`/`OFFSET` ; il n'accepte pas d'indices négatifs. `values()` / `values_list()` évitent d'instancier des objets : plus léger pour de gros volumes.

## Agrégation et annotation

- **`aggregate()`** calcule une valeur sur **tout** le QuerySet (résultat : un dictionnaire).
- **`annotate()`** ajoute une valeur calculée **à chaque objet** (résultat : un QuerySet). Combiné à `values()`, il fait un `GROUP BY`.

```python
from django.db.models import Avg, Count, Max

print(Article.objects.aggregate(total=Count("id"), moyenne=Avg("note"), maxi=Max("publie_le")))

auteurs = (Utilisateur.objects
           .annotate(nb_articles=Count("articles", distinct=True), note_moyenne=Avg("articles__note"))
           .filter(nb_articles__gte=1)
           .order_by("-nb_articles"))
for a in auteurs:
    print(a.username, a.nb_articles)
```

### Expressions et fonctions

```python
from django.db.models import Case, CharField, Count, Exists, F, OuterRef, Subquery, Value, When, Window
from django.db.models.functions import RowNumber, TruncMonth

niveaux = Article.objects.annotate(niveau=Case(
    When(note__gte=4, then=Value("excellent")), When(note__gte=2, then=Value("bon")),
    default=Value("faible"), output_field=CharField()))

dernier = Commentaire.objects.filter(article=OuterRef("pk")).order_by("-cree_le")
avec_dernier = Article.objects.annotate(dernier_commentaire=Subquery(dernier.values("texte")[:1]))

print(Article.objects.filter(Exists(Commentaire.objects.filter(article=OuterRef("pk")))))     # articles commentés

classement = Article.objects.annotate(
    rang=Window(expression=RowNumber(), partition_by=F("auteur"), order_by=F("note").desc()))  # fenêtrage

print(Article.objects.annotate(mois=TruncMonth("publie_le")).values("mois").annotate(n=Count("id")))
```

| Outil | Rôle |
| --- | --- |
| `Case` / `When` | Équivalent SQL de `CASE WHEN` (logique conditionnelle) |
| `Subquery` + `OuterRef` | Sous-requête corrélée (référence la ligne externe) |
| `Exists` | Test d'existence efficace (`EXISTS`) |
| `Window` + `RowNumber`, `Rank`, `Lag`… | Fonctions de **fenêtrage** (classements, cumuls par groupe) |
| `TruncMonth`, `TruncDate`, `Coalesce`, `Lower`, `Concat`… | Fonctions de base de données |

## Relations et jointures : éviter le problème N+1

> **Définition — N+1.** Anti-patron où l'on exécute **1** requête pour lister N objets, puis **N** requêtes supplémentaires (une par objet) pour charger une relation. Avec 100 articles : 101 requêtes au lieu de 1 ou 2. C'est la cause n°1 des sites Django lents.

```python
from django.db.models import Prefetch

# Mauvais : N+1 (1 requête + 1 par article)
for a in Article.objects.all():
    print(a.auteur.username)

# Bon : select_related : JOIN pour les relations « vers un » (ForeignKey, OneToOne)
for a in Article.objects.select_related("auteur", "auteur__profil"):
    print(a.auteur.username)

# Bon : prefetch_related : 2e requête groupée pour « vers plusieurs » (ManyToMany, relations inverses)
for a in Article.objects.prefetch_related("categories", "commentaires"):
    print(a.titre, a.commentaires.count())

# Préchargement filtré
articles = Article.objects.prefetch_related(
    Prefetch("commentaires", queryset=Commentaire.objects.filter(valide=True), to_attr="commentaires_valides")
)
for a in articles:
    print(a.titre, len(a.commentaires_valides))
```

|  | `select_related` | `prefetch_related` |
| --- | --- | --- |
| Relations | `ForeignKey`, `OneToOne` (vers un) | `ManyToMany`, relations inverses (vers plusieurs), GenericForeignKey |
| Mécanisme | **Une** requête avec `JOIN` | **Une requête supplémentaire** par relation, jointure faite en Python |
| Coût | Lignes plus larges | Requêtes `IN (…)` |

Attention : dans la boucle ci-dessus, `a.commentaires.count()` refait une requête même après `prefetch_related` ; utilisez `len(a.commentaires.all())` pour exploiter le cache préchargé, ou une annotation `Count`.

### Modes de chargement des champs *(6.1, ajout)*

Django 6.1 permet de **choisir le comportement** du chargement à la demande pour contrer le N+1 **sans** modifier chaque requête (détail exact de l'API : notes de version 6.1) :

```python
from django.db import models

articles = Article.objects.fetch_mode(models.FETCH_PEERS)   # charge la relation pour TOUS les objets « pairs » en une requête
for a in articles:
    print(a.auteur.username)                                # 2 requêtes au total, malgré la boucle

# FETCH_ONE (comportement classique) · FETCH_RAISE : lève une erreur si un chargement à la demande a lieu
#                                                         (détecter les N+1 dans les tests)
```

## Optimiser les requêtes

| Technique | Effet |
| --- | --- |
| `select_related` / `prefetch_related` | Supprime le N+1 |
| **`only()` / `defer()`** | Ne charge que (ou exclut) certaines colonnes |
| **`values()` / `values_list()`** | Évite l'instanciation d'objets |
| **`exists()`** au lieu de `len()` / `bool()` | `SELECT 1 … LIMIT 1` |
| **`count()`** au lieu de `len(qs)` | `SELECT COUNT(*)` |
| **`iterator(chunk_size=…)`** | Gros volumes, mémoire constante |
| **`bulk_create` / `bulk_update`** | Insertions / mises à jour en lot |
| **Index** (`db_index`, `Meta.indexes`) | Accélère filtres et tris |
| **`F()`** | Opérations dans la base |
| `.explain()` | Plan d'exécution SQL |
| `django-debug-toolbar`, `connection.queries`, `django-silk` | Mesurer |

```python
from django.db import connection
from django.test.utils import CaptureQueriesContext

print(Article.objects.filter(statut="publie").explain(analyze=True))

with CaptureQueriesContext(connection) as ctx:
    print([a.auteur.username for a in Article.objects.select_related("auteur")])
print(len(ctx), "requête(s)")                            # 1 requête
```

**Méthode** : *mesurez d'abord*, optimisez ensuite. Un index inutile ralentit les écritures ; un `select_related` excessif ramène trop de colonnes.

## Transactions

> **Définition.** Une **transaction** regroupe plusieurs opérations en un bloc **atomique** : tout réussit, ou rien n'est enregistré (propriétés ACID).

```python
# apps/boutique/services.py
from django.db import transaction
from django.db.models import F

from .models import Commande, Produit
from .tasks import envoyer_confirmation                   # tâche présentée en section « Tâches en arrière-plan »

@transaction.atomic                                        # tout ou rien
def passer_commande(lignes: list[tuple[int, int]]) -> Commande:
    commande = Commande.objects.create()
    for produit_id, quantite in lignes:
        Produit.objects.select_for_update().filter(pk=produit_id).update(quantite=F("quantite") - quantite)
    transaction.on_commit(lambda: envoyer_confirmation.delay(str(commande.pk)))   # APRÈS la validation
    return commande
```

- `transaction.atomic` s'utilise en **décorateur** ou en **gestionnaire de contexte** (`with transaction.atomic():`) ; les blocs imbriqués créent des *savepoints*.
- `select_for_update()` **verrouille** les lignes jusqu'à la fin de la transaction (empêche deux commandes de se partager le même stock).
- `transaction.on_commit(fonction)` diffère une action (envoi d'e-mail, mise en file d'une tâche) **après** la validation : sinon le worker pourrait chercher un objet pas encore enregistré.
- `ATOMIC_REQUESTS = True` (dans `DATABASES`) enveloppe chaque requête HTTP dans une transaction.

## ORM asynchrone *(ajout)*

Préfixe `a` pour les opérations **terminales** (`aget`, `acreate`, `acount`, `afirst`, `aexists`…), `async for` pour l'itération :

```python
import asyncio

async def exemples():
    auteur = await Utilisateur.objects.afirst()
    article = await Article.objects.aget(pk=1)
    nb = await Article.objects.filter(statut="publie").acount()
    await Article.objects.acreate(titre="X", slug="x-async", contenu="…", auteur=auteur)
    async for a in Article.objects.filter(statut="publie"):
        print(a.titre)
    existe = await Article.objects.filter(slug="x-async").aexists()
    print(article.titre, nb, existe)

asyncio.run(exemples())      # dans un script ; dans une vue asynchrone, utilisez directement await
```

Les opérations non encore natives peuvent être appelées avec `sync_to_async` (section « Programmation asynchrone, ASGI et WebSockets »). Le **traitement** de la requête reste exécuté dans un pool de threads côté pilote : l'async de l'ORM apporte surtout la *compatibilité* avec les vues asynchrones.

## Plusieurs bases de données

```python
# settings.py
DATABASES = {
    "default": env.db("DATABASE_URL"),
    "lecture": env.db("DATABASE_REPLICA_URL"),
}
DATABASE_ROUTERS = ["config.routers.LectureEcriture"]
```

```python
# config/routers.py
class LectureEcriture:
    def db_for_read(self, model, **hints):
        return "lecture"

    def db_for_write(self, model, **hints):
        return "default"

    def allow_relation(self, o1, o2, **hints):
        return True

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        return db == "default"
```

```python
print(Article.objects.using("lecture").all())            # forcer une base précise
```

Un **routeur** décide quelle base utiliser pour chaque lecture/écriture/migration. Attention au **retard de réplication** : lire sur le réplica juste après une écriture peut renvoyer des données anciennes.

## Référence : méthodes de `QuerySet`, lookups et API d'instance *(ajout)*

### Méthodes qui renvoient un `QuerySet` (chaînables, évaluation paresseuse)

| Méthode | Rôle |
| --- | --- |
| `all()`, `none()` | Tous les objets ; QuerySet vide (n'interroge pas la base) |
| `filter(...)`, `exclude(...)` | Sélection ; conditions multiples = **ET** (utilisez `Q` pour OU / NON) |
| `annotate(...)`, `alias(...)` | Ajoute une valeur calculée **sélectionnée** / **utilisable seulement dans les filtres** |
| `order_by(...)`, `reverse()` | Tri (`"-champ"` = décroissant ; `"?"` = aléatoire, coûteux) |
| `distinct(*champs)` | Supprime les doublons (`DISTINCT ON` : PostgreSQL) |
| `values(*champs)`, `values_list(*champs, flat=False, named=False)` | Dictionnaires / tuples au lieu d'instances |
| `select_related(...)`, `prefetch_related(...)`, `Prefetch(...)` | Chargement anticipé des relations (voir « N+1 ») |
| `defer(*champs)`, `only(*champs)` | Ne pas charger / ne charger que certains champs |
| `union()`, `intersection()`, `difference()` | Opérations ensemblistes |
| `select_for_update(nowait=False, skip_locked=False, of=(), no_key=False)` | Verrou de lignes (dans une transaction) |
| `using("alias")` | Choisir la base de données |
| `dates(champ, "month")`, `datetimes(champ, "day")` | Dates distinctes |
| `raw(sql, params)` | SQL brut → instances (toujours **paramétré**) |

### Méthodes qui **évaluent** la requête (ou renvoient autre chose)

| Méthode | Renvoie |
| --- | --- |
| `get(...)` | **Un** objet ; `DoesNotExist` ou `MultipleObjectsReturned` |
| `first()`, `last()`, `earliest(champ)`, `latest(champ)` | Un objet ou `None` (`earliest`/`latest` lèvent `DoesNotExist`) |
| `count()`, `exists()`, `contains(obj)` | Entier / booléens (efficaces : n'amènent pas les lignes) |
| `aggregate(...)` | Dictionnaire d'agrégats |
| `in_bulk(id_list)` | Dictionnaire `{pk: objet}` |
| `iterator(chunk_size=2000)` | Parcours **sans cache** (gros volumes) |
| `create(**champs)`, `get_or_create(defaults=..., **recherche)`, `update_or_create(...)` | Objet (et booléen `créé` pour les deux derniers) |
| `bulk_create(objs, batch_size=None, ignore_conflicts=False, update_conflicts=False, ...)`, `bulk_update(objs, champs)` | Opérations par lots (**ne déclenchent pas** `save()` ni les signaux) |
| `update(**champs)`, `delete()` | Mise à jour / suppression **en SQL** (ne passent pas par `save()` / `delete()` des instances) |
| `explain()` | Plan d'exécution SQL |

Presque toutes ont une **version asynchrone** préfixée par `a` (`aget`, `acount`, `acreate`, `aexists`, `afirst`…) et on parcourt un QuerySet avec `async for` (`aiterator()` pour les gros volumes).

### Lookups de champ

| Lookup | SQL approximatif | Exemple |
| --- | --- | --- |
| `exact` / `iexact` | `=` / `LIKE` insensible à la casse | `titre__iexact="django"` |
| `contains` / `icontains` | `LIKE %x%` | `titre__icontains="orm"` |
| `startswith` / `endswith` (+ `i…`) | `LIKE x%` / `%x` | `slug__startswith="dj"` |
| `in` | `IN (…)` | `statut__in=["publie", "archive"]` |
| `gt`, `gte`, `lt`, `lte` | `>`, `>=`, `<`, `<=` | `prix__gte=10` |
| `range` | `BETWEEN` | `publie_le__range=(debut, fin)` |
| `isnull` | `IS NULL` | `supprime_le__isnull=True` |
| `regex` / `iregex` | Expression régulière (selon la base) | `titre__regex=r"^[A-Z]"` |
| `date`, `year`, `month`, `day`, `week`, `week_day`, `quarter`, `time`, `hour`, `minute`, `second`, `iso_year` | Extraction de parties de date | `publie_le__year=2026` |
| Relations | `__` traverse les relations | `auteur__email__endswith="@exemple.fr"` |
| `JSONField` | Clés et contenance | `donnees__cle="x"`, `donnees__has_key="x"`, `donnees__contains={...}` |

Combiner des conditions : `Q(a=1) | Q(b=2)`, `~Q(c=3)`, `Q(a=1) & Q(b=2)` ; comparer deux colonnes : `filter(stock__lt=F("seuil"))`.

### API d'une instance de modèle

| Méthode | Rôle |
| --- | --- |
| `save(force_insert=False, force_update=False, using=None, update_fields=None)` | Insère ou met à jour ; `update_fields=["titre"]` n'écrit **que** ces colonnes (plus rapide, évite d'écraser des modifications concurrentes) |
| `delete(using=None, keep_parents=False)` | Supprime (applique `on_delete`) |
| `refresh_from_db(fields=None)` | Recharge depuis la base |
| `full_clean(exclude=None, validate_unique=True, validate_constraints=True)` | Valide champs, `clean()`, unicité et contraintes ; **n'est pas appelé par `save()`** |
| `clean_fields()`, `clean()`, `validate_unique()`, `validate_constraints()` | Étapes de la validation |
| `get_FOO_display()` | Libellé d'un champ à `choices` |
| `get_next_by_FOO()`, `get_previous_by_FOO()` | Voisins selon un champ date |
| `pk` | Alias de la clé primaire |
| `Model.from_db(db, field_names, values)` | Crochet de construction depuis une ligne (avancé) |
| `get_absolute_url()` | À définir : URL canonique (utilisée par `redirect(obj)`, l'admin, les flux) |

### Options de `class Meta` fréquentes

| Option | Rôle |
| --- | --- |
| `ordering` | Tri par défaut (ajoute un `ORDER BY` à **chaque** requête : à utiliser avec discernement) |
| `verbose_name`, `verbose_name_plural` | Noms lisibles |
| `db_table` | Nom de la table |
| `indexes`, `constraints` | Index et contraintes (`UniqueConstraint`, `CheckConstraint(condition=...)`) |
| `permissions`, `default_permissions` | Permissions personnalisées / par défaut |
| `get_latest_by` | Champ pour `latest()`/`earliest()` |
| `abstract`, `proxy`, `managed` | Héritage et gestion par les migrations |
| `unique_together` | **Ancien** : préférez `UniqueConstraint` |
| `default_related_name`, `base_manager_name`, `default_manager_name` | Gestionnaires et noms inverses |

## Gestionnaires et QuerySets personnalisés

```python
# apps/blog/models.py (extrait)
from django.db import models

class ArticleQuerySet(models.QuerySet):
    def publies(self):
        return self.filter(statut="publie")

    def de(self, user):
        return self.filter(auteur=user)

class Article(models.Model):
    # ... champs de la section « Définir un modèle » ...
    objects = ArticleQuerySet.as_manager()
```

```python
user = Utilisateur.objects.first()
print(Article.objects.publies().de(user))                # chaînable
```

`as_manager()` expose les méthodes du QuerySet sur le gestionnaire **et** sur les résultats chaînés : `Article.objects.publies().de(user)` fonctionne, ce que ne permet pas un gestionnaire classique. C'est le meilleur endroit pour les **requêtes réutilisables** (principe : vues minces).

## Recherche plein texte (PostgreSQL)

```python
from django.contrib.postgres.search import SearchQuery, SearchRank, SearchVector

vecteur = SearchVector("titre", weight="A") + SearchVector("contenu", weight="B")
resultats = (Article.objects
             .annotate(rang=SearchRank(vecteur, SearchQuery("django orm", config="french")))
             .filter(rang__gt=0.1)
             .order_by("-rang"))
print([(a.titre, a.rang) for a in resultats])
```

Le **plein texte** analyse la langue (radicalisation, mots vides) et classe par pertinence, contrairement à `icontains`. Les poids `A`/`B` donnent plus d'importance au titre. Pour de gros besoins : `django-haystack`, `django-elasticsearch-dsl`, **Meilisearch**, **Typesense**.

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| `len(qs)` / `if qs:` sur un gros QuerySet | `count()` / `exists()` |
| Boucle d'`save()` pour des milliers d'objets | `bulk_create` / `bulk_update` / `update()` |
| Accès à une relation dans une boucle | `select_related` / `prefetch_related` |
| `order_by("?")` sur grosse table | Échantillonnage côté base ou identifiants |
| Lecture-modification-écriture en Python | `F()` ou `select_for_update()` |
| Signal attendu après `update()` / `bulk_*` | Appeler explicitement |

## À retenir

- **Paresse + cache** : le SQL part à l'évaluation ; enchaînez librement.
- Attaquez le **N+1** avec `select_related` / `prefetch_related` (ou `fetch_mode`), mesurez avec `assertNumQueries` et la debug toolbar.
- Poussez le travail vers la base : `F`, agrégats, annotations, `bulk_*`, index.

---

# Interface d'administration

## Objectifs d'apprentissage

Activer l'admin et créer un superutilisateur ; enregistrer et personnaliser un modèle (`ModelAdmin`, `inlines`, filtres, recherche, actions, champs calculés) ; gérer permissions et groupes ; personnaliser l'apparence ; connaître les paquets d'extension ; sécuriser l'admin.

## Activer et utiliser l'admin

L'**admin** est un back-office **généré automatiquement** à partir des modèles : idéal pour la gestion de contenu et les outils internes. Il est conçu pour le **personnel de confiance**, pas pour les utilisateurs finaux.

```python
# config/urls.py
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),      # en production, changez l'URL (« gestion-x7k2/ ») et protégez l'accès
]
```

```bash
python manage.py createsuperuser
```

## Enregistrer et personnaliser un modèle

```python
# apps/blog/admin.py
from django.contrib import admin
from django.db.models import Count
from .models import Article, Categorie, Commentaire

class CommentaireInline(admin.TabularInline):                  # modifier les commentaires dans la page de l'article
    model = Commentaire
    extra = 0
    readonly_fields = ["cree_le"]

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ["titre", "auteur", "statut", "publie_le", "nb_commentaires"]
    list_filter = ["statut", "categories", "publie_le"]
    list_editable = ["statut"]
    list_select_related = ["auteur"]                           # évite le N+1 dans la liste
    search_fields = ["titre", "contenu", "auteur__username"]
    date_hierarchy = "publie_le"
    prepopulated_fields = {"slug": ("titre",)}
    autocomplete_fields = ["auteur"]                           # nécessite search_fields sur UtilisateurAdmin
    filter_horizontal = ["categories"]
    readonly_fields = ["cree_le", "modifie_le"]
    inlines = [CommentaireInline]
    actions = ["publier"]
    show_facets = admin.ShowFacets.ALLOW                       # (5.0) compteurs dans les filtres
    ordering = ["-publie_le"]
    list_per_page = 25

    fieldsets = [
        (None, {"fields": ["titre", "slug", "auteur"]}),
        ("Contenu", {"fields": ["contenu", "categories"]}),
        ("Publication", {"fields": ["statut", "publie_le"], "classes": ["collapse"]}),
    ]

    @admin.display(description="Commentaires", ordering="nb_commentaires")
    def nb_commentaires(self, obj) -> int:
        return obj.nb_commentaires

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(nb_commentaires=Count("commentaires"))

    @admin.action(description="Publier les articles sélectionnés")
    def publier(self, request, queryset):
        n = queryset.update(statut=Article.Statut.PUBLIE)
        self.message_user(request, f"{n} article(s) publié(s).")

    def has_delete_permission(self, request, obj=None):        # contrôle d'accès fin
        return request.user.is_superuser

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ["nom", "slug"]
    prepopulated_fields = {"slug": ("nom",)}
```

Pour `autocomplete_fields`, l'administration du modèle utilisateur doit définir `search_fields` :

```python
# apps/comptes/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Utilisateur

@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
    search_fields = ["username", "email"]
```

| Option de `ModelAdmin` | Rôle |
| --- | --- |
| `list_display`, `list_display_links`, `list_editable`, `list_filter`, `search_fields`, `date_hierarchy`, `ordering`, `list_per_page` | **Liste** : colonnes, liens, édition en ligne, filtres latéraux, recherche, navigation par date, tri, pagination |
| `fields`, `fieldsets`, `readonly_fields`, `prepopulated_fields`, `filter_horizontal`, `autocomplete_fields`, `raw_id_fields`, `formfield_overrides` | **Formulaire** : champs, regroupements, lecture seule, préremplissage, widgets de relations |
| `inlines` (`TabularInline`, `StackedInline`) | Objets liés éditables sur la même page |
| `actions` | Actions groupées sur la sélection |
| `save_model`, `get_queryset`, `get_form`, `has_*_permission` | Personnalisation avancée |
| `show_facets` | Facettes (5.0) |

**Points d'attention :** `list_select_related` et l'annotation dans `get_queryset` évitent le N+1 dans la liste ; `@admin.display` décrit une colonne calculée (libellé, tri possible via `ordering`) ; `@admin.action` définit une action groupée.

## Permissions et groupes

Chaque modèle reçoit **4 permissions** automatiques : `add`, `change`, `delete`, `view`. Créez des **groupes** (ex. « Rédacteurs ») et attribuez-leur des permissions dans l'admin ; limitez le nombre de **superutilisateurs** (qui ont tous les droits). Les surcharges `has_add_permission`, `has_change_permission`, `has_delete_permission`, `has_view_permission` permettent un contrôle par objet ou par utilisateur.

## Personnaliser l'apparence

```python
from django.contrib import admin

admin.site.site_header = "Administration — Mon site"
admin.site.site_title = "Mon site"
admin.site.index_title = "Tableau de bord"
```

- Surcharger les templates : `templates/admin/base_site.html` (`{% extends "admin/base.html" %}`).
- Thèmes et interfaces modernes : voir ci-dessous.

## Paquets pour l'admin

| Paquet | Apport |
| --- | --- |
| **`django-unfold`** | Interface **moderne** (Tailwind), tableaux de bord, widgets |
| **`django-jazzmin`**, **`django-grappelli`**, **`django-admin-interface`** | Thèmes |
| **`django-import-export`** | Import / export CSV, Excel, JSON |
| **`django-simple-history`** | **Historique** des modifications (qui, quand, quoi) |
| **`django-reversion`** | Versions et **restauration** |
| **`django-admin-sortable2`**, **`django-adminactions`** | Tri par glisser-déposer, actions avancées |
| **`django-ckeditor-5`**, **`django-tinymce`** | Éditeur riche (`django-ckeditor` v4 est **abandonné**) |
| **`django-otp`** / `django-two-factor-auth` | **Double authentification** pour l'admin |
| **`django-axes`** | Blocage des tentatives de connexion répétées |

## Sécurité de l'admin

- URL **non standard**, **HTTPS** obligatoire, **2FA**, accès restreint par IP / VPN si possible.
- Comptes **nominatifs**, permissions minimales, journal d'activité (`LogEntry`) consulté régulièrement.
- N'exposez pas l'admin à des utilisateurs non fiables : il est conçu pour le **personnel**.

## À retenir

- Quelques lignes suffisent pour un back-office complet ; configurez `list_display`, `search_fields`, `list_filter`, `inlines`.
- Soignez les requêtes (`list_select_related`, `get_queryset`) et les **permissions**.
- Sécurisez l'admin : HTTPS, 2FA, URL changeante, comptes nominatifs.

---

# Formulaires

## Objectifs d'apprentissage

Comprendre le rôle d'un formulaire Django (génération, validation, nettoyage) ; écrire des `Form` et des `ModelForm` avec validation par champ et globale ; traiter un formulaire dans une vue ; rendre les formulaires dans les templates ; utiliser formsets et téléversements de fichiers ; maîtriser le CSRF et l'accessibilité.

## Formulaires simples

> **Définition.** Un **formulaire Django** est une classe qui (1) **décrit** des champs, (2) **valide** les données reçues et les **convertit** en types Python (`cleaned_data`), (3) **génère** le HTML correspondant. Il remplace la validation à la main de `request.POST`, source classique de failles.

```python
# apps/accueil/forms.py
from django import forms
from django.core.exceptions import ValidationError

class ContactForm(forms.Form):
    nom = forms.CharField(max_length=100, label="Votre nom")
    email = forms.EmailField()
    sujet = forms.ChoiceField(choices=[("q", "Question"), ("b", "Bogue")])
    message = forms.CharField(widget=forms.Textarea(attrs={"rows": 5}), min_length=10)
    copie = forms.BooleanField(required=False, label="Recevoir une copie")

    def clean_email(self):                    # validation d'UN champ : clean_<champ>
        email = self.cleaned_data["email"]
        if email.endswith("@spam.test"):
            raise ValidationError("Domaine non autorisé.")
        return email

    def clean(self):                          # validation GLOBALE (plusieurs champs)
        donnees = super().clean()
        if donnees.get("sujet") == "b" and len(donnees.get("message", "")) < 50:
            self.add_error("message", "Décrivez le bogue en détail (50 caractères minimum).")
        return donnees
```

**Cycle de validation** (`form.is_valid()`) : pour chaque champ, conversion (`to_python`) → validateurs → `clean_<champ>()` ; puis `clean()` global. Les erreurs sont collectées dans `form.errors` ; les données valides finissent dans `form.cleaned_data`. Un formulaire est **lié** (*bound*) s'il reçoit des données (`ContactForm(request.POST)`), **non lié** sinon.

## L'API des formulaires en détail *(ajout)*

### Cycle de vie d'un formulaire

```text
Form(data=None, files=None, ...)      → formulaire NON lié (« unbound ») : affiche des champs vides / initiaux
Form(request.POST, request.FILES)     → formulaire LIÉ (« bound ») : prêt à être validé
form.is_valid()                       → déclenche full_clean() :
      1. _clean_fields()   : pour chaque champ → field.clean(valeur) = to_python → validate → run_validators ; puis clean_<champ>()
      2. _clean_form()     : clean() (validation globale)
      3. _post_clean()     : (ModelForm) construit l'instance et appelle full_clean() du modèle
form.cleaned_data / form.errors       → résultats
```

| Attribut / méthode de `Form` | Rôle |
| --- | --- |
| `is_bound` | `True` si le formulaire a reçu des données |
| `is_valid()` | `True` si aucune erreur (renvoie `False` pour un formulaire non lié) |
| `cleaned_data` | Dictionnaire des valeurs **validées et converties** (n'existe qu'après `is_valid()`) |
| `errors` | `ErrorDict` : `{champ: ErrorList}` ; `"__all__"` pour les erreurs globales |
| `form.errors.as_data()`, `.as_json()` | Erreurs structurées (codes inclus) |
| `non_field_errors()` | Erreurs globales (levées dans `clean()` sans champ) |
| `add_error(champ, erreur)` | Ajoute une erreur à un champ (`None` = global) ; retire le champ de `cleaned_data` |
| `has_error(champ, code=None)` | Teste la présence d'une erreur |
| `changed_data` / `has_changed()` | Champs modifiés par rapport à `initial` |
| `initial` | Valeurs initiales du formulaire |
| `prefix` | Préfixe des noms de champs (plusieurs formulaires dans une page) |
| `field_order` | Ordre d'affichage des champs ; `order_fields()` |
| `fields` | Dictionnaire des champs de **cette instance** (modifiable dans `__init__`) |
| `is_multipart()` | `True` si le formulaire contient un champ fichier (`enctype="multipart/form-data"`) |
| `use_required_attribute` | Ajoute l'attribut HTML `required` (`True` par défaut) |
| `error_css_class`, `required_css_class` | Classes CSS ajoutées aux lignes en erreur / obligatoires |
| `template_name`, `renderer` | Template et moteur de rendu du formulaire (rendu par templates) |
| `as_div()`, `as_p()`, `as_ul()`, `as_table()` | Rendus prédéfinis (`as_div` est le rendu par défaut de `{{ form }}`) |

### Arguments communs à tous les champs (`forms.Field`)

| Argument | Rôle |
| --- | --- |
| `required` (`True`) | Champ obligatoire |
| `label`, `label_suffix` | Étiquette ; suffixe (`" :"` par défaut selon la locale) |
| `initial` | Valeur initiale (écrasée par `Form(initial=...)`) |
| `widget` | Widget d'affichage (`forms.Textarea`, `forms.PasswordInput`…) |
| `help_text` | Texte d'aide |
| `error_messages` | Dictionnaire `{code: message}` pour personnaliser les erreurs (`"required"`, `"invalid"`, `"max_length"`…) |
| `validators` | Liste de validateurs supplémentaires |
| `localize` | Entrées/sorties localisées (nombres, dates) |
| `disabled` | Champ **affiché mais ignoré** à la soumission : la valeur envoyée est écartée au profit de l'`initial` (protège contre la falsification) |

**Principaux champs et leurs paramètres.**

| Champ | Paramètres notables | Valeur nettoyée |
| --- | --- | --- |
| `CharField` | `max_length`, `min_length`, `strip` (`True`), `empty_value` | `str` |
| `IntegerField`, `FloatField`, `DecimalField` | `min_value`, `max_value` ; `max_digits`, `decimal_places` | `int`, `float`, `Decimal` |
| `BooleanField` | `required=False` pour une case facultative | `bool` |
| `ChoiceField`, `TypedChoiceField`, `MultipleChoiceField` | `choices`, `coerce`, `empty_value` | `str` / valeur convertie / liste |
| `ModelChoiceField`, `ModelMultipleChoiceField` | `queryset` (**obligatoire**), `empty_label`, `to_field_name` | Instance / QuerySet |
| `DateField`, `DateTimeField`, `TimeField` | `input_formats` | `date`, `datetime`, `time` |
| `EmailField`, `URLField`, `SlugField`, `UUIDField`, `GenericIPAddressField` | validateurs intégrés | `str` / `UUID` |
| `FileField`, `ImageField` | `max_length`, `allow_empty_file` | `UploadedFile` |
| `JSONField` | `encoder`, `decoder` | Objet Python |
| `RegexField` | `regex` | `str` |

### Formulaire complet : validation à trois niveaux

```python
# apps/blog/forms.py
from django import forms
from django.core.exceptions import ValidationError

from .models import Article, Categorie

def interdire_majuscules(valeur: str) -> None:                # niveau 1 : validateur réutilisable (fonction)
    if valeur.isupper() and len(valeur) > 5:
        raise ValidationError("N'écrivez pas tout en majuscules.", code="majuscules")

class ArticleForm(forms.ModelForm):
    confirmer = forms.BooleanField(label="Je confirme", required=True)       # champ hors modèle

    class Meta:
        model = Article
        fields = ["titre", "slug", "contenu", "categories", "publie_le"]     # liste EXPLICITE
        widgets = {"contenu": forms.Textarea(attrs={"rows": 10}),
                   "publie_le": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M")}
        labels = {"titre": "Titre de l'article"}
        help_texts = {"slug": "Laissez vide pour le générer."}
        error_messages = {"titre": {"max_length": "Titre trop long."}}

    def __init__(self, *args, auteur=None, **kwargs):          # argument supplémentaire transmis par la vue
        super().__init__(*args, **kwargs)
        self.auteur = auteur
        self.fields["titre"].validators.append(interdire_majuscules)
        self.fields["categories"].queryset = Categorie.objects.filter(actif=True)   # restreindre les choix
        if self.instance.pk and self.instance.statut == "publie":
            self.fields["slug"].disabled = True                # un slug publié ne change plus

    def clean_titre(self):                                      # niveau 2 : validation d'UN champ (nom : clean_<champ>)
        titre = self.cleaned_data["titre"].strip()
        if Article.objects.filter(titre__iexact=titre).exclude(pk=self.instance.pk).exists():
            raise ValidationError("Un article porte déjà ce titre.", code="doublon")
        return titre                                            # TOUJOURS renvoyer la valeur nettoyée

    def clean(self):                                            # niveau 3 : validation globale (plusieurs champs)
        donnees = super().clean()
        if donnees.get("publie_le") and not donnees.get("contenu"):
            self.add_error("contenu", "Un article planifié doit avoir un contenu.")   # erreur rattachée à un champ
        return donnees

    def save(self, commit=True):
        article = super().save(commit=False)                    # instance non enregistrée : on complète, puis on sauvegarde
        article.auteur = self.auteur
        if commit:
            article.save()
            self.save_m2m()                                     # nécessaire avec commit=False pour les relations M2M
        return article
```

**Points clés.** `clean_<champ>()` s'exécute **après** la validation du champ et ne voit que les champs **déjà valides** ; `clean()` voit `cleaned_data` **partiel** (un champ invalide en est absent : utilisez `.get()`). Pour un `ModelForm`, la validation du **modèle** (`Model.full_clean()` : contraintes d'unicité, `clean()` du modèle) s'exécute en `_post_clean()`. Avec `save(commit=False)`, pensez à `save_m2m()`.

### Options de `ModelForm.Meta`

| Option | Rôle |
| --- | --- |
| `model` | Modèle lié |
| `fields` / `exclude` | Champs inclus / exclus. **Préférez `fields`** ; `"__all__"` et `exclude` exposent les futurs champs (mass assignment) |
| `widgets`, `labels`, `help_texts`, `error_messages` | Personnalisation par champ |
| `field_classes` | Classe de champ de formulaire à utiliser (`{"slug": MonSlugField}`) |
| `localized_fields` | Champs localisés |
| `formfield_callback` | Fonction qui crée les champs de formulaire à partir des champs du modèle |

### Rendre un formulaire dans un template

```django
<form method="post" enctype="multipart/form-data" novalidate>
    {% csrf_token %}
    {{ form.non_field_errors }}
    {% for champ in form %}
        <div class="champ {% if champ.errors %}champ--erreur{% endif %}">
            {{ champ.label_tag }}
            {{ champ }}                                          {# le widget #}
            {% if champ.help_text %}<small id="{{ champ.id_for_label }}_aide">{{ champ.help_text }}</small>{% endif %}
            {{ champ.errors }}
        </div>
    {% endfor %}
    <button type="submit">Enregistrer</button>
</form>
```

| Attribut d'un `BoundField` | Contenu |
| --- | --- |
| `champ.name`, `champ.label`, `champ.help_text` | Nom, étiquette, aide |
| `champ.value` | Valeur courante (initiale ou saisie) |
| `champ.errors` | Erreurs du champ |
| `champ.id_for_label` | `id` HTML du widget (pour `<label for>`) |
| `champ.field`, `champ.form` | Champ et formulaire d'origine |
| `champ.is_hidden`, `champ.field.required` | Drapeaux |
| `champ.label_tag`, `champ.legend_tag` | Balises `<label>` / `<legend>` |

### Cas particuliers

- **Fichiers** : `Form(request.POST, request.FILES)` et `enctype="multipart/form-data"`. Un champ `FileField` rendu **modifiable** (édition d'un enregistrement existant) conserve l'ancien fichier si aucun nouveau n'est envoyé.
- **Plusieurs formulaires** sur une page : utilisez `prefix="a"` / `prefix="b"` pour éviter les collisions de noms.
- **Soumission AJAX** : renvoyez `form.errors.as_json()` ou `{champ: [str(e) for e in erreurs]}` en `JsonResponse` (statut 400/422).
- **Formulaire non lié** par erreur : `Form(request.POST)` avec un `GET` donne un formulaire non lié → `is_valid()` est `False` sans erreurs affichées. Distinguez `GET`/`POST` explicitement.

## Traiter un formulaire dans une vue

```python
# apps/accueil/views.py
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactForm

def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        send_mail(form.cleaned_data["sujet"], form.cleaned_data["message"], None, ["contact@exemple.fr"])
        messages.success(request, "Message envoyé, merci !")
        return redirect("accueil")               # Post/Redirect/Get : évite le double envoi
    return render(request, "contact.html", {"form": form})
```

```python
# apps/accueil/urls.py (route à ajouter)
urlpatterns += [path("contact/", views.contact, name="contact")]
```

Schéma standard : **GET** → formulaire vide ; **POST invalide** → réaffichage avec erreurs ; **POST valide** → traitement puis **redirection**.

## ModelForm

Un **`ModelForm`** génère ses champs **à partir d'un modèle** (DRY) et sait enregistrer l'objet.

```python
# apps/blog/forms.py
from django import forms
from django.core.exceptions import ValidationError
from .models import Article

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["titre", "slug", "contenu", "categories", "statut"]    # liste EXPLICITE
        widgets = {"contenu": forms.Textarea(attrs={"rows": 12})}
        labels = {"titre": "Titre de l'article"}
        help_texts = {"slug": "Utilisé dans l'URL."}

    def clean_titre(self):
        titre = self.cleaned_data["titre"]
        if Article.objects.filter(titre__iexact=titre).exclude(pk=self.instance.pk).exists():
            raise ValidationError("Ce titre existe déjà.")
        return titre
```

```python
# apps/blog/views.py
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ArticleForm
from .models import Article

def modifier_article(request, pk):
    article = get_object_or_404(Article, pk=pk, auteur=request.user)
    form = ArticleForm(request.POST or None, request.FILES or None, instance=article)   # instance → modification
    if request.method == "POST" and form.is_valid():
        article = form.save(commit=False)
        article.auteur = request.user
        article.save()
        form.save_m2m()                                      # indispensable après commit=False
        return redirect(article)
    return render(request, "blog/formulaire.html", {"form": form})
```

- `form.save()` crée ou met à jour l'instance et les relations `ManyToMany` ; `commit=False` renvoie l'objet **sans l'enregistrer** pour que vous le complétiez (ici l'auteur), d'où l'obligation d'appeler `save_m2m()` ensuite.
- Le `ModelForm` exécute aussi `Model.clean()` et la validation d'unicité du modèle.
- Le filtre `get_object_or_404(…, auteur=request.user)` impose la **propriété** (voir IDOR, section « Sécurité »).

> **N'utilisez jamais `fields = "__all__"` ni `exclude` sur un formulaire public** : un utilisateur pourrait modifier des champs sensibles (`is_staff`, `auteur`…) en ajoutant des paramètres à la requête. C'est la faille de **mass assignment**. Listez explicitement les champs.

## Rendu dans les templates *(à jour)*

```django
<form method="post" enctype="multipart/form-data" novalidate>
    {% csrf_token %}
    {{ form }}                                {# rendu par défaut : un <div> par champ (depuis Django 5.0) #}

    {# Ou champ par champ : #}
    {{ form.non_field_errors }}
    {% for champ in form %}
        <div class="champ">
            {{ champ.as_field_group }}        {# (5.0) label + aide + erreurs + widget #}
        </div>
    {% endfor %}
    <button type="submit">Enregistrer</button>
</form>
```

Personnalisation : **`FORM_RENDERER`**, templates `django/forms/div.html`, attributs de widgets (`attrs={"class": "input"}`). `novalidate` désactive la validation HTML du navigateur pour laisser Django afficher ses messages.

| Paquet | Apport |
| --- | --- |
| **`django-crispy-forms`** + `crispy-bootstrap5` / `crispy-tailwind` | Rendu thématisé : `{{ form\|crispy }}` |
| **`django-widget-tweaks`** | Ajouter classes et attributs **dans le template** : `{% render_field form.titre class="input" %}` |
| **`django-formtools`** | Assistants multi-étapes (*wizard*) |

## Widgets et champs utiles

Widgets : `TextInput`, `Textarea`, `Select`, `SelectMultiple`, `CheckboxSelectMultiple`, `RadioSelect`, `DateInput` (`type="date"`), `FileInput`, `ClearableFileInput`, `HiddenInput`, `PasswordInput`. Champs : `ModelChoiceField`, `ModelMultipleChoiceField`, `DateField`, `DecimalField`, `FileField`, `ImageField`, `JSONField`, `SlugField`, `RegexField`. Un **widget** gère la **présentation HTML** ; le **champ** gère la **validation et la conversion**.

## Jeux de formulaires (*formsets*)

Un **formset** gère **plusieurs formulaires du même type** sur une page (lignes de commande, commentaires éditables).

```python
# apps/blog/views.py
from django.forms import inlineformset_factory
from django.shortcuts import get_object_or_404, render
from .models import Article, Commentaire

CommentaireFormSet = inlineformset_factory(Article, Commentaire, fields=["texte"], extra=2, can_delete=True)

def commentaires(request, pk):
    article = get_object_or_404(Article, pk=pk)
    formset = CommentaireFormSet(request.POST or None, instance=article)
    if request.method == "POST" and formset.is_valid():
        formset.save()
    return render(request, "blog/commentaires.html", {"formset": formset})
```

Le template doit afficher `{{ formset.management_form }}` (champs cachés qui comptent les formulaires ; sans eux, la validation échoue). `inlineformset_factory` lie les formulaires enfants à un objet parent.

## Téléversement de fichiers

```python
# apps/blog/forms.py
from django import forms
from django.core.exceptions import ValidationError
from .models import Document

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ["fichier"]

    def clean_fichier(self):
        f = self.cleaned_data["fichier"]
        if f.size > 5 * 1024 * 1024:
            raise ValidationError("5 Mo maximum.")
        if f.content_type not in {"application/pdf", "image/png", "image/jpeg"}:
            raise ValidationError("Type non autorisé.")
        return f
```

> **`enctype="multipart/form-data"`** est **obligatoire** dans le `<form>`, et la vue doit passer `request.FILES`. Ne vous fiez ni à l'extension ni au `content_type` envoyé par le client (falsifiables) : validez le **contenu réel** (section « Sécurité des fichiers téléversés » et « Sécurité »).

## CSRF

> **Définition — CSRF** (*Cross-Site Request Forgery*). Attaque où un site malveillant fait envoyer par le navigateur d'un utilisateur connecté une requête modifiante vers votre site (le navigateur joint automatiquement les cookies). Parade : un **jeton secret** que seul votre propre formulaire connaît.

`{% csrf_token %}` est **obligatoire** dans tout formulaire `POST` (le `CsrfViewMiddleware` vérifie le jeton ; sinon, erreur 403). Pour **AJAX / HTMX**, envoyez le jeton dans l'en-tête `X-CSRFToken` :

```html
<body hx-headers='{"X-CSRFToken": "{{ csrf_token }}"}'>        <!-- HTMX -->
```

Le fonctionnement détaillé du CSRF (contrôle de `Origin` et `Referer`, réglages `CSRF_*`, décorateurs, requêtes `fetch`) est présenté dans la section « CSRF en détail » du chapitre Sécurité.

## Formulaires et accessibilité

Chaque champ doit avoir un `<label>` ; les erreurs doivent être associées au champ (`aria-describedby`) ; testez la navigation **au clavier**. Django fournit déjà des étiquettes et des messages d'aide structurés ; ne les supprimez pas lors de la personnalisation.

## À retenir

- Un formulaire **décrit, valide, nettoie et affiche** ; `ModelForm` dérive du modèle.
- Validation : `clean_<champ>` (un champ) et `clean` (global). **Liste explicite** de champs.
- Toujours `{% csrf_token %}`, `enctype` pour les fichiers, PRG après succès.

---

# Authentification et autorisation

## Objectifs d'apprentissage

Distinguer **authentification** (qui êtes-vous ?) et **autorisation** (que pouvez-vous faire ?) ; créer un modèle utilisateur personnalisé ; utiliser les vues intégrées (connexion, mots de passe) et l'inscription ; protéger vues et templates (décorateurs, mixins, `LoginRequiredMiddleware`) ; gérer mots de passe, backends personnalisés, connexion sociale/2FA et sessions.

## Le système intégré

`django.contrib.auth` fournit : **utilisateurs**, **groupes**, **permissions**, **sessions**, vues de **connexion / déconnexion / mots de passe**, et un **hachage** sécurisé (PBKDF2 par défaut, **Argon2** recommandé).

| Notion | Définition |
| --- | --- |
| **Authentification** | Vérifier l'identité (identifiant + mot de passe, jeton…) |
| **Autorisation** | Déterminer les actions permises (permissions, groupes, propriété d'objet) |
| **Hachage** | Transformation à sens unique du mot de passe (jamais stocké en clair) |
| **Session** | État serveur lié à un cookie, qui « mémorise » l'utilisateur connecté |

## Architecture : comment fonctionne vraiment l'authentification Django *(ajout)*

L'authentification de Django n'est pas « une fonction de connexion » : c'est un **assemblage de composants** qui coopèrent à chaque requête. Comprendre cet assemblage évite la plupart des erreurs (utilisateur anonyme inattendu, session perdue, permissions « fantômes »).

### Les composants

| Composant | Où ? | Rôle |
| --- | --- | --- |
| Applications `django.contrib.auth`, `django.contrib.contenttypes`, `django.contrib.sessions` | `INSTALLED_APPS` | Modèles (`User`, `Group`, `Permission`, `ContentType`, `Session`), vues, formulaires |
| **Modèle utilisateur** | `AUTH_USER_MODEL` | Qui est connecté (`AbstractUser` ou `AbstractBaseUser`) |
| **Backends** | `AUTHENTICATION_BACKENDS` | Savent **vérifier des identifiants** (`authenticate`), **retrouver un utilisateur** (`get_user`) et répondre aux **permissions** (`has_perm`) |
| **Sessions** | `SESSION_ENGINE` | Mémorisent, côté serveur, *quel utilisateur* correspond au cookie `sessionid` |
| `SessionMiddleware` | `MIDDLEWARE` | Charge/enregistre la session, pose `request.session` |
| `AuthenticationMiddleware` | `MIDDLEWARE` (**après** `SessionMiddleware`) | Pose `request.user` (paresseux) et `request.auser()` |
| `LoginRequiredMiddleware` *(5.1)* | `MIDDLEWARE` (facultatif, **après** `AuthenticationMiddleware`) | Exige la connexion pour toutes les vues sauf celles marquées `@login_not_required` |
| **Fonctions** `authenticate`, `login`, `logout`, `get_user`, `update_session_auth_hash` | `django.contrib.auth` | L'API de bas niveau |
| **Vues et formulaires** | `django.contrib.auth.views`, `django.contrib.auth.forms` | Connexion, déconnexion, mots de passe, prêts à l'emploi |
| **Hacheurs et validateurs** | `PASSWORD_HASHERS`, `AUTH_PASSWORD_VALIDATORS` | Stockage et qualité des mots de passe |
| **Signaux** | `user_logged_in`, `user_logged_out`, `user_login_failed` | Point d'accroche pour journaliser, notifier, limiter |

> **`INSTALLED_APPS` minimal :** `django.contrib.auth` exige `django.contrib.contenttypes` ; la session en base exige `django.contrib.sessions` ; `django.contrib.messages` est nécessaire à l'admin et aux vues qui affichent des messages. Les middlewares correspondants doivent être présents, dans cet ordre : `SessionMiddleware` → `AuthenticationMiddleware`.

### Le parcours complet d'une connexion

```text
1. POST /comptes/login/  (identifiant + mot de passe + jeton CSRF)
2. LoginView → AuthenticationForm.clean() → authenticate(request, username=..., password=...)
3. authenticate() parcourt AUTHENTICATION_BACKENDS dans l'ordre :
      backend.authenticate(request, **identifiants)
         → renvoie un utilisateur  : on s'arrête, et on mémorise le chemin du backend (user.backend)
         → renvoie None            : on essaie le backend suivant
         → lève PermissionDenied   : on s'arrête, connexion refusée
      si aucun backend n'accepte : signal user_login_failed
4. login(request, user) :
      - régénère la clé de session (anti-fixation) — ou vide la session si elle appartenait à un autre utilisateur
      - écrit dans la session : l'identifiant de l'utilisateur (SESSION_KEY), le chemin du backend
        (BACKEND_SESSION_KEY) et un hachage dérivé du mot de passe (HASH_SESSION_KEY)
      - met à jour user.last_login, envoie le signal user_logged_in
      - fait changer le jeton CSRF (rotate_token)
5. Réponse : redirection vers « next » ou LOGIN_REDIRECT_URL + cookie « sessionid »

Requêtes suivantes :
6. SessionMiddleware charge la session depuis le cookie
7. AuthenticationMiddleware : request.user = SimpleLazyObject(get_user(request))
8. get_user() relit SESSION_KEY, demande au backend d'instancier l'utilisateur,
   puis COMPARE HASH_SESSION_KEY au hachage actuel du mot de passe :
   différent (mot de passe changé) → session invalidée → AnonymousUser
```

Deux conséquences à retenir : **changer le mot de passe déconnecte toutes les autres sessions** (le hachage stocké ne correspond plus), et **`request.user` ne coûte rien tant qu'on n'y accède pas** (objet paresseux).

### Les objets de base

| Objet | Description |
| --- | --- |
| `User` (ou votre modèle) | `username`/identifiant, `password` (haché), `is_active`, `is_staff`, `is_superuser`, `last_login`, `date_joined`, `groups`, `user_permissions`… |
| `AnonymousUser` | Objet **sans base de données** pour les visiteurs non connectés : `is_authenticated = False`, `is_anonymous = True`, `has_perm()` à `False` avec les backends standards, `id`/`pk` = `None` |
| `Group` | Ensemble nommé de permissions ; un utilisateur peut appartenir à plusieurs groupes |
| `Permission` | Droit nommé (`add_article`) rattaché à un `ContentType` (un modèle) |
| `ContentType` | Table qui référence chaque modèle installé (`app_label`, `model`) ; sert aux permissions et aux relations génériques |

**`is_authenticated` et `is_active` ne sont pas la même chose.** `is_authenticated` dit « cette personne a prouvé son identité » ; `is_active` dit « ce compte est autorisé à se connecter ». Le `ModelBackend` **refuse** les utilisateurs inactifs : désactiver un compte (`is_active = False`) est la manière recommandée de **suspendre** un utilisateur sans supprimer ses données.

## Modèle utilisateur personnalisé

```python
# apps/comptes/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class Utilisateur(AbstractUser):
    email = models.EmailField("adresse e-mail", unique=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True)

    USERNAME_FIELD = "email"                  # connexion par e-mail
    REQUIRED_FIELDS = ["username"]
```

```python
# settings.py
AUTH_USER_MODEL = "comptes.Utilisateur"
```

Toujours référencer l'utilisateur ainsi :

```python
# Dans le code
from django.contrib.auth import get_user_model
User = get_user_model()

# Dans les modèles
from django.conf import settings
from django.db import models

auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
```

> **`AbstractUser`** (modèle complet à étendre) suffit dans la grande majorité des cas ; **`AbstractBaseUser` + `PermissionsMixin`** donne un contrôle total (champs minimaux, gestionnaire personnalisé). Un **profil** séparé (`OneToOneField`) est une alternative pour des données volumineuses ou facultatives. Pour `USERNAME_FIELD = "email"`, un `UserManager` adapté est parfois nécessaire selon vos besoins.

### Un utilisateur sur mesure : `AbstractBaseUser`, `PermissionsMixin` et gestionnaire

> **À décider avant la première migration.** Changer `AUTH_USER_MODEL` **après** avoir appliqué les migrations de `auth` et de l'admin est très pénible (clés étrangères déjà créées vers l'ancienne table). Faites le choix au tout début du projet, même si le modèle ne contient d'abord rien de plus que `AbstractUser`.

Quand `AbstractUser` ne convient pas (connexion **par e-mail uniquement**, pas de `username`, champs minimaux), on part de `AbstractBaseUser` (qui apporte `password` et `last_login` ainsi que la gestion du mot de passe) et de `PermissionsMixin` (qui apporte `is_superuser`, `groups`, `user_permissions` et les méthodes `has_perm`, `has_module_perms`…).

```python
# apps/comptes/models.py
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.db import models
from django.db.models.functions import Lower
from django.utils import timezone

class UtilisateurManager(BaseUserManager):
    use_in_migrations = True                                   # le gestionnaire est sérialisé dans les migrations

    def _creer(self, email: str, password: str | None, **extra):
        if not email:
            raise ValueError("L'adresse e-mail est obligatoire.")
        utilisateur = self.model(email=self.normalize_email(email), **extra)   # normalise le domaine en minuscules
        utilisateur.set_password(password)                     # hache ; password=None → mot de passe inutilisable
        utilisateur.save(using=self._db)
        return utilisateur

    def create_user(self, email, password=None, **extra):
        extra.setdefault("is_staff", False)
        extra.setdefault("is_superuser", False)
        return self._creer(email, password, **extra)

    def create_superuser(self, email, password=None, **extra):
        extra.setdefault("is_staff", True)
        extra.setdefault("is_superuser", True)
        if not (extra["is_staff"] and extra["is_superuser"]):
            raise ValueError("Un superutilisateur doit avoir is_staff=True et is_superuser=True.")
        return self._creer(email, password, **extra)

class Utilisateur(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField("adresse e-mail", max_length=254, unique=True)   # unique=True exigé pour USERNAME_FIELD
    nom_complet = models.CharField("nom complet", max_length=150, blank=True)
    is_active = models.BooleanField("actif", default=True)     # requis par le ModelBackend et l'admin
    is_staff = models.BooleanField("accès à l'admin", default=False)   # requis par l'admin
    date_inscription = models.DateTimeField(default=timezone.now)

    objects = UtilisateurManager()

    USERNAME_FIELD = "email"                # champ qui sert d'identifiant de connexion (doit être UNIQUE)
    EMAIL_FIELD = "email"                   # champ utilisé par get_email_field_name()
    REQUIRED_FIELDS = ["nom_complet"]       # demandés par createsuperuser (ne PAS y mettre USERNAME_FIELD ni password)

    class Meta:
        verbose_name = "utilisateur"
        constraints = [
            # EN PLUS de unique=True (sensible à la casse sur PostgreSQL) : « A@x.fr » et « a@x.fr » = même compte
            models.UniqueConstraint(Lower("email"), name="unique_email_lower"),
        ]

    def get_full_name(self) -> str:
        return self.nom_complet or self.email

    def get_short_name(self) -> str:
        return self.nom_complet.split(" ")[0] if self.nom_complet else self.email

    def __str__(self) -> str:
        return self.email
```

**Points à respecter.**

| Élément | Règle |
| --- | --- |
| `USERNAME_FIELD` | Nom d'un champ **unique** (`unique=True`, vérifié par `manage.py check`) ; c'est lui que `authenticate(username=...)` reçoit. Une contrainte fonctionnelle (`Lower("email")`) **complète** `unique=True` mais ne le remplace pas |
| `REQUIRED_FIELDS` | Champs demandés par `createsuperuser` en plus de `USERNAME_FIELD` et du mot de passe |
| `is_active` | Doit exister (le `ModelBackend` s'en sert). `AbstractBaseUser.is_active` vaut `True` par défaut ; on le redéfinit ici pour en faire un champ persistant |
| `is_staff` | Indispensable pour l'admin |
| `create_user` / `create_superuser` | Obligatoires pour `createsuperuser` et pour de nombreux paquets tiers (`allauth`, tests) |
| `normalize_email` | Met le **domaine** en minuscules (la partie locale reste telle quelle) |
| Formulaires | `UserCreationForm` et `UserChangeForm` de l'admin sont liés au modèle `User` de Django : **sous-classez-les** avec `Meta.model = Utilisateur` et déclarez-les dans votre `UserAdmin` (voir la section « Interface d'administration ») |
| Références | `get_user_model()` dans le code, `settings.AUTH_USER_MODEL` dans les clés étrangères |

```python
# apps/comptes/forms.py
from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from .models import Utilisateur

class CreationUtilisateurForm(UserCreationForm):
    class Meta:
        model = Utilisateur
        fields = ("email", "nom_complet")

class ModificationUtilisateurForm(UserChangeForm):
    class Meta:
        model = Utilisateur
        fields = ("email", "nom_complet", "is_active", "is_staff", "groups", "user_permissions")
```

## Vues d'authentification intégrées

```python
# config/urls.py
urlpatterns += [path("comptes/", include("django.contrib.auth.urls"))]
# fournit : login/, logout/, password_change/, password_reset/, reset/<uidb64>/<token>/ …
```

```python
# settings.py
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "accueil"
LOGOUT_REDIRECT_URL = "accueil"
```

```django
{# templates/registration/login.html #}
<form method="post">{% csrf_token %}{{ form }}<button>Connexion</button></form>
```

> Depuis Django 5.0, la déconnexion exige une requête **POST** (formulaire avec `{% csrf_token %}`), pas un simple lien : un lien `GET` pourrait déconnecter l'utilisateur à son insu (via une image piégée, par exemple).

### Inscription

```python
# apps/comptes/views.py
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .models import Utilisateur

class InscriptionForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Utilisateur
        fields = ("username", "email")

class Inscription(CreateView):
    form_class = InscriptionForm
    template_name = "registration/inscription.html"
    success_url = reverse_lazy("login")
```

`UserCreationForm` valide les mots de passe avec les validateurs configurés et hache le mot de passe. Django ne fournit pas de vue d'inscription prête à l'emploi (ni vérification d'e-mail) : voir `django-allauth` (12.7).

### `LoginView` et `LogoutView` : attributs et fonctionnement

`LoginView` (module `django.contrib.auth.views`) affiche un `AuthenticationForm`, authentifie, appelle `login()` et redirige. Elle se configure comme une vue générique :

| Attribut | Valeur par défaut | Rôle |
| --- | --- | --- |
| `template_name` | `registration/login.html` | Template du formulaire |
| `authentication_form` | `AuthenticationForm` | Formulaire utilisé (à remplacer pour changer la validation ou ajouter un CAPTCHA) |
| `redirect_authenticated_user` | `False` | `True` : un utilisateur déjà connecté est redirigé au lieu de revoir le formulaire (**attention** : à n'activer que si `LOGIN_REDIRECT_URL` ne renvoie pas vers la page de connexion, sous peine de boucle) |
| `next_page` | `None` | Redirection après succès (sinon : paramètre `next`, puis `LOGIN_REDIRECT_URL`) |
| `redirect_field_name` | `"next"` | Nom du paramètre qui porte l'URL de retour |
| `success_url_allowed_hosts` | `set()` | Hôtes **supplémentaires** autorisés pour la redirection (l'hôte courant l'est toujours) |
| `extra_context` | `None` | Contexte additionnel |

Le contexte du template contient `form`, `next` (URL de retour) et `site`/`site_name`. La redirection finale est **vérifiée** : une valeur `next` pointant vers un autre domaine est ignorée (protection contre la **redirection ouverte**).

```python
# apps/comptes/urls.py : surcharger les vues intégrées plutôt que tout réécrire
from django.contrib.auth import views as auth_views
from django.urls import include, path

from .forms import ConnexionForm

app_name = "comptes"

urlpatterns = [
    path("connexion/", auth_views.LoginView.as_view(
        template_name="comptes/connexion.html",
        authentication_form=ConnexionForm,
        redirect_authenticated_user=True,
    ), name="connexion"),
    path("deconnexion/", auth_views.LogoutView.as_view(next_page="accueil"), name="deconnexion"),
    # … autres routes (inscription, mot de passe) ci-dessous
]
```

```python
# apps/comptes/forms.py
from django import forms
from django.contrib.auth.forms import AuthenticationForm

class ConnexionForm(AuthenticationForm):
    username = forms.EmailField(label="Adresse e-mail", widget=forms.EmailInput(attrs={"autocomplete": "email"}))

    error_messages = {
        "invalid_login": "Identifiants incorrects.",           # message volontairement identique pour tous les cas
        "inactive": "Identifiants incorrects.",                # n'indique pas qu'un compte existe mais est inactif
    }

    def confirm_login_allowed(self, user):                     # appelé après une authentification réussie
        super().confirm_login_allowed(user)                    # lève ValidationError si user.is_active est faux
        if not user.email_verifie:                             # exemple de règle supplémentaire (champ à ajouter au modèle)
            raise forms.ValidationError("Identifiants incorrects.", code="invalid_login")
```

`LogoutView` accepte **uniquement `POST`** (depuis Django 5.0) : `{% csrf_token %}` obligatoire. Attributs : `next_page`, `template_name` (`registration/logged_out.html`, utilisé si aucune redirection n'est configurée), `redirect_field_name`, `success_url_allowed_hosts`. Elle appelle `logout(request)`, qui **vide la session** (données comprises) et envoie `user_logged_out`.

```django
{# Bouton de déconnexion : un formulaire POST, jamais un lien #}
<form method="post" action="{% url 'comptes:deconnexion' %}">
    {% csrf_token %}
    <button type="submit">Se déconnecter</button>
</form>
```

### Connexion et déconnexion programmatiques

On y recourt pour une connexion **personnalisée** (double authentification, jeton à usage unique, connexion automatique après inscription ou après confirmation d'e-mail).

```python
# apps/comptes/views.py
from django.contrib.auth import authenticate, login, logout
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.cache import never_cache

@sensitive_post_parameters("password")                         # masque le mot de passe dans les rapports d'erreur
@never_cache
@require_http_methods(["GET", "POST"])
def connexion(request: HttpRequest) -> HttpResponse:
    suivant = request.POST.get("next") or request.GET.get("next") or ""
    if request.method == "POST":
        user = authenticate(request, username=request.POST.get("email", ""), password=request.POST.get("password", ""))
        if user is not None:
            login(request, user)                                # backend déduit de user.backend (posé par authenticate)
            if not url_has_allowed_host_and_scheme(suivant, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
                suivant = "accueil"
            return redirect(suivant)
        erreur = "Identifiants incorrects."                     # même message quelle que soit la cause
        return render(request, "comptes/connexion.html", {"erreur": erreur, "next": suivant}, status=200)
    return render(request, "comptes/connexion.html", {"next": suivant})

def deconnexion(request: HttpRequest) -> HttpResponse:
    if request.method != "POST":
        return HttpResponse(status=405)
    logout(request)                                             # vide la session et change la clé
    return redirect("accueil")
```

| Fonction | Signature | Remarques |
| --- | --- | --- |
| `authenticate` | `authenticate(request=None, **credentials)` | Renvoie l'utilisateur (avec l'attribut `.backend`) ou `None`. **Ne connecte pas** |
| `login` | `login(request, user, backend=None)` | Connecte ; `backend` est **obligatoire** si plusieurs backends sont configurés et que l'utilisateur ne vient pas de `authenticate()` |
| `logout` | `logout(request)` | Supprime les données de session ; `request.user` devient `AnonymousUser` |
| `get_user` | `get_user(request)` | Utilisateur de la session ou `AnonymousUser` |
| `aauthenticate`, `alogin`, `alogout`, `aget_user` | idem | Versions **asynchrones** |
| `update_session_auth_hash` | `update_session_auth_hash(request, user)` | À appeler **après un changement de mot de passe** pour garder la session courante active (voir plus bas) |

### Inscription avec confirmation d'e-mail (sans paquet tiers)

Django ne fournit pas de vue d'inscription. Voici un flux complet et sûr : le compte est créé **inactif**, un **jeton signé** est envoyé par e-mail, et le clic active le compte. On réutilise `PasswordResetTokenGenerator`, qui produit des jetons **à durée limitée** (`PASSWORD_RESET_TIMEOUT`) et **invalidés automatiquement** quand l'état de l'utilisateur change.

```python
# apps/comptes/tokens.py
from django.contrib.auth.tokens import PasswordResetTokenGenerator

class JetonActivation(PasswordResetTokenGenerator):
    def _make_hash_value(self, user, timestamp):
        # Le jeton cesse d'être valide dès que is_active change : usage unique de fait
        return f"{user.pk}{user.is_active}{user.email}{timestamp}"

jeton_activation = JetonActivation()
```

```python
# apps/comptes/views.py (suite)
from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode

from .forms import CreationUtilisateurForm
from .tokens import jeton_activation

User = get_user_model()

def inscription(request):
    form = CreationUtilisateurForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        utilisateur = form.save(commit=False)
        utilisateur.is_active = False                            # compte bloqué tant que l'e-mail n'est pas confirmé
        utilisateur.save()
        uid = urlsafe_base64_encode(force_bytes(utilisateur.pk))
        lien = request.build_absolute_uri(reverse("comptes:activation", kwargs={"uidb64": uid, "token": jeton_activation.make_token(utilisateur)}))
        send_mail("Confirmez votre inscription", render_to_string("comptes/email_activation.txt", {"lien": lien, "user": utilisateur}),
                  None, [utilisateur.email])
        return redirect("comptes:inscription-envoyee")           # PRG : page « vérifiez votre boîte mail »
    return render(request, "comptes/inscription.html", {"form": form})

def activation(request, uidb64, token):
    try:
        utilisateur = User.objects.get(pk=force_str(urlsafe_base64_decode(uidb64)))
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        utilisateur = None
    if utilisateur is not None and jeton_activation.check_token(utilisateur, token):
        utilisateur.is_active = True
        utilisateur.save(update_fields=["is_active"])
        login(request, utilisateur, backend="django.contrib.auth.backends.ModelBackend")    # connexion directe
        messages.success(request, "Adresse confirmée. Bienvenue !")
        return redirect("accueil")
    return render(request, "comptes/activation_invalide.html", status=400)
```

```python
# apps/comptes/urls.py (suite)
from django.views.generic import TemplateView
from . import views

urlpatterns += [
    path("inscription/", views.inscription, name="inscription"),
    path("inscription/envoyee/", TemplateView.as_view(template_name="comptes/inscription_envoyee.html"), name="inscription-envoyee"),
    path("activation/<uidb64>/<token>/", views.activation, name="activation"),
]
```

> **Précautions.** (1) Les systèmes anti-courrier indésirable ou les antivirus **ouvrent parfois les liens** des e-mails ; si l'action est sensible, faites afficher une page avec un **bouton `POST` de confirmation** au lieu de modifier l'état sur un simple `GET`. (2) Le message d'erreur ne dit pas *pourquoi* le lien est invalide. (3) Pour éviter l'énumération de comptes à l'inscription, un site sensible répondra toujours « un e-mail vous a été envoyé », que l'adresse existe déjà ou non. (4) `LoginRequiredMiddleware` : exemptez ces vues avec `@login_not_required`.

### Changement de mot de passe (utilisateur connecté)

```python
# apps/comptes/urls.py (suite)
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy

urlpatterns += [
    path("mot-de-passe/changer/", auth_views.PasswordChangeView.as_view(
        template_name="comptes/mdp_changer.html",
        success_url=reverse_lazy("comptes:mdp-change"),
    ), name="mdp-changer"),
    path("mot-de-passe/change/", auth_views.PasswordChangeDoneView.as_view(
        template_name="comptes/mdp_change.html"), name="mdp-change"),
]
```

`PasswordChangeView` utilise `PasswordChangeForm` (ancien mot de passe + deux saisies du nouveau, **validées par `AUTH_PASSWORD_VALIDATORS`**) et appelle `update_session_auth_hash()` : la session **courante** reste ouverte, **toutes les autres sont invalidées**. Si vous changez le mot de passe vous-même dans une vue, faites de même :

```python
from django.contrib.auth import update_session_auth_hash

def changer_mdp(request, nouveau: str):
    request.user.set_password(nouveau)             # hache ; ne sauvegarde PAS
    request.user.save(update_fields=["password"])
    update_session_auth_hash(request, request.user)   # sans cet appel : l'utilisateur est déconnecté à la requête suivante
```

### Réinitialisation du mot de passe (« mot de passe oublié »)

Quatre vues, quatre templates, un jeton :

| Étape | Vue | Template par défaut |
| --- | --- | --- |
| 1. Saisie de l'e-mail | `PasswordResetView` | `registration/password_reset_form.html` |
| 2. « E-mail envoyé » | `PasswordResetDoneView` | `registration/password_reset_done.html` |
| 3. Lien du message : nouveau mot de passe | `PasswordResetConfirmView` (`<uidb64>/<token>/`) | `registration/password_reset_confirm.html` |
| 4. « Mot de passe changé » | `PasswordResetCompleteView` | `registration/password_reset_complete.html` |

Le message est rendu par `registration/password_reset_email.html` (et le sujet par `registration/password_reset_subject.txt`). Variables disponibles dans l'e-mail : `email`, `domain`, `site_name`, `uid`, `user`, `token`, `protocol`.

```python
# apps/comptes/urls.py (suite) : toutes les routes avec leurs paramètres utiles
urlpatterns += [
    path("mot-de-passe/oublie/", auth_views.PasswordResetView.as_view(
        template_name="comptes/mdp_oublie.html",
        email_template_name="comptes/email_reinit.txt",          # corps texte
        html_email_template_name="comptes/email_reinit.html",    # corps HTML (facultatif)
        subject_template_name="comptes/email_reinit_sujet.txt",
        from_email="no-reply@exemple.fr",
        success_url=reverse_lazy("comptes:mdp-oublie-envoye"),
    ), name="mdp-oublie"),
    path("mot-de-passe/oublie/envoye/", auth_views.PasswordResetDoneView.as_view(
        template_name="comptes/mdp_oublie_envoye.html"), name="mdp-oublie-envoye"),
    path("mot-de-passe/reinitialiser/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(
        template_name="comptes/mdp_reinit.html",
        success_url=reverse_lazy("comptes:mdp-reinit-termine"),
    ), name="mdp-reinit"),
    path("mot-de-passe/reinitialiser/termine/", auth_views.PasswordResetCompleteView.as_view(
        template_name="comptes/mdp_reinit_termine.html"), name="mdp-reinit-termine"),
]
```

```django
{# templates/comptes/email_reinit.txt : le lien doit pointer vers la route « mdp-reinit » #}
Bonjour {{ user.get_full_name }},

Pour choisir un nouveau mot de passe : {{ protocol }}://{{ domain }}{% url 'comptes:mdp-reinit' uidb64=uid token=token %}

Ce lien expire dans quelques jours. Si vous n'êtes pas à l'origine de cette demande, ignorez ce message.
```

| Attribut (`PasswordResetView`) | Rôle |
| --- | --- |
| `email_template_name`, `html_email_template_name`, `subject_template_name` | Gabarits de l'e-mail |
| `from_email` | Expéditeur (sinon `DEFAULT_FROM_EMAIL`) |
| `extra_email_context` | Variables supplémentaires pour l'e-mail |
| `token_generator` | Générateur de jeton (par défaut `default_token_generator`) |
| `success_url` | Destination après envoi (`password_reset_done` par défaut) |
| `form_class` | `PasswordResetForm` par défaut |

**Mécanique de sécurité à connaître.**

- Le jeton dérive de la **clé secrète**, de l'identifiant, du **mot de passe haché**, de `last_login` et d'un horodatage : **il devient invalide dès qu'on change le mot de passe ou qu'on se connecte**. Il expire après **`PASSWORD_RESET_TIMEOUT`** secondes (3 jours par défaut ; réduisez-le : 1 à 2 heures suffisent souvent).
- `PasswordResetConfirmView` **remplace le jeton de l'URL par une valeur stockée en session** (redirection vers `set-password`) : le jeton n'est ainsi pas conservé dans l'URL, ni envoyé dans l'en-tête `Referer` à des ressources tierces.
- Django **n'envoie le message qu'aux comptes actifs ayant un mot de passe utilisable**, mais **répond de la même façon** que l'adresse existe ou non : pas d'énumération de comptes. N'ajoutez pas de message « adresse inconnue ».
- Il faut un **backend d'e-mail** configuré (`EMAIL_BACKEND` ou `MAILERS`) et `DEFAULT_FROM_EMAIL`. En développement : `django.core.mail.backends.console.EmailBackend`.
- Les liens de l'e-mail utilisent `request.get_host()` / `Site` : vérifiez `ALLOWED_HOSTS` et `SECURE_PROXY_SSL_HEADER` pour que le protocole affiché soit bien `https`.
- Pensez à **limiter le débit** de la demande de réinitialisation (e-mail bombing) — voir « Limitation de débit et protection des comptes ».

## Contrôle d'accès

```python
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpResponse
from django.views import View

# Fonctions
@login_required
@permission_required("blog.add_article", raise_exception=True)
def vue_fonction(request):
    return HttpResponse("Accès autorisé")

# Classes
class VueClasse(LoginRequiredMixin, PermissionRequiredMixin, View):
    permission_required = "blog.change_article"

    def get(self, request):
        return HttpResponse("Accès autorisé")

# Dans le code
def verifier(request):
    est_connecte = request.user.is_authenticated
    peut_creer = request.user.has_perm("blog.add_article")
    est_redacteur = request.user.groups.filter(name="Rédacteurs").exists()
    return HttpResponse(f"connecté : {est_connecte} ; peut créer : {peut_creer} ; rédacteur : {est_redacteur}")
```

```django
{% if perms.blog.add_article %}<a href="{% url 'blog:creer' %}">Nouvel article</a>{% endif %}
{% if user.is_authenticated %}Bonjour {{ user.username }}{% endif %}
```

`@permission_required(..., raise_exception=True)` renvoie un **403** au lieu de rediriger vers la connexion (utile quand l'utilisateur est déjà connecté mais non autorisé). Un **superutilisateur** passe tous les contrôles.

### Authentification obligatoire par défaut *(5.1, ajout)*

```python
# settings.py
MIDDLEWARE += ["django.contrib.auth.middleware.LoginRequiredMiddleware"]    # toutes les vues exigent la connexion

# apps/accueil/views.py
from django.contrib.auth.decorators import login_not_required
from django.http import HttpResponse

@login_not_required
def page_publique(request):
    return HttpResponse("Page accessible sans connexion")
```

C'est une approche « **fermé par défaut** » : on ne risque plus d'oublier de protéger une vue ; on **ouvre** explicitement les pages publiques.

### Permissions d'objet

Les permissions natives sont **par modèle** (« peut modifier les articles »). Pour des permissions **par objet** (« seul l'auteur peut modifier *cet* article ») : `UserPassesTestMixin`, un filtre sur le QuerySet (`auteur=request.user`), ou **`django-guardian`** / **`django-rules`**.

## Permissions, groupes et `ContentType` en détail *(ajout)*

### Le modèle de données

```text
ContentType (app_label, model)  ←──  Permission (name, content_type, codename)  ←──M2M──→  Group (name)
                                                          ↑                                      ↑
                                                          └───────────M2M (user_permissions)─────┤
                                                                                                 │
                                                                      Utilisateur ──M2M (groups)─┘
```

- Pour **chaque modèle**, Django crée automatiquement **quatre permissions par défaut** : `add_<modèle>`, `change_<modèle>`, `delete_<modèle>`, `view_<modèle>` (au moment de `migrate`, via le signal `post_migrate`).
- Le nom complet d'une permission est **`<app_label>.<codename>`** : `"blog.add_article"`. Depuis Django 6.1, la propriété `Permission.user_perm_str` renvoie directement cette chaîne, prête pour `user.has_perm()`.
- Un utilisateur possède une permission **directement** (`user_permissions`) **ou par un groupe** (`groups`). Un **superutilisateur** (`is_superuser`) les a toutes ; un utilisateur **inactif** n'en a aucune.
- Les permissions natives sont **par modèle**, pas par objet (voir « Permissions d'objet » plus haut et le backend d'exemple ci-dessous).

### Déclarer ses propres permissions

```python
# apps/blog/models.py
class Article(models.Model):
    # …
    class Meta:
        permissions = [
            ("publish_article", "Peut publier un article"),             # (codename, nom lisible)
            ("moderate_comment", "Peut modérer les commentaires"),
        ]
        # default_permissions = ("add", "change", "delete", "view")    # liste des permissions automatiques ; () pour les supprimer
```

Après `makemigrations`/`migrate`, `blog.publish_article` existe. Pour tester un code de permission, on utilise toujours la forme **`app_label.codename`**.

### Interroger les permissions

| Méthode (sur l'utilisateur) | Résultat |
| --- | --- |
| `user.has_perm("blog.add_article")` | `True` si l'utilisateur est actif **et** (superutilisateur **ou** permission directe **ou** via un groupe **ou** accordée par un backend) |
| `user.has_perm("blog.change_article", article)` | Même chose, avec un **objet** (n'a de sens qu'avec un backend qui gère les objets : le `ModelBackend` renvoie toujours `False` dès qu'un objet est fourni) |
| `user.has_perms(["blog.add_article", "blog.change_article"])` | `True` si **toutes** sont accordées |
| `user.has_module_perms("blog")` | `True` s'il a au moins une permission dans l'application (sert à l'admin) |
| `user.get_user_permissions()` | Ensemble des permissions **directes** (`{"blog.add_article"}`) |
| `user.get_group_permissions()` | Ensemble des permissions **héritées des groupes** |
| `user.get_all_permissions()` | Réunion des deux |

> **Cache des permissions.** Les permissions sont **mises en cache sur l'instance de l'utilisateur** après le premier `has_perm`. Si vous ajoutez une permission puis la testez sur **le même objet** `user`, vous obtiendrez l'ancienne réponse. Rechargez l'utilisateur (`user = User.objects.get(pk=user.pk)`) ou récupérez-le à nouveau, notamment dans les **tests**.

```python
# apps/blog/permissions.py : créer le groupe « Rédacteurs » et ses permissions de façon idempotente
from django.contrib.auth.models import Group, Permission

def creer_groupes(sender, **kwargs):
    redacteurs, _ = Group.objects.get_or_create(name="Rédacteurs")
    perms = Permission.objects.filter(
        content_type__app_label="blog",
        codename__in=["add_article", "change_article", "view_article", "publish_article"],
    )
    redacteurs.permissions.set(perms)             # remplace l'ensemble des permissions du groupe
```

```python
# apps/blog/apps.py
from django.apps import AppConfig
from django.db.models.signals import post_migrate

class BlogConfig(AppConfig):
    name = "apps.blog"

    def ready(self):
        from .permissions import creer_groupes
        post_migrate.connect(creer_groupes, sender=self)         # exécuté après chaque migrate, quand les permissions existent
```

> **Pourquoi `post_migrate` et pas une migration de données ?** Les permissions sont créées *après* l'application des migrations. Une migration de données qui chercherait `add_article` peut donc s'exécuter **avant** sa création (surtout sur une base neuve) et échouer. Le signal `post_migrate` garantit que les permissions existent.

```python
# python manage.py shell
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from apps.blog.models import Article

User = get_user_model()
ct = ContentType.objects.get_for_model(Article)                 # ContentType du modèle (mis en cache)
perm = Permission.objects.get(content_type=ct, codename="publish_article")

alice = User.objects.get(email="alice@exemple.fr")
alice.user_permissions.add(perm)                                # permission directe
alice.groups.add(Group.objects.get(name="Rédacteurs"))          # via un groupe
alice = User.objects.get(pk=alice.pk)                           # recharger : le cache de permissions est vidé
print(alice.has_perm("blog.publish_article"))                   # True
print(sorted(alice.get_all_permissions()))
```

### Contrôler l'accès dans les vues : mixins et attributs

Tous les mixins d'accès dérivent de **`AccessMixin`**, qui fournit :

| Attribut / méthode | Rôle |
| --- | --- |
| `login_url` | URL de connexion (sinon `settings.LOGIN_URL`) |
| `redirect_field_name` | Paramètre de retour (`"next"`) |
| `raise_exception` | `True` : lève `PermissionDenied` (**403**) au lieu de rediriger vers la connexion |
| `permission_denied_message` | Message passé à `PermissionDenied` |
| `handle_no_permission()` | Décide quoi faire en cas de refus : redirige les **anonymes** vers la connexion, mais renvoie **403** aux utilisateurs **déjà connectés** (évite la boucle « connexion → refus → connexion ») |

| Mixin | À définir | Test effectué |
| --- | --- | --- |
| `LoginRequiredMixin` | — | `request.user.is_authenticated` |
| `PermissionRequiredMixin` | `permission_required` (chaîne **ou** itérable, **toutes** requises) ; surcharge possible de `get_permission_required()` et `has_permission()` | `request.user.has_perms(...)` |
| `UserPassesTestMixin` | `test_func()` (renvoie un booléen) ; `get_test_func()` | Votre test |

```python
# apps/blog/views.py
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import UpdateView

class PublierArticle(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Article
    fields = ["statut"]
    permission_required = ["blog.change_article", "blog.publish_article"]    # les deux sont exigées
    raise_exception = True                                                   # connecté mais sans droit → 403

    def has_permission(self):
        # Permission du modèle ET propriété de l'objet
        return super().has_permission() and self.get_object().auteur_id == self.request.user.pk
```

**Décorateurs de fonction :** `login_required`, `permission_required("app.perm", raise_exception=True)`, `user_passes_test(lambda u: u.is_staff, login_url=...)`. **Dans un template :** `{% if perms.blog.publish_article %}` ; `perms` est un objet fourni par le processeur de contexte `auth` (`perms.blog` pour « a au moins une permission dans `blog` »).

### Permissions par objet : un backend sans dépendance

Le `ModelBackend` ne gère pas les objets, mais **n'importe quel backend** de `AUTHENTICATION_BACKENDS` peut répondre à `has_perm(user, perm, obj)`. Django interroge les backends **dans l'ordre** et s'arrête au **premier `True`**.

```python
# apps/blog/backends.py
from django.contrib.auth.backends import BaseBackend
from .models import Article

class AuteurBackend(BaseBackend):
    """Accorde change/delete sur un article à son auteur (permissions par objet)."""

    PERMS_AUTEUR = {"blog.change_article", "blog.delete_article"}

    def has_perm(self, user_obj, perm, obj=None):
        if not user_obj.is_active or obj is None:
            return False                                          # sans objet, on laisse les autres backends décider
        return isinstance(obj, Article) and perm in self.PERMS_AUTEUR and obj.auteur_id == user_obj.pk

# settings.py : ajouter APRÈS ModelBackend
AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.ModelBackend",
    "apps.blog.backends.AuteurBackend",
]
```

```python
# Utilisation : user.has_perm("blog.change_article", article)
# Remarque : BaseBackend.authenticate() renvoie None ; ce backend ne sert donc QU'AUX permissions.
```

Pour des règles complexes (rôles, hiérarchies), envisagez **`django-guardian`** (permissions stockées par objet) ou **`django-rules`** (prédicats Python) plutôt qu'un backend maison.

### Bonnes pratiques d'autorisation

- **Refus par défaut** : une vue sans règle explicite ne doit rien révéler (voir `LoginRequiredMiddleware`).
- **Vérifiez côté serveur**, à chaque vue : masquer un bouton dans le template ne protège rien.
- **Filtrez les QuerySets** par propriétaire plutôt que de tester après coup (`Article.objects.filter(auteur=request.user)`) : la ressource d'un autre utilisateur devient alors un **404**, ce qui ne confirme même pas son existence.
- Utilisez des **groupes** pour les rôles (« Rédacteurs », « Modérateurs ») et réservez les permissions directes aux exceptions : c'est plus lisible et auditable.
- **Testez les refus**, pas seulement les accès autorisés (voir la section « Tests »).

## Mots de passe

```python
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.Argon2PasswordHasher",      # pip install argon2-cffi
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",      # conservé pour relire les anciens hachages
]
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 12}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
```

Le premier hacheur de la liste sert aux **nouveaux** mots de passe ; les suivants permettent de vérifier les anciens, qui sont **mis à niveau** automatiquement à la prochaine connexion. Les validateurs refusent les mots de passe trop courts, trop communs, numériques ou proches des informations de l'utilisateur.

### Hachage et validation en détail

**Format stocké.** Le champ `password` contient une chaîne auto-descriptive : `<algorithme>$<paramètres>$<sel>$<empreinte>` (par exemple `pbkdf2_sha256$…$sel$empreinte`). Chaque mot de passe a son **sel** aléatoire, et l'algorithme est lisible dans la valeur : Django peut donc **vérifier d'anciens hachages** et les **mettre à niveau** quand l'utilisateur se reconnecte (le premier hacheur de `PASSWORD_HASHERS` est celui des nouveaux mots de passe ; si les paramètres de l'algorithme ont évolué, le hachage est recalculé à la connexion suivante).

| Hacheur (`django.contrib.auth.hashers`) | Remarque |
| --- | --- |
| `PBKDF2PasswordHasher` (+ `PBKDF2SHA1PasswordHasher`) | **Défaut** ; aucun paquet supplémentaire ; le nombre d'itérations augmente à chaque version de Django (1 500 000 en 6.1) |
| `Argon2PasswordHasher` | **Recommandé** (résistant au matériel spécialisé) ; nécessite `argon2-cffi` |
| `BCryptSHA256PasswordHasher` | Alternative éprouvée ; nécessite `bcrypt` |
| `ScryptPasswordHasher` | Dérivation à mémoire coûteuse (bibliothèque standard Python avec OpenSSL) |

**API de `django.contrib.auth.hashers` et de l'utilisateur :**

| Fonction / méthode | Rôle |
| --- | --- |
| `make_password(password, salt=None, hasher="default")` | Renvoie le hachage encodé (`None` donne un mot de passe **inutilisable**) |
| `check_password(password, encoded, setter=None, preferred="default")` | Vérifie en **temps constant** ; appelle `setter` pour mettre le hachage à niveau |
| `is_password_usable(encoded)` | `False` pour un mot de passe inutilisable |
| `user.set_password(brut)` | Hache **sans sauvegarder** (`user.save()` ensuite) |
| `user.check_password(brut)` | Vérifie (et met à niveau automatiquement si nécessaire) |
| `user.set_unusable_password()` / `user.has_usable_password()` | Pour les comptes **sans mot de passe** (connexion sociale, SSO) : la connexion par mot de passe devient impossible |
| `acheck_password(...)` | Version asynchrone |

```python
# python manage.py shell
from django.contrib.auth.hashers import check_password, make_password

encode = make_password("un-mot-de-passe-solide")
print(encode.split("$")[0])                           # algorithme (ex. 'argon2' ou 'pbkdf2_sha256')
print(check_password("un-mot-de-passe-solide", encode))   # True
print(check_password("autre", encode))                    # False
```

**Mettre à niveau sans interruption.** Pour passer de PBKDF2 à Argon2, **placez Argon2 en premier** dans `PASSWORD_HASHERS` et gardez PBKDF2 derrière : chaque utilisateur est migré à sa prochaine connexion. Pour migrer **tous** les hachages immédiatement (sans connaître les mots de passe), on peut **envelopper** les anciens hachages dans le nouvel algorithme (hacheur personnalisé « enveloppant », voir la documentation officielle *Password management in Django*).

**Anti-attaque par mesure de temps.** Quand l'identifiant n'existe pas, le `ModelBackend` exécute tout de même un hachage « à blanc » pour que le temps de réponse ne révèle pas si le compte existe. Si vous écrivez un backend, **faites de même**.

#### Valider la qualité d'un mot de passe

```python
# settings.py
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
     "OPTIONS": {"user_attributes": ("email", "nom_complet"), "max_similarity": 0.7}},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 12}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},     # liste de mots de passe courants
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
    {"NAME": "apps.comptes.validators.ContientChiffreValidator"},                    # validateur maison
]
```

```python
# apps/comptes/validators.py
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _

class ContientChiffreValidator:
    def validate(self, password, user=None):            # appelé par les formulaires et par validate_password()
        if not any(c.isdigit() for c in password):
            raise ValidationError(_("Le mot de passe doit contenir au moins un chiffre."), code="password_sans_chiffre")

    def get_help_text(self):                           # affiché dans les formulaires (password_validators_help_texts)
        return _("Votre mot de passe doit contenir au moins un chiffre.")
```

Les validateurs s'appliquent **dans les formulaires** (`UserCreationForm`, `SetPasswordForm`, `PasswordChangeForm`…) et dans la commande `changepassword`/`createsuperuser`, **pas** quand vous appelez `set_password()` directement. Dans votre propre code, appelez :

```python
from django.contrib.auth.password_validation import validate_password
validate_password(nouveau, user=utilisateur)             # lève ValidationError (liste de messages) si un validateur refuse
```

Un validateur peut recevoir `user` : c'est ce qui permet à `UserAttributeSimilarityValidator` de refuser un mot de passe proche de l'e-mail ou du nom.

## Backends d'authentification personnalisés

```python
# apps/comptes/backends.py
from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend

User = get_user_model()

class EmailBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            user = User.objects.get(email__iexact=username)
        except User.DoesNotExist:
            return None
        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
```

```python
# settings.py
AUTHENTICATION_BACKENDS = ["apps.comptes.backends.EmailBackend", "django.contrib.auth.backends.ModelBackend"]
```

Django essaie les backends **dans l'ordre** ; le premier qui renvoie un utilisateur l'emporte. Utile pour une connexion par e-mail, LDAP, SSO.

## Backends, signaux et middlewares d'authentification en détail *(ajout)*

### Le contrat d'un backend

Un **backend** est une classe Python (sans héritage obligatoire ; `BaseBackend` simplifie) qui implémente tout ou partie de ces méthodes :

| Méthode | Rôle | Valeur de retour |
| --- | --- | --- |
| `authenticate(self, request, **credentials)` | Vérifie des identifiants. Les **noms** des arguments (`username`/`password`, `token`, `email`…) servent à Django pour savoir **quels backends essayer** | Un utilisateur, ou `None` ; peut lever `PermissionDenied` pour **arrêter** tout le processus |
| `get_user(self, user_id)` | Recharge l'utilisateur depuis la clé stockée en session (appelée **à chaque requête** authentifiée) | Un utilisateur ou `None` |
| `user_can_authenticate(self, user)` *(`ModelBackend`)* | Refuse les utilisateurs inactifs (`is_active`) | `bool` |
| `has_perm`, `has_module_perms`, `get_user_permissions`, `get_group_permissions`, `get_all_permissions` | Gestion des permissions | Voir « Permissions » |
| `aauthenticate`, `aget_user`… | Versions asynchrones *(facultatives)* | — |

Backends fournis : **`ModelBackend`** (par défaut : identifiant + mot de passe contre la base), **`AllowAllUsersModelBackend`** (accepte aussi les comptes inactifs), **`RemoteUserBackend`** (identité fournie par le serveur web : `REMOTE_USER`).

```python
# apps/comptes/backends.py : connexion par e-mail OU par jeton à usage unique
from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.core.exceptions import PermissionDenied

User = get_user_model()

class JetonBackend(ModelBackend):
    def authenticate(self, request, token=None, **kwargs):
        if token is None:                                     # ce n'est pas une connexion par jeton : on passe la main
            return None
        try:
            user = User.objects.get(jeton_connexion=token)    # champ fictif à ajouter au modèle
        except User.DoesNotExist:
            return None
        if not self.user_can_authenticate(user):              # refuse les comptes inactifs
            return None
        if user.est_bloque:
            raise PermissionDenied                            # arrête TOUS les backends : connexion refusée
        return user

# settings.py
AUTHENTICATION_BACKENDS = [
    "apps.comptes.backends.JetonBackend",
    "django.contrib.auth.backends.ModelBackend",              # l'ordre compte : premier qui répond gagne
]
```

**Règles importantes.**

- `authenticate(request, token="abc")` n'essaie que les backends dont la signature **accepte** l'argument `token`.
- Quand plusieurs backends existent, `login(request, user)` doit savoir lequel a authentifié l'utilisateur : soit `user` vient de `authenticate()` (l'attribut `user.backend` est posé), soit vous passez `backend="chemin.du.Backend"`.
- `get_user()` est appelé à chaque requête : gardez-le **léger** (idéalement une seule requête, avec `select_related` si utile).
- **Ne renvoyez jamais** d'utilisateur sans vérifier `is_active` (sauf choix assumé).
- Un backend qui interroge un service externe doit gérer les **délais d'attente** et les pannes (sinon toutes les connexions bloquent).

### Les signaux d'authentification

| Signal | Arguments | Emploi typique |
| --- | --- | --- |
| `user_logged_in` | `sender`, `request`, `user` | Journal d'audit, notification de nouvelle connexion |
| `user_logged_out` | `sender`, `request`, `user` | Nettoyage |
| `user_login_failed` | `sender`, `credentials`, `request` | Comptage des échecs, détection de force brute |

```python
# apps/comptes/signals.py
import logging

from django.contrib.auth.signals import user_logged_in, user_login_failed
from django.dispatch import receiver

journal = logging.getLogger("audit.auth")

@receiver(user_logged_in)
def connexion_reussie(sender, request, user, **kwargs):
    journal.info("connexion ok user=%s ip=%s", user.pk, request.META.get("REMOTE_ADDR"))

@receiver(user_login_failed)
def connexion_echouee(sender, credentials, request=None, **kwargs):
    # `credentials` contient l'identifiant saisi, MAIS le mot de passe est déjà masqué par Django
    journal.warning("échec de connexion identifiant=%s ip=%s",
                    credentials.get("username"), request.META.get("REMOTE_ADDR") if request else "?")
```

Le receveur doit être **importé au démarrage** (dans `AppConfig.ready()`, voir la section « Signaux »). **Ne journalisez jamais** un mot de passe, ni le jeton de session.

### `AuthenticationMiddleware`, `RemoteUserMiddleware`, `LoginRequiredMiddleware`

| Middleware | Rôle | Remarques |
| --- | --- | --- |
| `django.contrib.auth.middleware.AuthenticationMiddleware` | Pose `request.user` (objet paresseux) et `request.auser` (coroutine) à partir de la session | Requiert `SessionMiddleware` placé **avant** |
| `RemoteUserMiddleware` | Authentifie l'utilisateur **d'après `REMOTE_USER`** (ou l'en-tête configuré par `header`) fourni par le serveur web ; à associer à `RemoteUserBackend` | N'est sûr que si **le serveur web est la seule entrée** possible (sinon n'importe qui forge l'en-tête) |
| `PersistentRemoteUserMiddleware` *(5.1)* | Variante qui **garde** l'utilisateur connecté même si l'en-tête disparaît sur des requêtes suivantes (ex. ressources statiques) | |
| `django.contrib.auth.middleware.LoginRequiredMiddleware` *(5.1)* | Redirige vers la connexion toute requête **anonyme**, sauf si la vue est marquée `@login_not_required` | Fonctionne aussi avec les CBV : appliquez `login_not_required` à `dispatch` avec `method_decorator`, ou décorez `MaVue.as_view()` dans l'URLconf |

```python
# settings.py : « fermé par défaut »
MIDDLEWARE = [
    # …
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.auth.middleware.LoginRequiredMiddleware",     # APRÈS AuthenticationMiddleware
    # …
]
LOGIN_URL = "comptes:connexion"                                    # nom de route accepté ; utilisé par le middleware
```

Le middleware lit `LOGIN_URL` et `redirect_field_name` (`"next"`). Il **n'interfère pas** avec les vues déjà décorées par `login_required` ; la combinaison est cohérente. Vérifiez par un **test** que les routes publiques indispensables (connexion, réinitialisation du mot de passe, pages légales, `robots.txt`, santé de l'application) sont bien accessibles sans connexion.

```python
# apps/accueil/views.py : une CBV publique sous LoginRequiredMiddleware
from django.contrib.auth.decorators import login_not_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView

@method_decorator(login_not_required, name="dispatch")
class MentionsLegales(TemplateView):
    template_name = "accueil/mentions.html"
```

## Connexion sociale, SSO et 2FA *(ajout)*

| Besoin | Paquet |
| --- | --- |
| **Inscription, e-mail vérifié, Google / GitHub / Microsoft, 2FA, passkeys** | **`django-allauth`** (le plus complet) ; mode **headless** pour SPA / API |
| OAuth 2 / OpenID Connect **fournisseur** | **`django-oauth-toolkit`** |
| Connexion sociale (alternative) | **`social-auth-app-django`** |
| **2FA** (TOTP, codes de secours) | **`django-otp`**, **`django-two-factor-auth`** |
| **SSO d'entreprise** (SAML, OIDC, LDAP) | `mozilla-django-oidc`, `djangosaml2`, `django-auth-ldap` |
| Protection force brute | **`django-axes`** |

```python
# django-allauth (extrait)
INSTALLED_APPS += ["django.contrib.sites", "allauth", "allauth.account", "allauth.socialaccount",
                   "allauth.socialaccount.providers.google"]
MIDDLEWARE += ["allauth.account.middleware.AccountMiddleware"]
AUTHENTICATION_BACKENDS += ["allauth.account.auth_backends.AuthenticationBackend"]
ACCOUNT_LOGIN_METHODS = {"email"}
ACCOUNT_SIGNUP_FIELDS = ["email*", "password1*", "password2*"]
ACCOUNT_EMAIL_VERIFICATION = "mandatory"
```

## Sessions

```python
SESSION_ENGINE = "django.contrib.sessions.backends.cached_db"   # db | cache | cached_db | file | signed_cookies
SESSION_COOKIE_AGE = 60 * 60 * 24 * 14
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_SAMESITE = "Lax"
SESSION_EXPIRE_AT_BROWSER_CLOSE = False
```

```python
# apps/blog/views.py
from django.http import JsonResponse

def ajouter_au_panier(request):
    request.session["panier"] = {"1": 2}                # écriture (sérialisable en JSON)
    return JsonResponse(request.session["panier"])      # lecture

def vider_session(request):
    request.session.flush()                             # vider + régénérer la clé
    return JsonResponse({})
```

| Moteur | Principe | Remarque |
| --- | --- | --- |
| `db` | Table de base de données | Simple, fiable |
| `cache` | Cache (Redis) | Rapide ; données perdues si le cache est vidé |
| `cached_db` | Cache + base | Bon compromis |
| `signed_cookies` | Données dans le cookie signé | Pas de stockage serveur ; lisibles par le client |

Cookie de session : **`HttpOnly`** (illisible par JavaScript), **`Secure`** (HTTPS uniquement), **`SameSite`** (limite l'envoi inter-sites, aide contre le CSRF). Django **régénère la clé de session à la connexion** (anti-fixation).

## Sessions en détail *(ajout)*

> **Définition.** Une **session** associe, côté serveur, un **dictionnaire de données** à un **identifiant aléatoire** transmis au navigateur dans un cookie (`sessionid`). Le serveur est la source de vérité : le client ne détient que la clé (sauf avec `signed_cookies`).

### Réglages

| Réglage | Défaut | Rôle |
| --- | --- | --- |
| `SESSION_ENGINE` | `...backends.db` | Moteur de stockage : `db`, `cache`, `cached_db`, `file`, `signed_cookies` |
| `SESSION_COOKIE_NAME` | `"sessionid"` | Nom du cookie |
| `SESSION_COOKIE_AGE` | `1209600` (2 semaines) | Durée de vie en secondes |
| `SESSION_COOKIE_SECURE` | `False` | `True` en production : HTTPS uniquement |
| `SESSION_COOKIE_HTTPONLY` | `True` | Cookie illisible par JavaScript |
| `SESSION_COOKIE_SAMESITE` | `"Lax"` | Restriction inter-sites (`"Strict"`, `"Lax"`, `"None"` ou `False`) |
| `SESSION_COOKIE_DOMAIN`, `SESSION_COOKIE_PATH` | `None`, `"/"` | Portée du cookie |
| `SESSION_EXPIRE_AT_BROWSER_CLOSE` | `False` | `True` : cookie de session de navigateur (sans date d'expiration) |
| `SESSION_SAVE_EVERY_REQUEST` | `False` | `True` : sauvegarde et **prolonge** la session à chaque requête (expiration « glissante ») |
| `SESSION_SERIALIZER` | `JSONSerializer` | Les données doivent être **sérialisables en JSON** (`str`, nombres, listes, dictionnaires à clés `str`) |
| `SESSION_CACHE_ALIAS`, `SESSION_FILE_PATH` | `"default"`, `None` | Réglages des moteurs `cache` et `file` |

### L'API de `request.session`

| Opération | Effet |
| --- | --- |
| `s["clé"]`, `s["clé"] = valeur`, `del s["clé"]`, `"clé" in s` | Lecture, écriture, suppression, test |
| `s.get(clé, défaut)`, `s.pop(clé, défaut)`, `s.setdefault(clé, valeur)` | Comme un dictionnaire |
| `s.keys()`, `s.items()`, `s.values()` | Itération |
| `s.clear()` | Vide les données (conserve la **clé**) |
| `s.flush()` | Vide les données **et** supprime la session (nouvelle clé au prochain accès) ; utilisé par `logout()` |
| `s.cycle_key()` | Génère une **nouvelle clé** en conservant les données (anti-fixation) ; `login()` l'appelle |
| `s.set_expiry(valeur)` | `int` = secondes d'inactivité ; `0` = jusqu'à la fermeture du navigateur ; `datetime`/`timedelta` = date précise ; `None` = valeur globale |
| `s.get_expiry_age()`, `s.get_expiry_date()`, `s.get_expire_at_browser_close()` | Informations sur l'expiration |
| `s.session_key` | Clé (`None` tant que la session n'est pas sauvegardée) |
| `s.modified`, `s.accessed` | Indicateurs (utilisés pour décider de sauvegarder et d'ajouter `Vary: Cookie`) |
| `s.clear_expired()` | Nettoie les sessions expirées (méthode de classe ; en pratique : `manage.py clearsessions`) |

> **Piège : la modification d'un objet imbriqué n'est pas détectée.** `request.session["panier"]["1"] = 2` modifie un dictionnaire *contenu* dans la session ; Django ne voit pas le changement et **ne sauvegarde pas**. Réaffectez (`request.session["panier"] = panier`) ou forcez : `request.session.modified = True`.

```python
# apps/boutique/panier.py : un panier en session
from decimal import Decimal

CLE = "panier"

def ajouter(request, produit_id: int, quantite: int = 1) -> None:
    panier = request.session.get(CLE, {})
    cle = str(produit_id)                                  # JSON : les clés d'un dictionnaire sont des chaînes
    panier[cle] = panier.get(cle, 0) + quantite
    request.session[CLE] = panier                          # ré-affectation → session marquée « modifiée »

def total(request, prix_par_produit: dict[int, Decimal]) -> Decimal:
    panier = request.session.get(CLE, {})
    return sum((prix_par_produit[int(i)] * q for i, q in panier.items()), Decimal("0"))
    # NB : stockez des identifiants et des quantités, jamais des objets ni des prix (Decimal n'est pas sérialisable en JSON)
```

### Choisir un moteur

| Moteur | Avantages | Limites |
| --- | --- | --- |
| `db` | Simple, durable ; requiert `django.contrib.sessions` | Une requête par page ; purge via `clearsessions` |
| `cache` | Très rapide | Données **perdues** si le cache est vidé ou redémarré |
| `cached_db` | Lecture rapide + durabilité | Écriture double |
| `file` | Sans base | Peu adapté à plusieurs serveurs |
| `signed_cookies` | Aucun stockage serveur | Contenu **lisible** par le client ; taille limitée (~4 Ko) ; **impossible de révoquer** une session côté serveur ; risque de **rejeu** |

### Invalider les sessions d'un utilisateur

```python
# apps/comptes/services.py : déconnecter un utilisateur de TOUS ses appareils (moteurs db / cached_db)
from django.contrib.auth import SESSION_KEY
from django.contrib.sessions.models import Session
from django.utils import timezone

def deconnecter_partout(user) -> int:
    supprimees = 0
    for session in Session.objects.filter(expire_date__gte=timezone.now()).iterator():
        if session.get_decoded().get(SESSION_KEY) == str(user.pk):      # SESSION_KEY est stocké sous forme de chaîne
            session.delete()
            supprimees += 1
    return supprimees                                                    # coûteux : parcourt toutes les sessions actives
```

Plus simple et gratuit : **changer le mot de passe** (ou, pour un compte compromis, `user.set_unusable_password()`) rend invalides les sessions existantes, car le hachage mémorisé ne correspond plus. Rotation de `SECRET_KEY` : les sessions restent lisibles tant que l'ancienne clé figure dans `SECRET_KEY_FALLBACKS`.

## Sécurité de l'authentification : synthèse *(ajout)*

| Menace | Mesure | Où |
| --- | --- | --- |
| Vol de la base de données | Hachage lent et salé (**Argon2**) ; validateurs ; ne jamais stocker de mot de passe en clair | `PASSWORD_HASHERS`, `AUTH_PASSWORD_VALIDATORS` |
| Force brute / bourrage d'identifiants | Limitation par IP **et** par compte (`django-axes`, `django-ratelimit`), 2FA, détection via `user_login_failed` | Section « Sécurité » |
| Énumération de comptes | Messages identiques (connexion, réinitialisation, inscription) ; temps de réponse constant | Formulaires, `ModelBackend` |
| Fixation de session | `login()` régénère la clé de session | Automatique |
| Vol du cookie de session | `HttpOnly`, `Secure`, HTTPS + HSTS, durée de vie raisonnable | `SESSION_COOKIE_*` |
| CSRF | Jeton + `SameSite` ; **déconnexion en `POST`** | `CsrfViewMiddleware` |
| Redirection ouverte (`?next=`) | `url_has_allowed_host_and_scheme()` (déjà fait par les vues intégrées) | Vues maison |
| Jeton de réinitialisation divulgué | Courte durée (`PASSWORD_RESET_TIMEOUT`), jeton lié à l'état du compte, remplacement par une valeur de session | `PasswordResetConfirmView` |
| Compte suspendu qui reste connecté | `is_active = False` : le `ModelBackend` renvoie `None` dans `get_user()` → déconnexion à la requête suivante | Automatique |
| Escalade de privilèges | Listes de champs **explicites** dans les formulaires ; jamais `is_staff`/`is_superuser` modifiables par l'utilisateur | `ModelForm.Meta.fields` |
| Accès à l'admin | URL non standard (optionnel), 2FA, `is_staff` accordé avec parcimonie | Section « Interface d'administration » |

**Version asynchrone.** Dans une vue `async def`, `request.user` n'est **pas** utilisable (il déclenche une requête SQL synchrone) : utilisez `user = await request.auser()`, ou `aauthenticate`, `alogin`, `alogout`, `aget_user`.

## Bonnes pratiques

- **Modèle personnalisé dès le début**, **Argon2**, validateurs de mots de passe, **2FA** pour le personnel.
- **Limitation des tentatives** (`django-axes`), messages d'erreur **identiques** (anti-énumération des comptes).
- **Ne stockez pas** de mots de passe en clair, ne les journalisez jamais.
- Testez les accès (`self.client.force_login(user)`), y compris les **cas refusés**.

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| Lien `GET` pour se déconnecter | Formulaire `POST` |
| Vérifier la connexion dans le template seulement | Protéger la **vue** ; le template ne sécurise rien |
| Oublier le contrôle de propriété | Filtrer par `request.user` |
| `User` importé directement | `get_user_model()` / `settings.AUTH_USER_MODEL` |

## À retenir

- Authentification ≠ autorisation ; **modèle personnalisé** dès le départ ; **Argon2** et validateurs.
- Décorateurs/mixins pour les vues ; `LoginRequiredMiddleware` pour « fermé par défaut » ; permissions d'objet à la main ou avec guardian/rules.
- `django-allauth` pour l'inscription complète, le social et la 2FA.

- L'authentification repose sur des **backends** (`authenticate`, `get_user`, `has_perm`), des **sessions** et `AuthenticationMiddleware` ; `login()` régénère la clé de session, `logout()` la vide, `update_session_auth_hash()` préserve la session courante après un changement de mot de passe.
- Définissez un **modèle utilisateur personnalisé dès le début** (`AbstractBaseUser` + `PermissionsMixin` + gestionnaire) ; `is_active = False` suspend un compte sans supprimer ses données.
- Les permissions sont de la forme `app_label.codename`, **mises en cache** sur l'instance utilisateur ; les permissions **par objet** exigent un backend dédié ; testez les **refus** autant que les accès.

---

# Messages, sessions et cache

## Objectifs d'apprentissage

Utiliser le framework de **messages** (notifications éphémères) ; comprendre les **niveaux de cache** de Django (site, vue, fragment, bas niveau, en-têtes HTTP) ; configurer un backend (Redis) ; maîtriser l'invalidation et les clés de cache ; reconnaître les risques d'un cache mal conçu. (Les sessions sont détaillées en 12.8.)

## Framework de messages

> **Définition.** Le framework de **messages** stocke des notifications **à usage unique** (« Article enregistré ») pour les afficher à la **prochaine** page vue par l'utilisateur, typiquement après une redirection (PRG).

```python
# apps/blog/views.py
from django.contrib import messages
from django.shortcuts import redirect

def enregistrer(request):
    messages.success(request, "Article enregistré.")
    messages.error(request, "Une erreur est survenue.")
    messages.add_message(request, messages.WARNING, "Attention.", extra_tags="important")
    # niveaux : DEBUG, INFO, SUCCESS, WARNING, ERROR
    return redirect("blog:liste")
```

```django
{% if messages %}
<ul class="messages">
{% for message in messages %}<li class="{{ message.tags }}" role="alert">{{ message }}</li>{% endfor %}
</ul>
{% endif %}
```

```python
# settings.py
from django.contrib.messages import constants as niveaux_messages

MESSAGE_STORAGE = "django.contrib.messages.storage.fallback.FallbackStorage"   # cookie puis session
MESSAGE_TAGS = {niveaux_messages.ERROR: "danger"}                                  # compatibilité Bootstrap
```

- Les messages sont **consommés à l'itération** : une fois affichés, ils disparaissent.
- `FallbackStorage` essaie d'abord le **cookie**, puis la **session** si le message est trop volumineux.
- `message.tags` fournit une classe CSS (`success`, `error`, `warning`, `info`, plus vos `extra_tags`) ; `MESSAGE_TAGS` permet d'ajuster le vocabulaire (Bootstrap attend `danger`).
- Dans une vue de classe : `SuccessMessageMixin` (`success_message = "Créé !"`). Avec **HTMX / AJAX** : renvoyez les messages dans un fragment ou via un en-tête `HX-Trigger`.

## Cache : vue d'ensemble

> **Définition.** Un **cache** mémorise le résultat d'un calcul coûteux pour le réutiliser. Il échange de la **fraîcheur** contre de la **vitesse**. La difficulté centrale : savoir **quand l'invalider**.

| Niveau | Outil | Granularité |
| --- | --- | --- |
| **Site entier** | Middlewares `UpdateCacheMiddleware` / `FetchFromCacheMiddleware` | Toutes les pages publiques |
| **Vue** | `@cache_page(60 * 15)` | Une réponse HTTP complète |
| **Fragment de template** | `{% cache 500 sidebar request.user.id %}…{% endcache %}` | Un bloc de page |
| **Bas niveau** | `cache.get/set/get_or_set/delete/incr` | Une valeur arbitraire |
| **En-têtes HTTP** | `@cache_control`, `@etag`, `@last_modified`, `@condition` | Cache du navigateur / CDN |

```python
# python manage.py shell
from django.core.cache import cache

def calculer_stats():
    print("calcul en cours...")
    return {"articles": 42}

cache.set("stats", {"articles": 42}, timeout=300)
print(cache.get("stats", default=None))                   # {'articles': 42}
print(cache.get_or_set("stats", calculer_stats, 300))     # valeur déjà en cache : calculer_stats n'est pas appelée
cache.set("visites", 0)
print(cache.incr("visites"))                              # 1
cache.delete_many(["stats", "visites"])
```

```python
# apps/accueil/views.py
from django.http import HttpResponse
from django.views.decorators.cache import cache_page

@cache_page(60 * 15, key_prefix="accueil")
def accueil(request):
    return HttpResponse("Accueil")
```

```django
{% load cache %}
{% cache 600 liste_articles page_obj.number %}{% for a in articles %}…{% endfor %}{% endcache %}
```

- `timeout` : durée de vie en secondes (`None` = sans expiration, `0` = ne pas mettre en cache).
- `get_or_set` évite le motif « lire, tester, calculer, écrire ».
- Dans `{% cache %}`, les arguments suivants la durée et le nom forment la **clé de variation** (ici le numéro de page).

## Backends

| Backend | Usage |
| --- | --- |
| **`RedisCache`** (intégré) | Production (partagé entre processus) ; nécessite le paquet `redis` (`django-redis` pour des fonctions avancées) |
| `MemcachedCache` / `PyMemcacheCache` | Alternative |
| `DatabaseCache` | Si pas de Redis |
| `LocMemCache` | Développement / tests (**par processus**, non partagé) |
| `FileBasedCache`, `DummyCache` | Spécifiques (`DummyCache` ne cache rien : utile pour désactiver) |

> **Invalidation — règles pratiques.** Donnez toujours une **durée de vie** ; incluez dans la **clé** tout ce qui fait varier le contenu (utilisateur, langue, page) ; ne mettez pas en cache de données **personnelles** dans une clé partagée (fuite entre utilisateurs) ; invalidez explicitement (`cache.delete`) lors des modifications importantes, souvent via `transaction.on_commit`.

## À retenir

- Messages = notifications à usage unique, affichées après redirection.
- Cache : choisir le **niveau** adapté, **Redis** en production, clés **variantes**, durée de vie obligatoire.
- Un cache mal clé peut **servir la page d'un utilisateur à un autre** : vérifiez toujours la variation.

---

# Fichiers statiques et médias

## Objectifs d'apprentissage

Distinguer **statiques** et **médias** ; configurer `STATIC_*` / `MEDIA_*` ; servir les statiques en production (WhiteNoise, Nginx, CDN) ; gérer les médias (noms sûrs, stockage cloud avec `django-storages`) ; sécuriser les téléversements ; dépanner les problèmes courants.

## Deux notions distinctes

|  | **Statiques** | **Médias** |
| --- | --- | --- |
| Contenu | CSS, JS, images du **site** | Fichiers **envoyés par les utilisateurs** |
| Source | Dépôt de code | Formulaires, admin |
| Réglages | `STATIC_URL`, `STATIC_ROOT`, `STATICFILES_DIRS` | `MEDIA_URL`, `MEDIA_ROOT` |
| Sécurité | Publics | **À valider** (taille, type, noms) |

## Fichiers statiques

```python
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]           # sources globales
STATIC_ROOT = BASE_DIR / "staticfiles"             # cible de collectstatic (production)
```

```django
{% load static %}
<link rel="stylesheet" href="{% static 'css/site.css' %}">
<img src="{% static 'img/logo.svg' %}" alt="Logo">
```

```bash
python manage.py collectstatic --noinput           # copie tous les statiques vers STATIC_ROOT
```

Les **finders** de `staticfiles` cherchent les fichiers dans `STATICFILES_DIRS` et dans le dossier `static/` de chaque app. `collectstatic` les **rassemble** (y compris ceux de l'admin et des paquets tiers) dans `STATIC_ROOT`, dossier que le serveur web publie. En **développement**, `runserver` sert les statiques automatiquement (si `DEBUG = True`). En **production**, **jamais** par Django lui-même.

### Servir les statiques en production

| Solution | Quand |
| --- | --- |
| **WhiteNoise** | Simple : servi par l'application avec compression et empreintes |
| **Nginx / Caddy** | Serveur web frontal (performances maximales) |
| **CDN** (CloudFront, Cloudflare) + stockage S3 | Trafic important |

```python
MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")
STORAGES = {"staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"}}   # fichiers hachés + compression
```

Le stockage « **Manifest** » ajoute une **empreinte** au nom (`site.3f9a1c.css`) : on peut alors les mettre en cache « pour toujours » côté navigateur, car tout changement produit un nouveau nom (*cache busting*). WhiteNoise doit être placé **juste après** `SecurityMiddleware`.

## Fichiers médias

```python
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"
```

```python
# apps/blog/models.py
import uuid
from pathlib import Path

from django.db import models

# Nom de fichier sûr et unique
def chemin_avatar(instance, nom):
    return f"avatars/{instance.pk}/{uuid.uuid4().hex}{Path(nom).suffix.lower()}"

class Document(models.Model):
    fichier = models.FileField(upload_to="documents/%Y/%m/")
    image = models.ImageField(upload_to="images/", blank=True)        # nécessite Pillow
    avatar = models.ImageField(upload_to=chemin_avatar, blank=True)
```

```django
<img src="{{ document.image.url }}" alt="">
```

- `upload_to` accepte un chemin (avec `strftime` : `%Y/%m/`) ou une **fonction** qui produit un nom sûr (ne réutilisez pas le nom fourni par l'utilisateur).
- `fichier.url`, `fichier.path`, `fichier.size`, `fichier.name` : attributs d'un `FieldFile`.
- Un `ImageField` stocke seulement le **chemin** ; le fichier vit dans le stockage (`default` de `STORAGES`).

### Stockage dans le cloud : `django-storages`

```python
STORAGES = {
    "default": {"BACKEND": "storages.backends.s3.S3Storage",
                "OPTIONS": {"bucket_name": env("S3_BUCKET"), "region_name": "eu-west-3"}},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
```

Compatible **Amazon S3**, **Cloudflare R2**, **Google Cloud Storage**, **Azure**, **MinIO**… Servez les médias **privés** par **URL signées** (`querystring_auth`), à durée limitée. Avantage du cloud : pas de disque local à sauvegarder, plusieurs instances d'application partagent les mêmes fichiers.

## Sécurité des fichiers téléversés

- Limiter **taille** (`DATA_UPLOAD_MAX_MEMORY_SIZE`, `FILE_UPLOAD_MAX_MEMORY_SIZE`) et **type** (validation du **contenu réel** avec `python-magic` / Pillow, pas seulement l'extension).
- **Renommer** les fichiers (pas de nom fourni par l'utilisateur : risque de traversée de chemin), stocker **hors** de la racine web ou sur un stockage dédié.
- **Ne jamais exécuter** ni servir en `text/html` un fichier utilisateur (risque XSS) ; en-tête `X-Content-Type-Options: nosniff`.
- Fichiers **privés** : vue protégée qui renvoie un `FileResponse` (ou `X-Accel-Redirect` avec Nginx).

## Dépanner

| Symptôme | Cause |
| --- | --- |
| Statiques absents en production | `collectstatic` oublié, `STATIC_ROOT` incorrect, serveur non configuré |
| `ValueError: Missing staticfiles manifest entry` | Fichier absent lors de `collectstatic` avec stockage « Manifest » |
| Médias en 404 en développement | `static(MEDIA_URL, …)` manquant dans `urls.py` |
| Images non traitées | **Pillow** non installé |

## À retenir

- **Statiques** = fichiers du site, collectés et servis par WhiteNoise/Nginx/CDN ; **médias** = fichiers utilisateurs, **à ne jamais faire confiance**.
- Stockage cloud avec `django-storages` ; noms générés ; URL signées pour le privé.

---

# Middleware

## Objectifs d'apprentissage

Comprendre le modèle en « oignon » des middlewares ; connaître les middlewares intégrés ; écrire un middleware (classe, hooks, version sync/async) ; maîtriser l'ordre ; savoir quand **ne pas** en écrire.

## Principe

> **Définition.** Un **middleware** est une couche qui **intercepte** chaque requête **avant** qu'elle atteigne la vue, et chaque réponse **après** la vue. Les middlewares sont empilés comme des couches d'oignon.

```text
Requête  → SecurityMiddleware → Session → Auth → … → VUE
Réponse  ← SecurityMiddleware ← Session ← Auth ← … ←
```

Chaque middleware peut : **modifier la requête**, **court-circuiter** (renvoyer directement une réponse sans appeler la suite), **modifier la réponse**, ou **capter une exception**.

## Middlewares intégrés importants

| Middleware | Rôle |
| --- | --- |
| `SecurityMiddleware` | HTTPS, HSTS, `nosniff`, politique de référent |
| `SessionMiddleware` / `AuthenticationMiddleware` | Sessions, `request.user` |
| `LoginRequiredMiddleware` *(5.1)* | Authentification exigée par défaut |
| `CommonMiddleware` | `APPEND_SLASH`, `www`, longueur d'URL |
| `CsrfViewMiddleware` | Protection CSRF |
| `MessageMiddleware` | Messages |
| `LocaleMiddleware` | Langue selon la requête |
| `XFrameOptionsMiddleware` | Anti-clickjacking |
| **`ContentSecurityPolicyMiddleware`** *(6.0)* | **En-tête CSP** |
| `GZipMiddleware` | Compression |
| `ConditionalGetMiddleware` | ETag, réponses 304 |

## Cycle de vie détaillé et ordre d'exécution *(ajout)*

### Comment Django assemble la pile

Au démarrage, Django lit `MIDDLEWARE` **de bas en haut** : le **dernier** middleware reçoit comme `get_response` le gestionnaire qui appelle la vue ; l'avant-dernier reçoit le dernier ; et ainsi de suite. Le **premier** de la liste est donc la couche la plus **externe** : il voit la requête en premier et la réponse en dernier.

```text
MIDDLEWARE = [A, B, C]

            ┌──────────────────────────────────────────────┐
Requête ──> │ A.__call__  (code « avant »)                 │
            │   ┌────────────────────────────────────────┐ │
            │   │ B.__call__  (code « avant »)           │ │
            │   │   ┌──────────────────────────────────┐ │ │
            │   │   │ C.__call__ (code « avant »)      │ │ │
            │   │   │      résolution de l'URL         │ │ │
            │   │   │   A.process_view → B → C         │ │ │   ← de haut en bas
            │   │   │          VUE                     │ │ │
            │   │   │   (exception) C → B → A          │ │ │   ← process_exception : de bas en haut
            │   │   │   (TemplateResponse) C → B → A   │ │ │   ← process_template_response : de bas en haut
            │   │   │ C.__call__ (code « après »)      │ │ │
            │   │   └──────────────────────────────────┘ │ │
            │   │ B.__call__  (code « après »)           │ │
            │   └────────────────────────────────────────┘ │
            │ A.__call__  (code « après »)                 │
            └──────────────────────────────────────────────┘ ──> Réponse
```

| Phase | Ordre | Remarque |
| --- | --- | --- |
| Code **avant** `get_response` (et `process_request` des middlewares « à l'ancienne ») | **Premier → dernier** (A, B, C) | `request.user` n'existe que si `AuthenticationMiddleware` est déjà passé |
| **Résolution d'URL**, puis `process_view` | **Premier → dernier** | `request.resolver_match` est disponible à partir d'ici |
| **Vue** | — | |
| `process_exception` (si la vue lève une exception) | **Dernier → premier** | S'arrête au premier qui renvoie une réponse |
| `process_template_response` (si la réponse a une méthode `render()`) | **Dernier → premier** | Suivi du **rendu** du template |
| Code **après** `get_response` (et `process_response`) | **Dernier → premier** (C, B, A) | Dernière chance de modifier en-têtes, cookies, contenu |

### Les points d'extension, un par un

| Hook | Signature | Appelé | Valeur de retour |
| --- | --- | --- | --- |
| `__init__` | `(self, get_response)` | **Une seule fois**, au démarrage du serveur | — ; peut lever `MiddlewareNotUsed` pour **se désactiver** (ex. en production) |
| `__call__` | `(self, request)` | À **chaque requête** | Un objet réponse (obligatoire) |
| `process_view` | `(self, request, view_func, view_args, view_kwargs)` | Juste **avant** la vue, après la résolution d'URL | `None` (on continue) **ou** une réponse : les autres `process_view` et la vue sont **sautés**, mais la phase « réponse » de tous les middlewares s'applique quand même |
| `process_exception` | `(self, request, exception)` | Quand la vue **lève une exception** (pas celles des middlewares) | `None` (exception transmise au suivant, puis à la gestion par défaut : 404, 403, 500…) **ou** une réponse |
| `process_template_response` | `(self, request, response)` | Si la réponse possède une méthode `render()` (ex. `TemplateResponse`) | La réponse (modifiée), qui doit **aussi** avoir une méthode `render()` |
| *Style ancien* `process_request` / `process_response` | `(self, request)` / `(self, request, response)` | Via `MiddlewareMixin` | `process_request` : `None` ou une réponse (court-circuit) ; `process_response` : **toujours** une réponse |

**Court-circuiter.** Un middleware qui renvoie une réponse **sans appeler** `get_response` empêche les couches intérieures et la vue de s'exécuter (ex. maintenance, redirection HTTPS, refus par liste d'adresses). Les middlewares **extérieurs** exécutent malgré tout leur code « après » sur cette réponse.

**Les exceptions ne remontent pas jusqu'à vos `try/except`.** Django enveloppe chaque middleware : toute exception levée par la vue (ou par un middleware intérieur) est **convertie en réponse** (404, 403, 400, 500) *avant* d'arriver à l'appelant. Écrire `try: self.get_response(request) except Exception:` dans `__call__` n'attrape donc **pas** les erreurs de la vue ; utilisez **`process_exception`**.

**Réponses en flux.** Une `StreamingHttpResponse` (`response.streaming` est vrai) n'a pas de `.content` : ne tentez pas de la lire dans un middleware (cela la consommerait). Vous pouvez ajouter des en-têtes ou envelopper `streaming_content` (`response.is_async` indique si c'est un itérateur asynchrone).

### Ce qu'un middleware peut faire de `request` et de `response`

| Sur la requête | Sur la réponse |
| --- | --- |
| Ajouter des attributs (`request.id`, `request.locataire`) | Ajouter/modifier des **en-têtes** (`response.headers["X-Truc"] = …`, `patch_vary_headers`) |
| Remplacer `request.urlconf` | Poser des **cookies** (`response.set_cookie(...)`) |
| Lire/modifier `request.META` (rare ; en tête de pile) | Changer le **statut** ou remplacer la réponse entière |
| Court-circuiter (renvoyer une réponse) | Modifier le **contenu** (non streaming) ; **`response.content` doit rester du `bytes`** |
| Poser une variable de contexte (`contextvars`) pour la journalisation | Enregistrer des métriques (durée, statut) |

### Compatibilité de l'ancien style : `MiddlewareMixin`

Les anciens middlewares (avant Django 1.10) définissaient `process_request` et `process_response`. La classe **`django.utils.deprecation.MiddlewareMixin`** les adapte au modèle moderne (et gère le mode synchrone/asynchrone). Elle reste utile pour écrire vite un middleware simple, mais pour un nouveau code, préférez `__call__` : le flux (avant / après) est plus lisible.

### L'ordre recommandé de `MIDDLEWARE`

```python
# config/settings/base.py (ordre de `startproject`, auquel on peut ajouter les entrées marquées *)
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",                  # 1. redirection HTTPS, HSTS, en-têtes de sécurité
    # "whitenoise.middleware.WhiteNoiseMiddleware",                  # * (tiers) juste après SecurityMiddleware
    "django.contrib.sessions.middleware.SessionMiddleware",           # 2. charge la session (cookie → request.session)
    # "corsheaders.middleware.CorsMiddleware",                       # * (tiers) AVANT CommonMiddleware
    "django.middleware.common.CommonMiddleware",                      # 3. APPEND_SLASH, www, User-Agent interdits
    "django.middleware.csrf.CsrfViewMiddleware",                      # 4. contrôle CSRF
    "django.contrib.auth.middleware.AuthenticationMiddleware",        # 5. request.user (APRÈS SessionMiddleware)
    # "django.contrib.auth.middleware.LoginRequiredMiddleware",      # * « fermé par défaut » (APRÈS AuthenticationMiddleware)
    "django.contrib.messages.middleware.MessageMiddleware",           # 6. messages (a besoin de la session)
    "django.middleware.clickjacking.XFrameOptionsMiddleware",         # 7. X-Frame-Options
    # "django.middleware.csp.ContentSecurityPolicyMiddleware",       # * (6.0) en-tête CSP
]
```

**Règles de placement à retenir (documentation officielle) :**

| Middleware | Placez-le… |
| --- | --- |
| `SecurityMiddleware` | **Tout en haut** : les redirections HTTPS doivent précéder tout le reste |
| `SessionMiddleware` | **Avant** tout ce qui lit la session : `AuthenticationMiddleware`, `MessageMiddleware`, `CsrfViewMiddleware` si `CSRF_USE_SESSIONS` est actif |
| `LocaleMiddleware` | Après `SessionMiddleware`, **avant** `CommonMiddleware` |
| `UpdateCacheMiddleware` | **Avant** les middlewares qui modifient `Vary` (`SessionMiddleware`, `GZipMiddleware`, `LocaleMiddleware`) |
| `FetchFromCacheMiddleware` | **Après** ces mêmes middlewares |
| `GZipMiddleware` | Avant tout middleware qui lit ou modifie le **corps** de la réponse |
| `AuthenticationMiddleware` | Après `SessionMiddleware` |
| `RemoteUserMiddleware`, `LoginRequiredMiddleware` | Après `AuthenticationMiddleware` |
| Middleware qui réécrit `X-Forwarded-*` | **Avant** `CommonMiddleware` et `CsrfViewMiddleware` (ils appellent `get_host()`) |
| Votre middleware qui lit `request.user` | Après `AuthenticationMiddleware` |
| Votre middleware qui doit voir **toutes** les requêtes, même refusées (journal, chrono, identifiant de requête) | **Tout en haut** |

### Les middlewares intégrés et leurs réglages

| Middleware (module) | Réglages associés | Ce qu'il fait |
| --- | --- | --- |
| `SecurityMiddleware` (`django.middleware.security`) | `SECURE_SSL_REDIRECT`, `SECURE_SSL_HOST`, `SECURE_REDIRECT_EXEMPT`, `SECURE_HSTS_SECONDS`, `SECURE_HSTS_INCLUDE_SUBDOMAINS`, `SECURE_HSTS_PRELOAD`, `SECURE_CONTENT_TYPE_NOSNIFF`, `SECURE_REFERRER_POLICY`, `SECURE_CROSS_ORIGIN_OPENER_POLICY` | Redirection HTTPS et en-têtes de sécurité |
| `CommonMiddleware` (`django.middleware.common`) | `APPEND_SLASH`, `PREPEND_WWW`, `DISALLOWED_USER_AGENTS` | Ajoute la barre finale, redirige vers `www`, refuse certains `User-Agent`, renseigne `Content-Length` |
| `CsrfViewMiddleware` (`django.middleware.csrf`) | `CSRF_COOKIE_*`, `CSRF_HEADER_NAME`, `CSRF_TRUSTED_ORIGINS`, `CSRF_USE_SESSIONS`, `CSRF_FAILURE_VIEW` | Contrôle le jeton CSRF des requêtes non sûres |
| `SessionMiddleware` (`django.contrib.sessions.middleware`) | `SESSION_*` | Charge et enregistre la session ; ajoute `Vary: Cookie` si elle est lue |
| `AuthenticationMiddleware`, `LoginRequiredMiddleware`, `RemoteUserMiddleware` (`django.contrib.auth.middleware`) | `LOGIN_URL`… | Voir « Authentification et autorisation » |
| `MessageMiddleware` (`django.contrib.messages.middleware`) | `MESSAGE_STORAGE`… | Messages à usage unique |
| `LocaleMiddleware` (`django.middleware.locale`) | `LANGUAGES`, `LANGUAGE_CODE`, `LANGUAGE_COOKIE_NAME` | Choisit la langue (URL, cookie, `Accept-Language`) |
| `XFrameOptionsMiddleware` (`django.middleware.clickjacking`) | `X_FRAME_OPTIONS` | En-tête anti-clickjacking |
| `ContentSecurityPolicyMiddleware` (`django.middleware.csp`) *(6.0)* | `SECURE_CSP`, `SECURE_CSP_REPORT_ONLY` | En-tête `Content-Security-Policy` |
| `GZipMiddleware` (`django.middleware.gzip`) | — | Compresse les réponses ; **attention** à l'attaque *BREACH* si des pages contiennent à la fois un secret (jeton CSRF) et du texte contrôlé par l'attaquant |
| `ConditionalGetMiddleware` (`django.middleware.http`) | — | Génère l'`ETag` des réponses non en flux et répond **304** aux requêtes conditionnelles |
| `UpdateCacheMiddleware` / `FetchFromCacheMiddleware` (`django.middleware.cache`) | `CACHE_MIDDLEWARE_ALIAS`, `CACHE_MIDDLEWARE_SECONDS`, `CACHE_MIDDLEWARE_KEY_PREFIX` | Cache de site entier |
| `CurrentSiteMiddleware` (`django.contrib.sites.middleware`) | `SITE_ID` | Pose `request.site` |
| `RedirectFallbackMiddleware`, `FlatpageFallbackMiddleware` | — | Redirections et pages statiques gérées en base (si 404) |
| `BrokenLinkEmailsMiddleware` (`django.middleware.common`) | `MANAGERS`, `IGNORABLE_404_URLS` | Envoie un e-mail pour les liens cassés internes |

## Écrire un middleware

```python
# apps/accueil/middleware.py
import logging
import time

logger = logging.getLogger(__name__)

class ChronoMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response                      # initialisation (une seule fois, au démarrage)

    def __call__(self, request):
        debut = time.perf_counter()
        reponse = self.get_response(request)                  # appelle la suite (autres middlewares + vue)
        duree = (time.perf_counter() - debut) * 1000
        reponse["X-Temps-Ms"] = f"{duree:.1f}"
        if duree > 500:
            logger.warning("Requête lente : %s %s (%.0f ms)", request.method, request.path, duree)
        return reponse

    def process_view(self, request, view_func, view_args, view_kwargs):
        return None                                           # avant la vue (facultatif)

    def process_exception(self, request, exception):
        return None                                           # si la vue lève une exception

    def process_template_response(self, request, response):
        return response

# settings.py : MIDDLEWARE += ["apps.accueil.middleware.ChronoMiddleware"]
```

- `__init__` s'exécute **une fois** (au démarrage) ; `__call__` s'exécute **à chaque requête**. Le code **avant** `get_response` est la phase « requête » ; le code **après**, la phase « réponse ».
- Hooks facultatifs : `process_view` (juste avant la vue), `process_exception`, `process_template_response`.
- Ne conservez pas d'état par requête dans `self` : une seule instance sert toutes les requêtes (et plusieurs threads).

### Middleware compatible sync / async

```python
from asgiref.sync import iscoroutinefunction, markcoroutinefunction

class MonMiddleware:
    sync_capable = True
    async_capable = True

    def __init__(self, get_response):
        self.get_response = get_response
        if iscoroutinefunction(get_response):
            markcoroutinefunction(self)

    def __call__(self, request):
        if iscoroutinefunction(self):
            return self.__acall__(request)
        return self.get_response(request)

    async def __acall__(self, request):
        return await self.get_response(request)
```

Un middleware **synchrone** placé dans une pile asynchrone force des **conversions** thread ↔ boucle coûteuses : déclarez `sync_capable` et `async_capable` pour éviter ces passages.

## Exemples de middlewares personnalisés *(ajout)*

Tous ces fichiers se placent dans `apps/accueil/middleware.py` (ou un paquet `core/`), puis s'ajoutent à `MIDDLEWARE` sous la forme d'un **chemin pointé** (`"apps.accueil.middleware.RequestIdMiddleware"`).

### 1. Identifiant de requête et journalisation corrélée

```python
# apps/accueil/middleware.py
import logging
import re
import uuid
from contextvars import ContextVar

request_id_var: ContextVar[str] = ContextVar("request_id", default="-")
_FORMAT_VALIDE = re.compile(r"[A-Za-z0-9_-]{8,64}")

class RequestIdFilter(logging.Filter):
    """Ajoute %(request_id)s à chaque enregistrement de journal."""
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = request_id_var.get()
        return True

class RequestIdMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response                      # exécuté UNE fois au démarrage

    def __call__(self, request):
        fourni = request.headers.get("X-Request-ID", "")      # l'en-tête vient du client : on le VALIDE
        identifiant = fourni if _FORMAT_VALIDE.fullmatch(fourni) else uuid.uuid4().hex
        request.id = identifiant                              # accessible dans les vues
        jeton = request_id_var.set(identifiant)
        try:
            reponse = self.get_response(request)
        finally:
            request_id_var.reset(jeton)                       # ne pas « fuir » vers la requête suivante du même thread
        reponse.headers["X-Request-ID"] = identifiant
        return reponse
```

```python
# settings.py
MIDDLEWARE = ["apps.accueil.middleware.RequestIdMiddleware", "django.middleware.security.SecurityMiddleware", ...]   # tout en haut

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {"request_id": {"()": "apps.accueil.middleware.RequestIdFilter"}},
    "formatters": {"simple": {"format": "%(asctime)s %(levelname)s [%(request_id)s] %(name)s: %(message)s"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "filters": ["request_id"], "formatter": "simple"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}
```

Valider l'identifiant entrant évite l'**injection dans les journaux** (retours à la ligne) et l'usurpation d'identifiants.

### 2. Mode maintenance (court-circuit)

```python
from django.conf import settings
from django.http import HttpResponse

class MaintenanceMiddleware:
    CHEMINS_LIBRES = ("/sante/", "/admin/")

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if getattr(settings, "MAINTENANCE", False) and not request.path_info.startswith(self.CHEMINS_LIBRES):
            return HttpResponse("Maintenance en cours, revenez dans quelques minutes.",
                                status=503, content_type="text/plain; charset=utf-8",
                                headers={"Retry-After": "600"})      # 503 + Retry-After : les moteurs de recherche patientent
        return self.get_response(request)                            # sinon on poursuit la chaîne
```

### 3. En-têtes de sécurité supplémentaires (après la réponse)

Django ne définit pas nativement `Permissions-Policy`, `Cross-Origin-Resource-Policy` ou `Cross-Origin-Embedder-Policy` : un petit middleware s'en charge.

```python
class EnTetesSecuriteMiddleware:
    EN_TETES = {
        "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
        "Cross-Origin-Resource-Policy": "same-origin",
    }

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        reponse = self.get_response(request)
        for nom, valeur in self.EN_TETES.items():
            reponse.headers.setdefault(nom, valeur)                  # ne pas écraser ce qu'une vue a déjà posé
        return reponse
```

### 4. Traiter les exceptions (`process_exception`)

```python
# apps/accueil/exceptions.py
class ErreurMetier(Exception):
    """Erreur prévue, dont le message peut être montré à l'utilisateur."""

# apps/accueil/middleware.py
from django.http import JsonResponse
from .exceptions import ErreurMetier

class ErreursApiMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)                            # rien à faire avant/après

    def process_exception(self, request, exception):                 # appelé SEULEMENT si la vue a levé une exception
        if request.path_info.startswith("/api/") and isinstance(exception, ErreurMetier):
            return JsonResponse({"erreur": str(exception)}, status=400)
        return None                                                  # None : l'exception continue son chemin (404/500 standard)
```

N'exposez **jamais** `str(exception)` pour une exception **imprévue** (elle peut contenir des chemins, du SQL, des secrets) : n'y renvoyez que le message d'une exception *métier* dont vous maîtrisez le texte.

### 5. Style ancien avec `MiddlewareMixin` : requête et réponse

```python
from django.utils.deprecation import MiddlewareMixin

class LocataireMiddleware(MiddlewareMixin):
    def process_request(self, request):
        sous_domaine = request.get_host().split(".")[0]              # get_host() valide ALLOWED_HOSTS
        request.locataire = sous_domaine                             # lu par les vues : request.locataire
        return None                                                  # None : on continue

    def process_response(self, request, response):
        response.headers["Vary"] = ", ".join(filter(None, [response.headers.get("Vary"), "Host"]))   # la réponse dépend de l'hôte
        return response                                              # TOUJOURS renvoyer une réponse
```

### 6. Activer un middleware seulement si utile (`MiddlewareNotUsed`)

```python
from django.conf import settings
from django.core.exceptions import MiddlewareNotUsed

class ProfilageMiddleware:
    def __init__(self, get_response):
        if not settings.DEBUG:
            raise MiddlewareNotUsed("Profilage réservé au développement")   # retiré de la chaîne au démarrage
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)
```

### 7. Tester un middleware

```python
# apps/accueil/tests/test_middleware.py
from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase, override_settings

from apps.accueil.middleware import MaintenanceMiddleware, RequestIdMiddleware

class MiddlewareTests(SimpleTestCase):
    def setUp(self):
        self.rf = RequestFactory()                                   # fabrique une requête SANS passer par la pile complète

    def test_identifiant_genere(self):
        mw = RequestIdMiddleware(lambda request: HttpResponse("ok"))   # get_response factice
        reponse = mw(self.rf.get("/"))
        self.assertIn("X-Request-ID", reponse)

    def test_identifiant_invalide_est_remplace(self):
        mw = RequestIdMiddleware(lambda request: HttpResponse("ok"))
        reponse = mw(self.rf.get("/", headers={"X-Request-ID": "x\ny"}))
        self.assertNotIn("\n", reponse.headers["X-Request-ID"])

    @override_settings(MAINTENANCE=True)
    def test_maintenance(self):
        mw = MaintenanceMiddleware(lambda request: HttpResponse("ok"))
        self.assertEqual(mw(self.rf.get("/blog/")).status_code, 503)
        self.assertEqual(mw(self.rf.get("/sante/")).status_code, 200)
```

> `Client` traverse **toute** la pile (middlewares réels) ; `RequestFactory` instancie uniquement la requête : à vous d'appeler le middleware ou la vue directement, et d'ajouter `request.user` / `request.session` si nécessaire.

## Ordre et bonnes pratiques

- **Ordre** : sécurité / statiques en premier, puis sessions → auth → le reste. Un middleware qui dépend de `request.user` doit être **après** `AuthenticationMiddleware`.
- Gardez les middlewares **rapides** : ils s'exécutent à **chaque** requête (y compris les statiques en développement).
- **Pas de logique métier** : un middleware sert des **préoccupations transversales** (journaux, en-têtes, authentification, détection de locataire/*tenant*).
- Déboguez avec `django-debug-toolbar` et en **commentant** progressivement les middlewares suspects.

## À retenir

- Un middleware = fonction/classe qui enveloppe le traitement de **toutes** les requêtes ; **l'ordre compte**.
- Si le besoin ne concerne qu'une vue, préférez un **décorateur** ou un mixin.

- Ordre d'exécution : code « avant » et `process_view` **de haut en bas** ; `process_exception`, `process_template_response` et code « après » **de bas en haut**. Les exceptions de la vue sont converties en réponses *avant* de remonter : utilisez `process_exception`.
- `SecurityMiddleware` en tête, `SessionMiddleware` avant `AuthenticationMiddleware` ; testez un middleware avec `RequestFactory` (isolé) ou `Client` (pile complète).

---

# Signaux

## Objectifs d'apprentissage

Comprendre le motif *observateur* et les signaux de Django ; brancher un récepteur correctement (`@receiver`, `ready()`) ; créer un signal personnalisé ; connaître les pièges (`bulk_*`, boucles, lenteur) et les alternatives (services explicites).

## Principe

> **Définition.** Un **signal** est un mécanisme de notification découplé (motif **observateur**) : un **émetteur** (*sender*) annonce qu'un événement s'est produit ; des **récepteurs** (*receivers*) enregistrés réagissent, sans que l'émetteur les connaîsse.

| Signal | Quand |
| --- | --- |
| `pre_save` / `post_save` | Avant / après `save()` |
| `pre_delete` / `post_delete` | Suppression |
| `m2m_changed` | Modification d'une relation ManyToMany |
| `request_started` / `request_finished` | Cycle de requête |
| `user_logged_in` / `user_logged_out` / `user_login_failed` | Authentification |
| `post_migrate` | Après `migrate` |

## Utilisation

```python
# apps/comptes/signals.py
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Profil

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def creer_profil(sender, instance, created, **kwargs):
    if created:
        Profil.objects.create(utilisateur=instance)
```

```python
# apps/comptes/apps.py
from django.apps import AppConfig

class ComptesConfig(AppConfig):
    name = "apps.comptes"

    def ready(self):
        from . import signals  # noqa: F401      # sinon le récepteur n'est jamais branché
```

- Un récepteur reçoit toujours `sender`, `**kwargs` ; pour `post_save` : `instance`, `created` (booléen), `raw`, `update_fields`.
- Le récepteur n'est actif que si le module qui le contient est **importé** : d'où l'import dans `ready()` (cause n°1 du « mon signal ne se déclenche pas »).
- `sender=` limite le récepteur à un modèle ; sans lui, il réagit à **tous** les modèles.

### Signal personnalisé

```python
# apps/boutique/signals.py
from django.dispatch import Signal, receiver

from .models import Commande

commande_payee = Signal()                                   # (plus de providing_args)

@receiver(commande_payee)
def prevenir_client(sender, commande, **kwargs):
    print(f"Commande {commande.pk} payée")

# python manage.py shell
commande = Commande.objects.create()
commande_payee.send(sender=Commande, commande=commande)     # affiche : Commande <identifiant> payée
```

`Signal.send()` appelle les récepteurs **de façon synchrone, dans l'ordre**, et une exception d'un récepteur remonte à l'appelant ; `send_robust()` capture les exceptions. Il existe aussi `asend` pour les récepteurs asynchrones.

## Précautions et alternatives

| Piège | Remède |
| --- | --- |
| Logique **cachée** (difficile à suivre) | Préférez un **appel explicite** (méthode du modèle, service) |
| `bulk_create`, `update()` **ne déclenchent pas** `post_save` | Appeler explicitement |
| Boucles infinies (un récepteur re-sauvegarde l'objet) | `update_fields`, gardes |
| Travail lent dans le récepteur | **Tâche en arrière-plan** (section « Tâches en arrière-plan ») avec `transaction.on_commit` |
| Tests difficiles | Tester le récepteur comme une fonction |

> **Règle** : utilisez les signaux pour **découpler des apps** (ex. : une app tierce réagit à la création d'un utilisateur) ; **sinon** préférez les **services explicites**, plus faciles à lire, à déboguer et à tester.

## À retenir

- Signal = notification découplée ; récepteur branché dans `ready()`.
- Les opérations en lot ne déclenchent pas `post_save`.
- Dans votre propre code, un appel de service explicite vaut presque toujours mieux.

---

# Internationalisation et localisation

## Objectifs d'apprentissage

Distinguer i18n, l10n et fuseaux horaires ; configurer langues et chemins de traduction ; marquer les textes (Python et templates, pluriels) ; extraire, traduire et compiler les messages ; internationaliser les URL ; traduire le contenu des modèles ; gérer correctement les fuseaux horaires.

## Principes

| Terme | Signification |
| --- | --- |
| **i18n** (*internationalization*) | Rendre le site **traduisible** (marquer les textes, structurer) |
| **l10n** (*localization*) | Adapter à une **langue / région** (traductions, formats de date, de nombre) |
| **Fuseaux horaires** | `USE_TZ = True`, `zoneinfo` |

```python
LANGUAGE_CODE = "fr"
LANGUAGES = [("fr", "Français"), ("en", "English")]
LOCALE_PATHS = [BASE_DIR / "locale"]
USE_I18N = True
# MIDDLEWARE : ajouter "django.middleware.locale.LocaleMiddleware" juste après SessionMiddleware
```

`LocaleMiddleware` choisit la langue de chaque requête selon, dans l'ordre : le préfixe d'URL, le cookie de langue, l'en-tête `Accept-Language` du navigateur, puis `LANGUAGE_CODE`.

## Marquer les textes

```python
# apps/blog/models.py
from django.db import models
from django.utils.translation import gettext_lazy

class Article(models.Model):
    titre = models.CharField(gettext_lazy("titre"), max_length=200)    # gettext_lazy : traduit à l'affichage
```

```python
# python manage.py shell
from django.utils.translation import gettext as _, ngettext

print(_("Bienvenue"))                                                # traduit à l'appel
n = 3
print(ngettext("%(n)d article", "%(n)d articles", n) % {"n": n})     # pluriels : 3 articles
```

```django
{% load i18n %}
{% translate "Bienvenue" %}
{% blocktranslate count n=articles|length %}{{ n }} article{% plural %}{{ n }} articles{% endblocktranslate %}
```

| Fonction | Usage |
| --- | --- |
| `gettext` (`_`) | Traduction immédiate (dans une vue ou une fonction) |
| **`gettext_lazy`** | Traduction **différée** : obligatoire pour les attributs de classe (modèles, formulaires, constantes) qui sont évalués à l'import, avant que la langue de la requête soit connue |
| `ngettext` | Pluriels (certaines langues ont plus de deux formes) |
| `pgettext` | Traduction avec **contexte** (distinguer deux sens d'un même mot) |
| `{% translate %}`, `{% blocktranslate %}` | Équivalents pour les templates |

## Extraire, traduire, compiler

```bash
python manage.py makemessages -l en -l fr --ignore=.venv      # crée locale/<langue>/LC_MESSAGES/django.po
# → traduire les msgstr dans django.po (Poedit, Weblate, Transifex)
python manage.py compilemessages                              # produit django.mo
```

> Nécessite **GNU gettext** installé (`apt install gettext` / `brew install gettext`).

Le fichier **`.po`** (*Portable Object*) liste les paires `msgid` (texte source) / `msgstr` (traduction) ; le **`.mo`** est sa version binaire compilée, celle qu'utilise Django. Relancez `makemessages` après chaque ajout de texte, puis `compilemessages`.

## URLs, sélecteur de langue, formats

```python
# config/urls.py (à la suite de urlpatterns)
from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path

urlpatterns += i18n_patterns(path("", include("apps.blog.urls")), prefix_default_language=False)
urlpatterns += [path("i18n/", include("django.conf.urls.i18n"))]      # vue set_language
```

La vue `set_language` reçoit un `POST` avec la langue choisie et enregistre la préférence dans un cookie. Formats localisés : `{{ valeur|date:"DATE_FORMAT" }}`, `{{ nombre|floatformat:2 }}` ; balises `localize` / `unlocalize`.

## Traduire le contenu des **modèles**

| Paquet | Approche |
| --- | --- |
| **`django-modeltranslation`** | Colonnes supplémentaires par langue (`titre_fr`, `titre_en`) |
| **`django-parler`** | Table de traductions séparée |
| **`django-rosetta`** | Interface web pour éditer les `.po` |

Django traduit l'**interface** (gettext) ; le **contenu** saisi en base (titres d'articles) n'est pas traduit automatiquement, d'où ces paquets.

## Fuseaux horaires

```python
from django.utils import timezone

maintenant = timezone.now()
print(maintenant)                                  # datetime « aware » en UTC
print(timezone.localtime(maintenant))              # converti vers le fuseau actif
with timezone.override("Indian/Antananarivo"):
    print(timezone.localtime(maintenant))          # converti vers un autre fuseau
```

**Règle** : stockez en **UTC** (`USE_TZ = True`) ; convertissez **à l'affichage** selon le fuseau de l'utilisateur. Utilisez `timezone.now()` plutôt que `datetime.now()` (qui est *naïf*).

## À retenir

- **Marquez** (`gettext`/`_lazy`), **extrayez** (`makemessages`), **traduisez** (`.po`), **compilez** (`compilemessages`).
- `gettext_lazy` pour tout ce qui est défini à l'import ; UTC en base, conversion à l'affichage.

---

# Commandes de gestion personnalisées

## Objectifs d'apprentissage

Créer une commande `manage.py` (arguments, sorties colorées, erreurs) ; savoir quand en utiliser une ; la rendre **idempotente** et journalisée ; l'appeler depuis le code ; choisir entre commande, cron et file de tâches.

## Créer une commande

Une **commande de gestion** est un script exécutable via `python manage.py <nom>` avec **tout l'environnement Django chargé** (modèles, réglages).

```python
# apps/blog/management/commands/archiver_articles.py
# (créer aussi management/__init__.py et management/commands/__init__.py)
from datetime import timedelta
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from apps.blog.models import Article

class Command(BaseCommand):
    help = "Archive les articles publiés depuis plus de N jours."

    def add_arguments(self, parser):
        parser.add_argument("--jours", type=int, default=365)
        parser.add_argument("--dry-run", action="store_true", help="Simuler sans modifier")

    def handle(self, *args, **options):
        if options["jours"] < 1:
            raise CommandError("Le nombre de jours doit être positif.")
        limite = timezone.now() - timedelta(days=options["jours"])
        qs = Article.objects.filter(statut="publie", publie_le__lt=limite)
        if options["dry_run"]:
            self.stdout.write(f"{qs.count()} article(s) seraient archivés.")
            return
        n = qs.update(statut="archive")
        self.stdout.write(self.style.SUCCESS(f"{n} article(s) archivé(s)."))
```

```bash
python manage.py archiver_articles --jours 180 --dry-run
```

- Le **nom du fichier** devient le nom de la commande ; la classe doit s'appeler `Command`.
- `add_arguments` utilise `argparse` (options, valeurs par défaut, aide automatique `--help`).
- `handle()` contient la logique ; `CommandError` produit un message propre et un code de sortie non nul ; `self.stdout.write` et `self.style.SUCCESS/WARNING/ERROR` gèrent l'affichage coloré.
- Le paramètre `--dry-run` (simulation) est une excellente habitude pour toute opération destructive.

## Usages

| Usage | Exemple |
| --- | --- |
| **Tâches planifiées** (cron, Kubernetes CronJob) | Nettoyage, rapports, synchronisations |
| **Import / export** de données | CSV, API externes |
| **Maintenance** | Réindexation, recalcul de champs |
| **Démarrage** | Création de données initiales (`loaddata`, fixtures) |

> Rendez les commandes **idempotentes** (rejouables sans dommage) et **journalisées** ; pour des traitements longs, répétés ou déclenchés par l'utilisateur, préférez une **file de tâches** (section « Tâches en arrière-plan »). Appel depuis le code (tests, autres commandes) : `call_command("archiver_articles", jours=30)`.

## À retenir

- Un fichier `management/commands/<nom>.py` + une classe `Command` suffisent.
- Prévoyez `--dry-run`, des messages clairs et l'idempotence.

---

# API REST avec Django REST Framework

## Objectifs d'apprentissage

Comprendre ce qu'est une API REST, l'architecture interne de DRF et le cycle complet d'une requête ; écrire des **sérialiseurs** (validation, relations imbriquées, protection contre le *mass assignment*) ; mettre en place une **authentification complète** (sessions, jetons, **JWT** avec rotation et liste noire) et un véritable **CRUD de comptes** (inscription, vérification par e-mail, connexion, déconnexion, profil, suppression logique) ; définir des **permissions** par rôle et par propriétaire ; choisir entre `APIView`, vues génériques et `ViewSet` ; configurer **pagination, filtrage, tri, recherche, limitation de débit, versionnement** et erreurs uniformes ; optimiser les requêtes (N+1, cache, transactions) ; sécuriser l'API (CSRF/CORS, JWT, OWASP) ; documenter avec **OpenAPI** ; tester à tous les niveaux ; et assembler le tout dans un **projet fil rouge** (blog + boutique) cohérent et testé.

> **Comment lire ce chapitre.** Les chapitres suivent une progression : fondamentaux → sérialiseurs → authentification → comptes → permissions → vues et routeurs → fonctionnalités avancées → documentation → tests → sécurité → projet complet. **Tout le code a été exécuté** dans un projet réel (Django 6.1, DRF 3.18, Simple JWT 5.5.1, drf-spectacular 0.30, django-filter 26.2) avec 68 tests automatisés qui passent ; les extraits des chapitres sont des morceaux du projet final présenté en dernière partie.

> **Convention de nommage.** Les **modèles** (`Article`, `Categorie`, `Commentaire`, `Produit`, `Commande`, `Utilisateur`) et leurs champs (`titre`, `auteur`, `statut`…) sont ceux des sections précédentes : on ne les renomme pas. Tout le code **nouveau** (classes, fonctions, variables) est en **anglais** ; les explications et commentaires restent en français.

## Pourquoi DRF ?

> **Définition — API REST.** Une interface de programmation qui expose des **ressources** (articles, commandes) identifiées par des **URL**, manipulées avec les **verbes HTTP** (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) et échangées le plus souvent en **JSON**, de façon **sans état** (chaque requête porte tout ce qu'il faut, y compris l'authentification).

**Django REST Framework** (DRF) est la bibliothèque de référence pour construire des API REST avec Django : **sérialiseurs**, **vues génériques**, **routeurs**, authentification, permissions, pagination, filtrage, limitation de débit, documentation, **API navigable** dans le navigateur.

```bash
uv add djangorestframework djangorestframework-simplejwt django-filter drf-spectacular django-cors-headers pillow
```

| Paquet | Rôle | Natif DRF ? |
| --- | --- | --- |
| `djangorestframework` | Sérialiseurs, vues, routeurs, permissions, throttling, pagination, `TokenAuthentication`, `SearchFilter`, `OrderingFilter`, tests | **Oui** |
| `djangorestframework-simplejwt` | Authentification **JWT** (jetons d'accès/rafraîchissement, liste noire) | Non (extension tierce) |
| `django-filter` | Filtres déclaratifs (`DjangoFilterBackend`, `FilterSet`) | Non |
| `drf-spectacular` | Schéma **OpenAPI 3** + Swagger UI / ReDoc | Non |
| `django-cors-headers` | En-têtes **CORS** pour un front sur un autre domaine | Non |
| `pillow` | Requis par `ImageField` | Non |

> **Versions.** DRF **3.17** ajoute la compatibilité **Django 6.0**, abandonne Python 3.9 et **supprime le support de `coreapi`** (le schéma passe donc obligatoirement par OpenAPI, ici `drf-spectacular`). Les exemples de ce chapitre ont été exécutés avec DRF 3.18 sous Django 6.1. **Simple JWT 5.5.1** déclare officiellement Django 4.2 à 5.2 (`django>=4.2`) : il s'installe et fonctionne avec Django 6.1 dans nos tests, mais vérifiez la page *Releases* du dépôt avant de monter en version majeure.

### Django classique ou DRF ?

| Aspect | Django « classique » | Django REST Framework |
| --- | --- | --- |
| Entrée | `HttpRequest`, `request.POST`, `request.GET` | `Request` : `request.data`, `request.query_params` |
| Sortie | `HttpResponse`, `JsonResponse`, templates | `Response(data)` rendue en JSON (ou autre) selon l'en-tête `Accept` |
| Validation | `Form` / `ModelForm` | `Serializer` / `ModelSerializer` |
| Format du corps | Formulaire (`application/x-www-form-urlencoded`) | JSON, formulaire, multipart (parsers) |
| Authentification | Sessions + cookie, protégé par **CSRF** | **Plusieurs schémas** (session, jeton, JWT…), CSRF seulement pour la session |
| Erreurs d'accès | Redirection vers la page de connexion | **`401` / `403`** en JSON, jamais de redirection |
| CRUD | Une vue par action | `ViewSet` + routeur : une classe, toutes les routes |
| Documentation | Aucune | Schéma OpenAPI généré |

Ce chapitre ne répète pas la mécanique d'authentification Django (backends, sessions, `authenticate()`, groupes) : voir la section « Authentification et autorisation ». DRF **s'appuie dessus** : `request.user` est une instance de votre `AUTH_USER_MODEL`.

Le dictionnaire de réglages ci-dessous fixe les **réglages globaux** ; chaque vue peut les surcharger. Nous le complétons chapitre après chapitre (la version finale est dans le projet).

```python
INSTALLED_APPS += ["rest_framework", "django_filters", "drf_spectacular", "corsheaders"]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework_simplejwt.authentication.JWTAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticatedOrReadOnly"],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
    "DEFAULT_FILTER_BACKENDS": ["django_filters.rest_framework.DjangoFilterBackend",
                                "rest_framework.filters.SearchFilter", "rest_framework.filters.OrderingFilter"],
    "DEFAULT_THROTTLE_CLASSES": ["rest_framework.throttling.AnonRateThrottle", "rest_framework.throttling.UserRateThrottle"],
    "DEFAULT_THROTTLE_RATES": {"anon": "60/min", "user": "600/min"},
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}
```

Ce dictionnaire dit : qui peut appeler (`authentication`, `permission`), comment on pagine, quels filtres sont disponibles, combien de requêtes sont tolérées par minute, et comment générer le schéma OpenAPI.

> **Un réglage « fermé par défaut » est préférable.** `IsAuthenticatedOrReadOnly` laisse la **lecture** publique : c'est le bon choix pour un blog, pas pour une API interne. Dans une application privée, mettez `IsAuthenticated` globalement et ouvrez explicitement (`AllowAny`) les rares routes publiques (inscription, connexion). Une route oubliée reste alors protégée.

## Fondamentaux : architecture, requête et réponse

### Les briques de DRF

```mermaid
flowchart LR
    C[Client HTTP] -->|JSON / formulaire / multipart| U[URLconf + Routeur]
    U --> V["Vue (APIView, GenericAPIView, ViewSet)"]
    V --> A[Authentification]
    A --> P[Permissions]
    P --> T[Throttling]
    T --> S[Sérialiseur : validation]
    S --> O["ORM / Modèles"]
    O --> S2[Sérialiseur : représentation]
    S2 --> R["Renderer (JSON, navigable…)"]
    R --> C
```

| Brique | Rôle | Réglage global |
| --- | --- | --- |
| **Parsers** | Transforment le corps de la requête en données Python (`request.data`) | `DEFAULT_PARSER_CLASSES` |
| **Authentification** | Identifient *qui* appelle (`request.user`, `request.auth`) | `DEFAULT_AUTHENTICATION_CLASSES` |
| **Permissions** | Décident si cet utilisateur peut faire *cette* action | `DEFAULT_PERMISSION_CLASSES` |
| **Throttles** | Limitent la fréquence des appels | `DEFAULT_THROTTLE_CLASSES` |
| **Négociation de contenu** | Choisit le renderer selon l'en-tête `Accept` | `DEFAULT_CONTENT_NEGOTIATION_CLASS` |
| **Sérialiseurs** | Objet ↔ données JSON + validation | (par vue) |
| **Renderers** | Transforment `Response.data` en octets (JSON, HTML navigable…) | `DEFAULT_RENDERER_CLASSES` |
| **Versioning / pagination / filtres** | Évolution de l'API, découpage et filtrage des listes | `DEFAULT_VERSIONING_CLASS`, `DEFAULT_PAGINATION_CLASS`, `DEFAULT_FILTER_BACKENDS` |
| **Gestionnaire d'exceptions** | Convertit toute exception en `Response` d'erreur | `EXCEPTION_HANDLER` |

### Cycle complet d'une requête API

Toutes les vues DRF héritent d'`APIView`, elle-même sous-classe de la `View` de Django. Sa méthode `dispatch()` orchestre l'ensemble.

```mermaid
sequenceDiagram
    participant C as Client
    participant D as Django (middleware + URLconf)
    participant AV as APIView.dispatch()
    participant H as Méthode (get, post…)
    C->>D: POST /api/v1/articles/ (JSON + Authorization)
    D->>AV: HttpRequest
    AV->>AV: initialize_request() : enveloppe en Request (parsers, authenticators)
    AV->>AV: initial() : négociation, version, authentification, permissions, throttling
    AV->>H: handler (create, list…)
    H->>H: Serializer(data=request.data).is_valid() puis save()
    H-->>AV: Response(data, status)
    AV->>AV: finalize_response() : renderer choisi, en-têtes (Allow, Vary)
    AV-->>C: 201 + JSON
    Note over AV: Toute exception levée → handle_exception() → EXCEPTION_HANDLER → Response d'erreur
```

Déroulement, étape par étape :

1. Les middlewares Django s'exécutent (CORS, sécurité…), puis l'URLconf trouve la vue. `APIView.as_view()` rend la vue **exemptée de CSRF** (c'est `SessionAuthentication` qui réapplique le contrôle quand il authentifie).
2. `initialize_request()` enveloppe l'`HttpRequest` dans une `Request` DRF, avec la liste des *parsers* et des *authenticators* de la vue.
3. `initial()` exécute, **dans cet ordre** : négociation de contenu (`406` si aucun renderer ne convient), détermination de la version, **authentification** (paresseuse : elle se déclenche à l'accès à `request.user`), **permissions** (`has_permission`, `403`/`401`), **throttling** (`429`).
4. La méthode de la vue (`get`, `post`…) s'exécute. Les permissions **d'objet** (`has_object_permission`) ne sont vérifiées que si la vue appelle `self.get_object()`.
5. `finalize_response()` choisit le renderer, ajoute `Allow` et `Vary: Accept`. Une exception quelconque (`ValidationError`, `Http404`, `PermissionDenied`…) est convertie par le **gestionnaire d'exceptions** en réponse JSON.

### `Request`, `Response` et `HttpResponse`

| Objet | Contenu | À retenir |
| --- | --- | --- |
| `request.data` | Corps **déjà parsé** (JSON, formulaire, multipart), pour **toutes** les méthodes (`POST`, `PUT`, `PATCH`) | Remplace `request.POST` (qui ne couvre pas JSON ni `PUT`/`PATCH`) |
| `request.query_params` | Paramètres de l'URL (`?page=2`) | Alias plus explicite de `request.GET` |
| `request.user` / `request.auth` | Utilisateur authentifié (ou `AnonymousUser`) / jeton ou justificatif | Fournis par l'authenticator qui a réussi |
| `request.version` | Version de l'API résolue | `None` sans versionnement |
| `Response(data, status=…, headers=…)` | **Données Python** (dict, liste) + code HTTP | Le **rendu** a lieu plus tard, selon `Accept` |
| `response.data` | Données **avant rendu** | Pratique dans les tests ; `response.content` contient les octets rendus |
| `HttpResponse` / `JsonResponse` | Réponse Django brute | Court-circuite négociation et renderers : à éviter dans une vue DRF |

```python
from rest_framework.response import Response

def post(self, request):
    titre = request.data.get("titre")              # JSON {"titre": …} ou formulaire : même code
    page = request.query_params.get("page", "1")   # ?page=2 → toujours une chaîne
    return Response({"titre": titre, "page": page}, status=201)
```

> **Erreur fréquente.** Utiliser `request.POST` dans une vue DRF : il reste **vide** pour un corps JSON. Utilisez toujours `request.data`. Autre piège : `request.data` est un `QueryDict` (immuable) pour un formulaire et un `dict` pour du JSON ; ne le modifiez pas, copiez-le (`request.data.copy()`) ou, mieux, passez-le à un sérialiseur.

### Négociation de contenu, renderers et parsers

La **négociation** relie l'en-tête `Accept` du client à un **renderer** (sortie) ; l'en-tête `Content-Type` choisit le **parser** (entrée).

| Classe | Direction | Format |
| --- | --- | --- |
| `JSONRenderer` / `JSONParser` | Sortie / entrée | `application/json` |
| `BrowsableAPIRenderer` | Sortie | HTML navigable (**désactivez-le en production**, comme dans notre `settings.py`) |
| `FormParser` | Entrée | `application/x-www-form-urlencoded` |
| `MultiPartParser` | Entrée | `multipart/form-data` (**fichiers**) |
| `FileUploadParser` | Entrée | Fichier brut dans le corps |

Par défaut, DRF accepte JSON, formulaire et multipart, et rend en JSON et en HTML navigable. Surcharge par vue :

```python
from rest_framework.parsers import JSONParser, MultiPartParser
from rest_framework.renderers import JSONRenderer

class ProduitUploadView(APIView):
    parser_classes = [MultiPartParser, JSONParser]      # ce que la vue accepte en entrée
    renderer_classes = [JSONRenderer]                   # ce qu'elle produit en sortie
```

| Situation | Réponse |
| --- | --- |
| `Content-Type` sans parser correspondant | **`415 Unsupported Media Type`** |
| `Accept` qu'aucun renderer ne satisfait | **`406 Not Acceptable`** |
| JSON mal formé | **`400`** (`ParseError`) |

Le paramètre `?format=json` (réglage `URL_FORMAT_OVERRIDE`) permet aussi de forcer le format depuis l'URL.

### Codes HTTP et gestion des réponses

| Code | Quand ? | Exemple dans notre API |
| --- | --- | --- |
| **200 OK** | Lecture ou modification réussie | `GET /articles/`, `PATCH /auth/me/` |
| **201 Created** | Ressource créée | `POST /auth/register/`, `POST /commandes/` |
| **204 No Content** | Succès **sans corps** | `DELETE`, `POST /auth/logout/` |
| **400 Bad Request** | Données invalides (échec de validation) | Titre trop court |
| **401 Unauthorized** | **Non authentifié** (jeton absent, invalide, expiré) | Appel sans `Authorization` |
| **403 Forbidden** | Authentifié **mais interdit** | Utilisateur ordinaire sur `/users/` |
| **404 Not Found** | Ressource inexistante **ou masquée** | Brouillon d'un autre auteur |
| **405 Method Not Allowed** | Verbe non exposé | `PUT /users/1/` |
| **409 Conflict** | Conflit d'état (exception métier) | Stock insuffisant (variante) |
| **415 / 406** | Format d'entrée / de sortie non géré | Voir ci-dessus |
| **429 Too Many Requests** | Throttling | Brute force sur `/login/` |

> **401 ou 403 ?** DRF renvoie **401** quand l'authentification a échoué ou manque **et** que le premier authenticator de la liste fournit un en-tête `WWW-Authenticate` (`authenticate_header()` : c'est le cas de JWT, de `TokenAuthentication` et de `BasicAuthentication`). Sinon (typiquement `SessionAuthentication` en tête de liste), la réponse est **403**. D'où l'importance de l'**ordre** dans `DEFAULT_AUTHENTICATION_CLASSES`.

Retournez toujours un code explicite plutôt que de compter sur le défaut : `Response(serializer.data, status=status.HTTP_201_CREATED)`, et utilisez les constantes de `rest_framework.status`.

## Sérialiseurs

Un **sérialiseur** convertit **objets ↔ JSON** et **valide** les entrées (rôle comparable à celui d'un formulaire pour une API).

- **Sérialisation** (objet → données JSON) : `ArticleSerializer(article).data`.
- **Désérialisation** (JSON → données validées) : `ArticleSerializer(data=request.data)`, puis `is_valid()` et `serializer.save()`.

```mermaid
flowchart LR
    subgraph Entrée
      J1[JSON reçu] --> ID["to_internal_value()<br/>conversion + validators"]
      ID --> VF["validate_champ()"]
      VF --> VG["validate()"]
      VG --> VD[validated_data]
    end
    VD --> SV["save() → create() / update()"]
    SV --> M[(Modèle)]
    M --> TR["to_representation()"]
    TR --> J2[".data → JSON"]
```

### `Serializer` ou `ModelSerializer` ?

| | `Serializer` | `ModelSerializer` |
| --- | --- | --- |
| Champs | Tous déclarés à la main | **Générés** depuis le modèle (types, `max_length`, `choices`…) |
| Validateurs | À écrire | `UniqueValidator`, `UniqueTogetherValidator`… déduits du modèle |
| `create()` / `update()` | À écrire | Fournis (non adaptés aux relations imbriquées) |
| Usage | Données qui ne sont pas un modèle (connexion, changement de mot de passe) | Ressources du modèle (article, produit) |

### Déclaration des champs et options

```python
from rest_framework import serializers

class DemoSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)            # sortie uniquement
    nom = serializers.CharField()                            # obligatoire
    resume = serializers.CharField(required=False)           # facultatif : absent du résultat s'il n'est pas envoyé
    note = serializers.IntegerField(default=0)               # valeur par défaut (implique « non obligatoire »)
    parent = serializers.IntegerField(allow_null=True)       # obligatoire, mais peut valoir null
    mot_de_passe = serializers.CharField(write_only=True)    # entrée uniquement : jamais renvoyé
```

| Option | Effet |
| --- | --- |
| `required=True/False` | Le champ doit être présent dans l'entrée (ignoré en `partial=True`) |
| `default=…` | Valeur utilisée si absent ; rend le champ non obligatoire |
| `allow_null=True` | Accepte `null` (distinct de « absent ») |
| `allow_blank=True` | `CharField` : accepte `""` |
| `read_only=True` | Sortie seulement ; **ignoré en entrée** |
| `write_only=True` | Entrée seulement ; absent de la sortie |
| `source="a.b"` | Chemin d'attribut sur l'objet (`source="auteur.email"`) |
| `validators=[…]` | Validateurs supplémentaires |

Résultats réels (`is_valid()` puis `validated_data` ou `errors`) :

| Entrée | Résultat |
| --- | --- |
| `{"nom": "A", "parent": None, "mot_de_passe": "x"}` | Valide → `{'nom': 'A', 'note': 0, 'parent': None, 'mot_de_passe': 'x'}` |
| idem + `"id": 5, "inconnu": 1, "note": "7"` | Valide → `id` et `inconnu` **ignorés**, `note` converti en `7` |
| `{}` | `nom`, `parent`, `mot_de_passe` : *This field is required.* |
| `{"nom": None, "parent": "abc", …}` | `nom` : *may not be null* ; `parent` : *A valid integer is required.* |
| `{"nom": "A"}` avec `partial=True` | Valide → seul `nom` est présent (comportement du `PATCH`) |

> **`PUT` et `PATCH`.** `PUT` exige **tous** les champs obligatoires ; `PATCH` utilise `partial=True` et n'exige rien. Les vues génériques gèrent cela seules.

### Le sérialiseur de l'article

```python
# apps/blog/serializers.py
from django.utils import timezone
from rest_framework import serializers
from .models import Article, Categorie, Commentaire

class ArticleSerializer(serializers.ModelSerializer):
    auteur = serializers.StringRelatedField(read_only=True)
    categories = serializers.SlugRelatedField(slug_field="slug", many=True, queryset=Categorie.objects.all(), required=False)
    nb_commentaires = serializers.IntegerField(read_only=True)       # annotation du QuerySet

    class Meta:
        model = Article
        fields = ["id", "titre", "slug", "contenu", "auteur", "categories", "statut", "publie_le", "nb_commentaires"]
        read_only_fields = ["id", "publie_le"]
        validators = []          # voir l'encadré « unique_for_date » ci-dessous

    def validate_titre(self, value: str) -> str:                     # validation d'un champ
        if len(value) < 5:
            raise serializers.ValidationError("Titre trop court.")
        return value

    def validate_statut(self, value):                                # règle métier : qui peut publier ?
        user = self.context["request"].user
        if value == Article.Statut.PUBLIE and not (user.is_staff or user.has_perm("blog.publish_article")):
            raise serializers.ValidationError("Vous n'avez pas le droit de publier : utilisez le statut « brouillon ».")
        return value

    def validate(self, attrs):                                       # validation globale (plusieurs champs)
        statut = attrs.get("statut", getattr(self.instance, "statut", None))
        contenu = attrs.get("contenu", getattr(self.instance, "contenu", ""))
        if statut == Article.Statut.PUBLIE and not contenu:
            raise serializers.ValidationError("Contenu requis pour publier.")
        return attrs
```

- **Ordre de validation** : conversion du type et validateurs du champ → `validate_<champ>()` → `validate()`. Les erreurs de chaque étape sont **agrégées** par champ (`non_field_errors` pour `validate()`).
- **`self.context`** : dictionnaire transmis aux sérialiseurs par les vues génériques (`request`, `view`, `format`). Hors vue générique, passez-le : `ArticleSerializer(obj, context={"request": request})`.
- **`validate()` en `PATCH`** : un champ absent de `attrs` n'est pas « vide » ; on retombe sur `self.instance` (d'où `getattr(self.instance, …)`).
- `nb_commentaires` est calculé par **annotation** dans la vue : on évite une requête par objet.

> **Erreur fréquente — `unique_for_date`.** Le modèle déclare `slug = SlugField(unique_for_date="publie_le")`. `ModelSerializer` génère alors un `UniqueForDateValidator` qui **exige `slug` et `publie_le`** dans l'entrée, y compris pour un `PATCH` (réponse `400 This field is required`). Solution : `validators = []` dans `Meta` et refaire la vérification dans `validate()` (fichier complet du projet). Le même raisonnement vaut pour tout `unique_together` / `UniqueConstraint` : lisez les validateurs générés (`print(repr(serializer))`).

### Valider, enregistrer, gérer les erreurs

```python
serializer = ArticleSerializer(data=request.data, context={"request": request})
serializer.is_valid(raise_exception=True)     # lève ValidationError → 400 automatique via le gestionnaire d'exceptions
article = serializer.save(auteur=request.user) # save(**kwargs) FUSIONNE ces valeurs dans validated_data
return Response(ArticleSerializer(article).data, status=201)
```

| Élément | Rôle |
| --- | --- |
| `is_valid()` | Lance la validation ; renvoie `True`/`False` ; **obligatoire avant** `validated_data`, `errors`, `save()` |
| `validated_data` | Données nettoyées et typées (disponibles après `is_valid()`) |
| `initial_data` | Données brutes reçues (non fiables) |
| `errors` | `{champ: [messages]}`, `{}` si valide |
| `raise_exception=True` | Lève `serializers.ValidationError` ; DRF répond `400` avec `errors` |
| `save()` | Appelle `create()` (pas d'instance) ou `update()` (instance fournie) |
| `serializer.data` | Représentation de sortie (après `save()` : de l'objet enregistré) |

`ValidationError` se lève dans `validate_*`, `validate()`, ou dans une vue ; elle accepte un message, une liste ou un dictionnaire `{champ: message}`. Pour une liste (`many=True`), les erreurs sont **indexées par position** : `{"erreur": {"details": {1: {"nom": ["This field may not be blank."]}}}}`.

### `create()`, `update()`, `to_representation()`, `to_internal_value()`

Un `Serializer` simple doit écrire `create()` et `update()` ; `save()` choisit lequel appeler :

```python
class CategoriePlain(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nom = serializers.CharField(max_length=100)
    slug = serializers.SlugField()

    def create(self, validated_data):
        return Categorie.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.nom = validated_data.get("nom", instance.nom)
        instance.slug = validated_data.get("slug", instance.slug)
        instance.save()
        return instance
```

`to_internal_value()` (JSON → Python) et `to_representation()` (Python → JSON) sont les deux extrémités de la conversion. On les surcharge pour des **champs personnalisés** ou pour enrichir la sortie :

```python
from rest_framework import serializers

# ─── 3. to_representation / to_internal_value ───
class UppercaseSlugField(serializers.Field):
    def to_internal_value(self, data):                    # JSON → Python (entrée)
        if not isinstance(data, str):
            raise serializers.ValidationError("Chaîne attendue.")
        return data.strip().lower()

    def to_representation(self, value):                   # Python → JSON (sortie)
        return value.upper()


class ArticleSummarySerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    slug = UppercaseSlugField()                           # champ personnalisé, utilisé comme n'importe quel autre

    def to_representation(self, instance):                # on enrichit la sortie par défaut
        data = super().to_representation(instance)
        data["url"] = f"/blog/{instance.pk}/"
        return data
```

Une entrée `"  Mon-Slug "` devient `"mon-slug"` en base ; l'objet de slug `mon-slug` est rendu `"MON-SLUG"` avec une clé `url` ajoutée.

### Plusieurs objets : `many=True`

```python
ArticleSerializer(Article.objects.all(), many=True).data   # liste de dictionnaires
```

`many=True` enveloppe le sérialiseur dans un **`ListSerializer`**. En écriture, `ArticleSerializer(data=[…], many=True)` valide chaque élément (voir « Opérations en masse »).

### Relations

```python
class Four(serializers.ModelSerializer):
    pk_ = serializers.PrimaryKeyRelatedField(source="auteur", read_only=True)
    str_ = serializers.StringRelatedField(source="auteur")
    slug_ = serializers.SlugRelatedField(source="categories", slug_field="slug", many=True, read_only=True)
# → {'pk_': 1, 'str_': 'alice@exemple.fr', 'slug_': ['python']}
```

| Champ | Sortie | Écriture | Quand |
| --- | --- | --- | --- |
| `PrimaryKeyRelatedField` | `1` | Oui (`queryset=` obligatoire sinon `read_only`) | Défaut de `ModelSerializer`, simple et léger |
| `StringRelatedField` | `str(objet)` | **Non** (lecture seule) | Affichage (`auteur` → e-mail) |
| `SlugRelatedField` | Un champ unique (`"python"`) | Oui | Identifiant lisible (catégories) |
| `HyperlinkedRelatedField` | URL absolue | Oui | API « hypermédia » ; **exige `request`** dans le contexte |
| Sérialiseur imbriqué | Objet complet | Seulement avec `create()`/`update()` écrits à la main | Détails (commentaires d'un article) |

`HyperlinkedRelatedField` a besoin du **nom de route** (avec l'espace de noms du versionnement) :

```python
class ArticleLink(serializers.HyperlinkedModelSerializer):
    auteur = serializers.HyperlinkedRelatedField(view_name="v1:user-detail", read_only=True)
    categories = serializers.HyperlinkedRelatedField(view_name="v1:categorie-detail", lookup_field="slug", many=True, read_only=True)
    class Meta:
        model = Article
        fields = ["url", "titre", "auteur", "categories"]
        extra_kwargs = {"url": {"view_name": "v1:article-detail"}}
# {"url": "http://…/api/v1/articles/1/", "titre": "Apprendre DRF", "auteur": "http://…/api/v1/users/1/",
#  "categories": ["http://…/api/v1/categories/python/"]}
```

### Sérialiseurs imbriqués (lecture)

```python
class ArticleDetailSerializer(ArticleSerializer):
    """Lecture d'un article : catégories et commentaires validés imbriqués (objets complets)."""
    categories = CategorieSerializer(many=True, read_only=True)
    commentaires = CommentaireSerializer(many=True, read_only=True, source="commentaires_valides")

    class Meta(ArticleSerializer.Meta):
        fields = ArticleSerializer.Meta.fields + ["commentaires", "cree_le", "modifie_le"]
```

```json
{"id": 1, "titre": "Apprendre DRF", "auteur": "alice@exemple.fr",
 "categories": [{"id": 1, "nom": "Python", "slug": "python"}],
 "commentaires": [{"id": 1, "article": 1, "auteur": "bob@exemple.fr", "texte": "Bravo", "cree_le": "…", "valide": true}]}
```

`source="commentaires_valides"` désigne un attribut alimenté par `Prefetch(..., to_attr="commentaires_valides")` dans la vue : seuls les commentaires **validés** sont exposés, sans requête supplémentaire par article.

### Relations imbriquées en **écriture** : l'exemple de la commande

DRF **refuse** d'écrire seul un sérialiseur imbriqué (`raise_errors_on_nested_writes`) : le comportement (créer ? mettre à jour ? supprimer ?) est ambigu. On écrit `create()` (et `update()` si besoin) soi-même, **dans une transaction**.

```python
# apps/boutique/serializers.py
from decimal import Decimal

from django.db import transaction
from rest_framework import serializers

from .models import Commande, LigneCommande, Produit


class ProduitSerializer(serializers.ModelSerializer):
    prix_ttc = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)   # GeneratedField : déclaré explicitement

    class Meta:
        model = Produit
        fields = ["id", "nom", "prix_ht", "tva", "prix_ttc", "quantite", "metadonnees", "image"]
        read_only_fields = ["id"]

    def validate_prix_ht(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le prix doit être strictement positif.")
        return value

    def validate_image(self, image):
        if image.size > 2 * 1024 * 1024:
            raise serializers.ValidationError("Image trop lourde (2 Mo maximum).")
        return image


class LigneCommandeSerializer(serializers.ModelSerializer):
    produit_nom = serializers.CharField(source="produit.nom", read_only=True)

    class Meta:
        model = LigneCommande
        fields = ["produit", "produit_nom", "quantite", "prix_unitaire_ht"]
        read_only_fields = ["prix_unitaire_ht"]               # le prix vient de la base, jamais du client
        extra_kwargs = {"quantite": {"min_value": 1}}


class CommandeSerializer(serializers.ModelSerializer):
    client = serializers.StringRelatedField(read_only=True)
    lignes = LigneCommandeSerializer(many=True)                # sérialiseur imbriqué, en lecture ET en écriture
    total_ttc = serializers.SerializerMethodField()

    class Meta:
        model = Commande
        fields = ["id", "client", "statut", "cree_le", "lignes", "total_ttc"]
        read_only_fields = ["id", "statut", "cree_le"]

    def get_total_ttc(self, obj) -> str:
        total = sum((l.prix_unitaire_ht * (1 + l.produit.tva) * l.quantite for l in obj.lignes.all()), Decimal("0"))
        return str(total.quantize(Decimal("0.01")))

    def validate_lignes(self, lignes):
        if not lignes:
            raise serializers.ValidationError("Une commande doit contenir au moins une ligne.")
        ids = [ligne["produit"].pk for ligne in lignes]
        if len(ids) != len(set(ids)):
            raise serializers.ValidationError("Un produit ne peut apparaître qu'une seule fois.")
        return lignes

    def create(self, validated_data):                          # DRF refuse d'écrire un imbriqué tout seul : on le fait ici
        lignes_data = validated_data.pop("lignes")
        with transaction.atomic():                             # tout ou rien : commande + lignes + stock
            commande = Commande.objects.create(client=self.context["request"].user)
            produits = Produit.objects.select_for_update().in_bulk([l["produit"].pk for l in lignes_data])
            lignes = []
            for item in lignes_data:
                produit = produits[item["produit"].pk]
                if produit.quantite < item["quantite"]:
                    raise serializers.ValidationError({"lignes": f"Stock insuffisant pour « {produit.nom} »."})
                produit.quantite -= item["quantite"]
                lignes.append(LigneCommande(commande=commande, produit=produit,
                                            quantite=item["quantite"], prix_unitaire_ht=produit.prix_ht))
            Produit.objects.bulk_update(produits.values(), ["quantite"])
            LigneCommande.objects.bulk_create(lignes)
        return commande
```

Points d'attention :

- `prix_unitaire_ht` est **en lecture seule** : le client ne choisit jamais le prix ; on copie `produit.prix_ht` au moment de la commande (le prix historique reste figé).
- `statut` est en lecture seule : le client ne peut pas créer une commande « payée ».
- `prix_ttc` du produit est une `GeneratedField` : on la **déclare explicitement** (`DecimalField(read_only=True)`), car `ModelSerializer` ne devine pas toujours ce type de champ.
- `transaction.atomic()` + `raise ValidationError` : l'exception sort du bloc, donc **commande, lignes et décrément de stock sont annulés** ensemble (testé). `select_for_update()` verrouille les lignes de produits sous PostgreSQL pour éviter une survente concurrente (sans effet sous SQLite).

Requête et réponse :

```http
POST /api/v1/commandes/
Authorization: Bearer <access>
Content-Type: application/json

{"lignes": [{"produit": 1, "quantite": 2}]}
```

```json
{"id": "68c1cdf0-3700-4040-b615-bcbe0b8fca89", "client": "alice@exemple.fr", "statut": "panier",
 "cree_le": "2026-12-02T05:50:43.860062Z",
 "lignes": [{"produit": 1, "produit_nom": "Clavier", "quantite": 2, "prix_unitaire_ht": "50.00"}],
 "total_ttc": "120.00"}
```

> **Modifier des lignes imbriquées.** Stratégies courantes : (1) interdire (notre choix : une commande évolue par des **actions**), (2) remplacer toutes les lignes (`instance.lignes.all().delete()` puis recréer), (3) exposer une sous-ressource `/commandes/{id}/lignes/`. Choisissez la plus simple qui respecte le métier.

### Sérialiseurs selon l'action, et sérialiseurs dynamiques

Un seul sérialiseur ne convient pas toujours : la **liste** est légère, le **détail** imbriqué, l'**écriture** plus stricte.

```python
def get_serializer_class(self):
    if self.action == "retrieve":
        return ArticleDetailSerializer
    if self.action == "archiver":
        return BulkArchiveSerializer
    return ArticleSerializer
```

Un **sérialiseur dynamique** laisse le client choisir les champs (`?fields=id,titre`) :

```python
# ─── 2. Sérialiseur dynamique : le client choisit les champs (?fields=id,titre) ───
from rest_framework import serializers
from apps.blog.models import Article


class DynamicFieldsMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        request = self.context.get("request")
        wanted = request.query_params.get("fields") if request else None
        if wanted:
            allowed = set(wanted.split(","))
            for name in set(self.fields) - allowed:       # on retire les champs non demandés
                self.fields.pop(name)


class ArticleLightSerializer(DynamicFieldsMixin, serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ["id", "titre", "slug", "statut"]
```

### Fichiers et images

`FileField` / `ImageField` (Pillow requis) se reçoivent en **`multipart/form-data`** ; la vue doit donc accepter `MultiPartParser` (présent par défaut).

```python
class ProduitSerializer(serializers.ModelSerializer):
    def validate_image(self, image):
        if image.size > 2 * 1024 * 1024:
            raise serializers.ValidationError("Image trop lourde (2 Mo maximum).")
        return image
```

```bash
curl -X POST http://localhost:8000/api/v1/produits/ -H "Authorization: Bearer $ACCESS" \
     -F nom=Souris -F prix_ht=20.00 -F image=@souris.png
```

`ImageField` **vérifie avec Pillow** que le fichier est une vraie image (un faux `.png` est rejeté en `400`, testé). Ne vous fiez jamais au `Content-Type` ou à l'extension annoncés. Passez `request` dans le contexte pour obtenir une **URL absolue** ; en production, servez les médias par le serveur web ou un stockage objet, et limitez la taille côté serveur web (`client_max_body_size`).

### Protection contre le *mass assignment*

> **Définition — mass assignment.** Faille où le client envoie des champs qu'il ne devrait pas pouvoir écrire (`is_staff`, `auteur`, `prix_unitaire_ht`, `statut`) et où le serveur les affecte aveuglément au modèle.

| Mesure | Exemple dans le projet |
| --- | --- |
| **Liste blanche** `fields = […]` (jamais `"__all__"` sur un modèle sensible, `exclude` fragile) | `RegisterSerializer` : `email`, `nom_complet`, `password` ; pas de `is_staff` |
| `read_only_fields` / `read_only=True` | `id`, `publie_le`, `statut` de la commande, `prix_unitaire_ht` |
| Valeurs **imposées par le serveur** dans `perform_create()` | `serializer.save(auteur=request.user)` |
| **Sérialiseurs distincts** par rôle | `UserSerializer` (public) / `UserAdminSerializer` / `MeUpdateSerializer` |
| Validation métier de valeurs sensibles | `validate_statut` : publier exige une permission |

Les tests le vérifient : un `POST` avec `"is_staff": true` ou `"auteur": <autre id>` **ne change rien**.

## Authentification complète avec DRF

### Les concepts à ne pas confondre

| Notion | Question posée | Où dans DRF | Échec |
| --- | --- | --- | --- |
| **Identification** | « Qui prétend appeler ? » (e-mail, identifiant, jeton présenté) | Lecture de l'en-tête / du cookie par un *authenticator* | — |
| **Authentification** | « Cette identité est-elle prouvée ? » (mot de passe, signature du jeton) | `authentication_classes` → `request.user`, `request.auth` | **401** (ou 403 en session) |
| **Autorisation** | « Cette personne a-t-elle le droit ? » | `permission_classes`, `get_queryset()` | **403** (ou 404 pour masquer) |
| **Permission** | Une règle d'autorisation concrète (`IsAdminUser`, « propriétaire de l'article ») | Classes `BasePermission` | 403 |
| **Session** | État **côté serveur** lié à un cookie `sessionid` | `SessionAuthentication` | 403 sans CSRF valide |
| **Jeton opaque** | Chaîne aléatoire **stockée en base**, cherchée à chaque requête | `TokenAuthentication` | 401 |
| **JWT** | Jeton **signé et autoporteur** : l'identité est dans le jeton, vérifiée par signature | `JWTAuthentication` (Simple JWT) | 401 |

> **Règle d'or.** L'authentification dit *qui*, l'autorisation dit *quoi*. Une vue sans permission explicite hérite de `DEFAULT_PERMISSION_CLASSES`. DRF exécute **toujours** l'authentification **avant** les permissions : sans authentification réussie, `request.user` est `AnonymousUser` et la permission tranche (401/403).

### Comment DRF authentifie

Chaque classe de `authentication_classes` est essayée **dans l'ordre** :

- elle renvoie `None` → « ce n'est pas mon schéma », on passe à la suivante ;
- elle renvoie un couple `(user, auth)` → authentification réussie, on s'arrête ;
- elle lève `AuthenticationFailed` → échec immédiat (401), on ne teste pas les suivantes.

Si aucune ne réussit, `request.user` est `AnonymousUser` et `request.auth` vaut `None`.

### Les cinq mécanismes

| | `BasicAuthentication` | `SessionAuthentication` | `TokenAuthentication` | `JWTAuthentication` | `BaseAuthentication` (sur mesure) |
| --- | --- | --- | --- | --- | --- |
| Fournisseur | DRF | DRF | DRF (`rest_framework.authtoken`) | **Simple JWT** (tiers) | Vous |
| Justificatif | `Authorization: Basic base64(e-mail:mdp)` à **chaque** requête | Cookie `sessionid` (+ en-tête CSRF) | `Authorization: Token <clé>` | `Authorization: Bearer <jwt>` | Au choix (clé d'API…) |
| État serveur | Aucun (le mot de passe est revérifié) | **Session en base/cache** | **Une ligne `Token` en base** | Aucun pour l'accès (option : liste noire) | Au choix |
| Expiration | — | Durée de session | **Aucune native** | **Oui** (accès court) | Au choix |
| Révocation | Changer le mot de passe | Supprimer la session | Supprimer le jeton | Liste noire du *refresh* ; l'accès expire seul | Au choix |
| `401` renvoyé ? | Oui | **Non (403)** | Oui | Oui | Si `authenticate_header()` est défini |
| Usage | Scripts, tests, outils internes **en HTTPS** | Navigateur du même site, API navigable | Scripts, services simples | **Mobile, SPA, multi-domaines** | Intégrations spécifiques |

**Configuration des quatre premiers :**

```python
REST_FRAMEWORK = {"DEFAULT_AUTHENTICATION_CLASSES": [
    "rest_framework_simplejwt.authentication.JWTAuthentication",      # clients API
    "rest_framework.authentication.SessionAuthentication",            # API navigable / SPA même site
]}
# TokenAuthentication : ajouter "rest_framework.authtoken" aux INSTALLED_APPS, migrer, puis
# path("api-token-auth/", rest_framework.authtoken.views.obtain_auth_token)
```

- `BasicAuthentication` envoie le mot de passe **à chaque requête** : réservez-le à HTTPS et aux outils.
- `SessionAuthentication` **applique le CSRF** pour les méthodes non sûres des utilisateurs authentifiés par cookie ; elle n'a pas d'`authenticate_header`, d'où le `403`.
- `TokenAuthentication` n'a ni expiration ni rotation : un jeton volé reste valable jusqu'à sa suppression. Pour tout usage public, préférez JWT.
- Mettez **JWT en premier** : une réponse `401` avec `WWW-Authenticate: Bearer realm="api"` est ce qu'attendent les clients.

**Authentification sur mesure** (clé d'API interne, vérifiée et testée) :

```python
# ─── 1. Authentification personnalisée : clé d'API dans un en-tête X-API-Key ───
from django.conf import settings
from rest_framework import authentication, exceptions
from django.contrib.auth import get_user_model


class ApiKeyAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        key = request.headers.get("X-API-Key")
        if not key:
            return None                                   # « pas mon affaire » : on passe à la classe suivante
        if key != settings.INTERNAL_API_KEY:
            raise exceptions.AuthenticationFailed("Clé d'API invalide.")   # 401
        user = get_user_model().objects.get(email=settings.INTERNAL_API_USER)
        return (user, None)                               # (request.user, request.auth)

    def authenticate_header(self, request):
        return "X-API-Key"                                # présent → les échecs renvoient 401 (et non 403)
```

```python
class InternalReportView(APIView):
    authentication_classes = [ApiKeyAuthentication]
    permission_classes = [IsAuthenticated]
```

```bash
curl -H "X-API-Key: <clé>" http://localhost:8000/api/v1/rapports/    # 200 ; clé fausse → 401 ; sans en-tête → 401 (IsAuthenticated)
```

Comparez les clés avec `hmac.compare_digest` en production (temps constant) et stockez-les **hachées** ; l'exemple est volontairement minimal.

### JWT avec Simple JWT : principe

Un JWT est `en-tête.charge.signature` (Base64URL). La **charge** (*claims*) d'un jeton d'accès Simple JWT contient notamment :

| Claim | Sens |
| --- | --- |
| `token_type` | `access` ou `refresh` : un *refresh* **ne peut pas** servir d'accès (testé) |
| `exp` / `iat` | Expiration / émission (timestamps) |
| `jti` | Identifiant unique du jeton (sert à la liste noire) |
| `user_id` | Identifiant de l'utilisateur (`USER_ID_CLAIM`) |

> **Un JWT est signé, pas chiffré.** N'importe qui peut **lire** la charge (décodage Base64) ; seul le détenteur de la clé peut la **modifier**. N'y mettez ni mot de passe, ni donnée sensible.

| | Access token | Refresh token |
| --- | --- | --- |
| Rôle | Prouve l'identité à **chaque appel** d'API | Sert **uniquement** à obtenir un nouvel access token |
| Durée | **Courte** (nous : 15 min ; défaut Simple JWT : 5 min) | **Longue** (nous : 7 jours ; défaut : 1 jour) |
| Où l'envoyer | En-tête `Authorization: Bearer` à chaque requête | **Seulement** vers `/auth/token/refresh/` et `/auth/logout/` |
| Révocable ? | Non (expire seul) | **Oui** (liste noire) |

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    participant DB as Base (token_blacklist)
    C->>A: POST /auth/login/ {email, password}
    A->>DB: OutstandingToken(refresh #1)
    A-->>C: 200 {access, refresh #1, user}
    C->>A: GET /articles/ + Bearer access
    A-->>C: 200
    Note over C,A: après 15 min : access expiré
    C->>A: GET /auth/me/ + Bearer access expiré
    A-->>C: 401 token_not_valid
    C->>A: POST /auth/token/refresh/ {refresh #1}
    A->>DB: refresh #1 → BlacklistedToken
    A->>DB: OutstandingToken(refresh #2)
    A-->>C: 200 {access, refresh #2}
    C->>A: POST /auth/logout/ {refresh #2}
    A->>DB: refresh #2 → BlacklistedToken
    A-->>C: 204
    C->>A: POST /auth/token/refresh/ {refresh #2}
    A-->>C: 401 Token is blacklisted
```

### Installation et configuration

```bash
uv add djangorestframework-simplejwt
python manage.py migrate        # crée OutstandingToken / BlacklistedToken
```

```python
# settings.py
from datetime import timedelta

INSTALLED_APPS += ["rest_framework_simplejwt", "rest_framework_simplejwt.token_blacklist"]

REST_FRAMEWORK["DEFAULT_AUTHENTICATION_CLASSES"] = ["rest_framework_simplejwt.authentication.JWTAuthentication"]

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,         # chaque /token/refresh/ renvoie un NOUVEAU refresh
    "BLACKLIST_AFTER_ROTATION": True,      # …et met l'ancien sur liste noire (défaut : False)
    "UPDATE_LAST_LOGIN": True,             # met à jour last_login à la connexion (défaut : False)
    "AUTH_HEADER_TYPES": ("Bearer",),
}
```

| Réglage | Défaut | Notre choix et raison |
| --- | --- | --- |
| `ACCESS_TOKEN_LIFETIME` | 5 min | 15 min : compromis entre sécurité et nombre de renouvellements |
| `REFRESH_TOKEN_LIFETIME` | 1 jour | 7 jours : « rester connecté » une semaine |
| `ROTATE_REFRESH_TOKENS` | `False` | **`True`** : un refresh ne sert qu'une fois |
| `BLACKLIST_AFTER_ROTATION` | **`False`** (depuis la 5.3) | **`True`** : sans lui, la rotation n'invalide rien |
| `UPDATE_LAST_LOGIN` | `False` | `True` : utile pour l'audit (un `UPDATE` par connexion) |
| `SIGNING_KEY` | `SECRET_KEY` | Une clé **dédiée** en production (voir « Sécurité ») |
| `ALGORITHM` | `HS256` | Suffisant ; `RS256`/`EdDSA` si d'autres services vérifient les jetons |
| `USER_AUTHENTICATION_RULE` | rejette les comptes **inactifs** | Conservez : un compte désactivé perd l'accès immédiatement (testé) |

> **Pas de session ici** : avec JWT, `request.user` est reconstruit à chaque requête depuis le claim `user_id` (une requête SQL), puis `is_active` est vérifié.

### Les vues fournies et leurs routes

| Vue Simple JWT | Route de notre projet | Entrée | Sortie |
| --- | --- | --- | --- |
| `TokenObtainPairView` (étendue en `LoginView`) | `POST /api/v1/auth/login/` | `email`, `password` | `access`, `refresh`, `user` |
| `TokenRefreshView` | `POST /api/v1/auth/token/refresh/` | `refresh` | `access` (+ nouveau `refresh` si rotation) |
| `TokenVerifyView` | `POST /api/v1/auth/token/verify/` | `token` | `{}` (200) si valide, sinon 401 |
| `TokenBlacklistView` | *(remplacée par `LogoutView`)* | `refresh` | `{}` |

Le champ d'identification s'appelle **`email`** (et non `username`) parce que Simple JWT lit `USERNAME_FIELD` de votre modèle `Utilisateur`.

### Connexion, utilisation, renouvellement, déconnexion : en pratique

```http
POST /api/v1/auth/login/
Content-Type: application/json

{"email": "alice@exemple.fr", "password": "Sup3r-Mot-de-passe!"}
```

```json
{"refresh": "eyJhbGciOiJI…", "access": "eyJhbGciOiJI…",
 "user": {"id": 1, "email": "alice@exemple.fr", "nom_complet": "Alice Martin",
          "date_inscription": "2026-12-02T05:50:41.975698Z", "role": "user"}}
```

```http
GET /api/v1/auth/me/
Authorization: Bearer eyJhbGciOiJI…
```

L'en-tête est **`Authorization: Bearer <access>`** (le mot `Bearer` = « porteur » : quiconque porte le jeton est cru). Sans lui, ou avec un jeton invalide :

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer realm="api"

{"erreur": {"code": 401, "details": {"detail": "Authentication credentials were not provided."}}}
```
```json
{"erreur": {"code": 401, "details": {"detail": "Given token not valid for any token type", "code": "token_not_valid",
  "messages": [{"token_class": "AccessToken", "token_type": "access", "message": "Token is invalid"}]}}}
```

Renouvellement avec rotation :

```http
POST /api/v1/auth/token/refresh/
{"refresh": "<refresh #1>"}
```
```json
{"access": "eyJhbGciOiJI…", "refresh": "eyJhbGciOiJI…"}
```

Rejouer l'**ancien** refresh : `401 {"detail": "Token is blacklisted", "code": "token_not_valid"}`.

### 401 ou 403 : le diagnostic

| Symptôme | Cause probable | Solution |
| --- | --- | --- |
| `401 Authentication credentials were not provided` | En-tête absent ou mal orthographié (`Bearer` oublié, `Token` au lieu de `Bearer`) | Envoyer `Authorization: Bearer <access>` |
| `401 token_not_valid` + « expired » | Access token expiré | Appeler `/token/refresh/`, puis rejouer |
| `401 token_not_valid` sur une **route publique** | Un jeton périmé est envoyé à une route `AllowAny` | `authentication_classes = []` sur les routes publiques (inscription, connexion) ; côté client, ne pas joindre le jeton |
| `401` avec un *refresh* en `Authorization` | Mauvais type de jeton | N'envoyer que l'**access** |
| `401` pour un utilisateur qui existait | Compte désactivé (`is_active=False`) | Normal : règle d'authentification de Simple JWT |
| `403 You do not have permission…` | Authentifié mais permission refusée | Vérifier rôle/propriété (chapitre Permissions) |
| `403 CSRF Failed` | `SessionAuthentication` + `POST` sans jeton CSRF | Utiliser JWT, ou envoyer `X-CSRFToken` |

### Révocation : ce que la liste noire peut et ne peut pas faire

- Avec `token_blacklist`, chaque **refresh** émis est enregistré (`OutstandingToken`) ; le mettre en liste noire (`BlacklistedToken`) le rend inutilisable pour `/token/refresh/`.
- Un **access token déjà émis reste valide jusqu'à son expiration** : il n'y a pas de consultation de la base à chaque requête (c'est le principe du JWT « sans état »). Notre test `test_access_token_survives_logout_until_expiry` documente cette limite.
- Conséquences : durée d'accès **courte** (15 min), et pour une révocation immédiate (vol de compte, changement de mot de passe) on combine : liste noire de tous les refresh de l'utilisateur, désactivation du compte (`is_active` est vérifié à chaque requête) ou, si nécessaire, une vérification du `jti` dans un cache/une base par une classe d'authentification personnalisée (au prix de l'état serveur).
- Purge : `python manage.py flushexpiredtokens` supprime les jetons expirés (à planifier).

### JWT ou session Django ?

| Critère | Session + cookie | JWT |
| --- | --- | --- |
| État serveur | Oui (table/cache de sessions) | Non pour l'accès ; oui pour la liste noire |
| Révocation immédiate | **Simple** (supprimer la session) | **Difficile** (expiration, liste noire) |
| Transport | Cookie automatique (**CSRF** à gérer) | En-tête manuel (pas de CSRF) |
| Clients | Navigateur du même site | Mobile, SPA, autre domaine, services |
| Passage à l'échelle | Magasin de sessions partagé | Vérification locale par signature |
| Risque principal | CSRF | **Vol du jeton** (XSS si stocké en JavaScript) |

### Stockage et protection des jetons côté client

Le sujet détaillé (`localStorage`, cookies, CORS) est traité dans la section suivante « Authentification des API : JWT et alternatives ». Retenez les règles :

- **Access token** : en **mémoire** (variable JavaScript) ; il disparaît au rechargement, d'où un *refresh* silencieux.
- **Refresh token** : idéalement dans un cookie **`HttpOnly; Secure; SameSite`** posé par votre serveur ; Simple JWT ne gère pas les cookies : écrivez des vues dédiées ou utilisez un paquet. `localStorage` est lisible par tout script injecté (**XSS**).
- **Mobile** : trousseau sécurisé de l'OS (Keychain, Keystore), jamais un fichier en clair.
- Toujours **HTTPS** ; ne **loguez jamais** un jeton (journaux, URL, rapports d'erreur) ; ne le passez pas en paramètre d'URL.

## Gestion des comptes : un CRUD d'utilisateurs par API

### Endpoints d'authentification ou endpoints de ressource ?

| | Endpoints d'**authentification** (`/auth/…`) | Endpoints **CRUD** (`/users/…`) |
| --- | --- | --- |
| Question | Comment **prouver et gérer ma propre identité** ? | Comment **administrer des comptes** ? |
| Nature | **Actions** (verbes : s'inscrire, se connecter, se déconnecter) | **Ressource** `utilisateur` (noms : liste, détail, modification) |
| Sujet | Toujours **l'utilisateur courant** (`/auth/me/`, pas d'identifiant) | **N'importe quel** utilisateur par `id` (réservé aux administrateurs) |
| Anonyme ? | Souvent (register, login, verify-email) | **Jamais** |
| Implémentation | `APIView`/génériques ciblées | `GenericViewSet` + routeur |

| Méthode et URL | Rôle | Permission | Succès | Erreurs |
| --- | --- | --- | --- | --- |
| `POST /api/v1/auth/register/` | Inscription | Public (throttle `register`) | 201 | 400 |
| `POST /api/v1/auth/verify-email/` | Activer le compte | Public | 200 | 400 |
| `POST /api/v1/auth/login/` | Connexion | Public (throttle `login`) | 200 | 401, 429 |
| `POST /api/v1/auth/token/refresh/` | Renouveler | Refresh valide | 200 | 401 |
| `POST /api/v1/auth/logout/` | Déconnexion | Refresh valide | 204 | 400 |
| `GET /api/v1/auth/me/` | Mon profil | Connecté | 200 | 401 |
| `PATCH /api/v1/auth/me/` | Modifier mon profil | Connecté | 200 | 400, 401 |
| `DELETE /api/v1/auth/me/` | Supprimer mon compte (logique) | Connecté, non admin | 204 | 403 |
| `POST /api/v1/auth/change-password/` | Changer le mot de passe | Connecté (throttle `password`) | 200 | 400 |
| `GET /api/v1/users/` | Lister (paginé, recherche, tri) | **Administrateur** | 200 | 401, 403 |
| `GET /api/v1/users/{id}/` | Consulter | Soi-même ou admin | 200 | 403, 404 |
| `PATCH /api/v1/users/{id}/` | Modifier | **Administrateur** | 200 | 400, 403 |
| `DELETE /api/v1/users/{id}/` | Désactiver | **Administrateur** (hors comptes admin) | 204 | 403 |

> **Choix de modèle.** Nous utilisons le modèle `Utilisateur(AbstractBaseUser, PermissionsMixin)` de la section « Authentification et autorisation » (connexion par **e-mail**, champs `email`, `nom_complet`, `is_active`, `is_staff`, `date_inscription`). **Aucun champ n'est ajouté** : le rôle est **déduit** — *admin* = `is_staff`, *éditeur* = membre du groupe `editeurs`, sinon *utilisateur*. Un compte « en attente de confirmation » ou « supprimé » est simplement `is_active=False`.

### Services partagés : e-mail de vérification, révocation, suppression logique

```python
# apps/comptes/services.py
from django.conf import settings
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.core.mail import send_mail
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken


class EmailVerificationTokenGenerator(PasswordResetTokenGenerator):
    """Jeton signé à usage unique : is_active et le mot de passe entrent dans l'empreinte : le lien meurt une fois le compte activé."""
    key_salt = "apps.comptes.EmailVerificationTokenGenerator"

    def _make_hash_value(self, user, timestamp):
        return f"{user.pk}{user.password}{user.email}{user.is_active}{timestamp}"


email_verification_token = EmailVerificationTokenGenerator()


def send_verification_email(user) -> None:
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = email_verification_token.make_token(user)
    link = f"{settings.FRONTEND_URL}/verify-email?uid={uid}&token={token}"
    send_mail(
        subject="Confirmez votre adresse e-mail",
        message=f"Bonjour,\n\nPour activer votre compte, ouvrez ce lien :\n{link}\n",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
    )


def revoke_all_refresh_tokens(user) -> None:
    """Met sur liste noire tous les refresh tokens encore valides de l'utilisateur."""
    pending = OutstandingToken.objects.filter(user=user, blacklistedtoken__isnull=True)
    BlacklistedToken.objects.bulk_create([BlacklistedToken(token=t) for t in pending], ignore_conflicts=True)


def soft_delete_user(user) -> None:
    """Suppression logique : le compte est désactivé et ne peut plus se connecter, les données restent."""
    user.is_active = False
    user.set_unusable_password()           # invalide aussi les anciens liens signés (empreinte du mot de passe)
    user.save(update_fields=["is_active", "password"])
    revoke_all_refresh_tokens(user)
```

- `EmailVerificationTokenGenerator` dérive de `PasswordResetTokenGenerator` (signé avec `SECRET_KEY`, expiration = `PASSWORD_RESET_TIMEOUT`). L'empreinte inclut `is_active` et le hash du mot de passe : **le lien est à usage unique** et meurt si le mot de passe change.
- `revoke_all_refresh_tokens` met en liste noire **tous** les refresh encore valides (déconnexion de tous les appareils).
- `soft_delete_user` : `is_active=False` + mot de passe **inutilisable** + révocation. La ligne reste en base (articles, commandes protégées par `PROTECT`, historique).
- L'e-mail utilise `send_mail` : en développement, le backend « console » l'affiche ; en production, configurez un vrai service d'envoi (réglage `MAILERS` de Django 6.1 ou `EMAIL_*`, voir la section « Configuration »).

### Sérialiseurs des comptes

```python
# apps/comptes/serializers.py
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError as DjangoValidationError
from django.contrib.auth.models import Group
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


def get_role(user) -> str:
    """Rôle métier déduit : administrateur (is_staff) > éditeur (groupe « editeurs ») > utilisateur."""
    if user.is_staff:
        return "admin"
    if user.groups.filter(name="editeurs").exists():
        return "editor"
    return "user"


def check_email_available(value: str, exclude_pk=None) -> str:
    """Unicité insensible à la casse (la contrainte en base est sur Lower(email))."""
    qs = User.objects.filter(email__iexact=value)
    if exclude_pk is not None:
        qs = qs.exclude(pk=exclude_pk)
    if qs.exists():
        raise serializers.ValidationError("Cette adresse e-mail est déjà utilisée.")
    return value


class UserSerializer(serializers.ModelSerializer):
    """Représentation publique d'un compte : jamais de mot de passe ni de drapeaux de privilèges."""
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "email", "nom_complet", "date_inscription", "role"]
        read_only_fields = fields

    def get_role(self, obj) -> str:
        return get_role(obj)


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, style={"input_type": "password"})
    password_confirm = serializers.CharField(write_only=True, style={"input_type": "password"})

    class Meta:
        model = User
        fields = ["email", "nom_complet", "password", "password_confirm"]     # liste blanche : pas de is_staff

    def validate_email(self, value):
        return check_email_available(User.objects.normalize_email(value))

    def validate(self, attrs):
        if attrs["password"] != attrs.pop("password_confirm"):
            raise serializers.ValidationError({"password_confirm": "Les mots de passe ne correspondent pas."})
        candidate = User(email=attrs["email"], nom_complet=attrs.get("nom_complet", ""))
        try:
            validate_password(attrs["password"], user=candidate)      # validateurs d'AUTH_PASSWORD_VALIDATORS
        except DjangoValidationError as exc:                           # → erreur DRF rattachée au champ « password »
            raise serializers.ValidationError({"password": exc.messages})
        return attrs

    def create(self, validated_data):
        # create_user hache le mot de passe ; le compte reste INACTIF jusqu'à la vérification de l'e-mail
        return User.objects.create_user(is_active=False, **validated_data)


class VerifyEmailSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()


class LoginSerializer(TokenObtainPairSerializer):
    """Simple JWT + informations utiles sur l'utilisateur dans la réponse."""

    def validate(self, attrs):
        data = super().validate(attrs)                  # authentifie, remplit self.user, génère refresh + access
        data["user"] = UserSerializer(self.user).data
        return data


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField(write_only=True)

    def validate_refresh(self, value):
        try:
            self.token = RefreshToken(value)             # vérifie signature, expiration et liste noire
        except TokenError:
            raise serializers.ValidationError("Jeton de rafraîchissement invalide ou expiré.")
        return value

    def save(self, **kwargs):
        self.token.blacklist()                           # nécessite l'application token_blacklist


class MeUpdateSerializer(serializers.ModelSerializer):
    current_password = serializers.CharField(write_only=True, required=False, style={"input_type": "password"})

    class Meta:
        model = User
        fields = ["email", "nom_complet", "current_password"]

    def validate_email(self, value):
        return check_email_available(User.objects.normalize_email(value), exclude_pk=self.instance.pk)

    def validate(self, attrs):
        password = attrs.pop("current_password", None)       # ne doit JAMAIS atteindre le modèle
        new_email = attrs.get("email")
        if new_email and new_email.lower() != self.instance.email.lower():
            if not password or not self.instance.check_password(password):
                raise serializers.ValidationError(
                    {"current_password": "Le mot de passe actuel est requis pour changer d'adresse e-mail."})
        return attrs


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    new_password_confirm = serializers.CharField(write_only=True)

    def validate_old_password(self, value):
        if not self.context["request"].user.check_password(value):
            raise serializers.ValidationError("Mot de passe actuel incorrect.")
        return value

    def validate(self, attrs):
        if attrs["new_password"] != attrs["new_password_confirm"]:
            raise serializers.ValidationError({"new_password_confirm": "Les mots de passe ne correspondent pas."})
        validate_password(attrs["new_password"], user=self.context["request"].user)   # lève une ValidationError Django, convertie en 400 par DRF
        return attrs


class UserAdminSerializer(serializers.ModelSerializer):
    """Vue administrateur : champs supplémentaires, mais is_staff / is_superuser restent en lecture seule."""
    role = serializers.SerializerMethodField()
    groups = serializers.SlugRelatedField(slug_field="name", many=True, queryset=Group.objects.all(), required=False)

    class Meta:
        model = User
        fields = ["id", "email", "nom_complet", "is_active", "is_staff", "role", "groups", "date_inscription", "last_login"]
        read_only_fields = ["id", "is_staff", "date_inscription", "last_login"]

    def get_role(self, obj) -> str:
        return get_role(obj)

    def validate_email(self, value):
        return check_email_available(User.objects.normalize_email(value), exclude_pk=self.instance.pk if self.instance else None)


class DetailSerializer(serializers.Serializer):
    """Corps {"detail": "..."} : sert uniquement à documenter les réponses simples."""
    detail = serializers.CharField()


class LoginResponseSerializer(serializers.Serializer):
    """Forme de la réponse de /auth/login/ (documentation OpenAPI)."""
    refresh = serializers.CharField()
    access = serializers.CharField()
    user = UserSerializer()


class RegisterResponseSerializer(serializers.Serializer):
    detail = serializers.CharField()
    user = UserSerializer()
```

Lecture guidée :

- `UserSerializer` : **représentation publique**. Aucun `password`, `is_staff`, `last_login`. Tous les champs sont en lecture seule.
- `RegisterSerializer` : `password` et `password_confirm` sont `write_only` ; `validate_email` vérifie l'unicité **insensible à la casse** (alignée sur la contrainte `Lower("email")` du modèle) ; `validate()` compare les mots de passe puis applique les **validateurs Django** (`AUTH_PASSWORD_VALIDATORS`) avec le contexte utilisateur (refuse un mot de passe trop proche de l'e-mail) ; `create()` appelle **`create_user`**, qui **hache** le mot de passe, avec `is_active=False`.
- `LoginSerializer` étend `TokenObtainPairSerializer` : `super().validate()` authentifie (un compte inactif ou un mauvais mot de passe lève `AuthenticationFailed` → 401), puis on ajoute `user` à la réponse.
- `LogoutSerializer` : `RefreshToken(value)` vérifie signature, expiration **et** liste noire ; `.blacklist()` enregistre le jeton.
- `MeUpdateSerializer` : seuls `email` et `nom_complet` sont acceptés ; **changer l'e-mail exige le mot de passe actuel** (ré-authentification), qu'on **retire** de `attrs` pour qu'il n'atteigne jamais le modèle.
- `UserAdminSerializer` : vue administrateur ; `is_staff` reste **en lecture seule** (les privilèges se donnent dans l'admin Django, pas par l'API), `groups` est modifiable par nom.

### Vues et routes

```python
# apps/comptes/views_api.py
from django.contrib.auth import get_user_model
from django.utils.encoding import force_str
from django.utils.http import urlsafe_base64_decode
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import generics, mixins, status, viewsets
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import (ChangePasswordSerializer, DetailSerializer, LoginResponseSerializer, LoginSerializer,
                          LogoutSerializer, MeUpdateSerializer, RegisterResponseSerializer, RegisterSerializer,
                          UserAdminSerializer, UserSerializer, VerifyEmailSerializer)
from .services import email_verification_token, revoke_all_refresh_tokens, send_verification_email, soft_delete_user

User = get_user_model()


# ───────────── Endpoints d'AUTHENTIFICATION (/api/v1/auth/…) ─────────────
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    authentication_classes = []                    # un jeton expiré ne doit pas bloquer une route publique
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "register"

    @extend_schema(tags=["auth"], summary="Créer un compte",
                   responses={201: RegisterResponseSerializer, 400: OpenApiResponse(description="Données invalides")})
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        send_verification_email(user)
        return Response(
            {"detail": "Compte créé. Consultez votre boîte mail pour l'activer.", "user": UserSerializer(user).data},
            status=status.HTTP_201_CREATED,
        )


class VerifyEmailView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "register"

    @extend_schema(tags=["auth"], summary="Confirmer l'adresse e-mail", request=VerifyEmailSerializer,
                   responses={200: DetailSerializer, 400: OpenApiResponse(description="Lien invalide ou expiré")})
    def post(self, request):
        serializer = VerifyEmailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            user = User.objects.get(pk=force_str(urlsafe_base64_decode(serializer.validated_data["uid"])))
        except (User.DoesNotExist, ValueError, TypeError, OverflowError):
            user = None
        invalid = Response({"detail": "Lien invalide ou expiré."}, status=status.HTTP_400_BAD_REQUEST)
        if user is None or not email_verification_token.check_token(user, serializer.validated_data["token"]):
            return invalid
        if user.is_active or user.last_login is not None:      # déjà activé, ou compte désactivé après usage : on n'y touche pas
            return invalid
        user.is_active = True
        user.save(update_fields=["is_active"])
        return Response({"detail": "Adresse e-mail confirmée. Vous pouvez vous connecter."})


@extend_schema(tags=["auth"], summary="Se connecter (obtenir les jetons JWT)", request=LoginSerializer,
               responses={200: LoginResponseSerializer,
                          401: OpenApiResponse(description="Identifiants invalides ou compte inactif"),
                          429: OpenApiResponse(description="Trop de tentatives")})
class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "login"                       # 5 tentatives / minute / client : freine le brute force


class LogoutView(APIView):
    permission_classes = [AllowAny]                # le refresh token EST le justificatif (comme TokenBlacklistView)
    authentication_classes = []

    @extend_schema(tags=["auth"], summary="Se déconnecter (révoquer le refresh token)", request=LogoutSerializer,
                   responses={204: None, 400: OpenApiResponse(description="Refresh token invalide")})
    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["auth"])
class MeView(generics.RetrieveUpdateDestroyAPIView):
    """Profil de l'utilisateur connecté : GET (lire), PATCH (modifier), DELETE (supprimer son compte)."""
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "patch", "delete", "head", "options"]       # pas de PUT

    def get_object(self):
        return self.request.user                   # jamais d'identifiant dans l'URL → pas d'IDOR possible

    def get_serializer_class(self):
        return MeUpdateSerializer if self.request.method == "PATCH" else UserSerializer

    @extend_schema(request=MeUpdateSerializer, responses=UserSerializer)
    def update(self, request, *args, **kwargs):
        serializer = self.get_serializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(UserSerializer(request.user).data)          # réponse = représentation publique

    def perform_destroy(self, instance):
        if instance.is_staff or instance.is_superuser:
            raise PermissionDenied("Un compte administrateur ne peut pas être supprimé par l'API.")
        soft_delete_user(instance)


class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "password"

    @extend_schema(tags=["auth"], summary="Changer son mot de passe", request=ChangePasswordSerializer,
                   responses={200: DetailSerializer, 400: OpenApiResponse(description="Données invalides")})
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        request.user.set_password(serializer.validated_data["new_password"])
        request.user.save(update_fields=["password"])
        revoke_all_refresh_tokens(request.user)    # toutes les sessions doivent se reconnecter
        return Response({"detail": "Mot de passe modifié. Reconnectez-vous."})


# ───────────── Ressource « utilisateurs » (/api/v1/users/…) ─────────────
class UserViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin,
                  mixins.DestroyModelMixin, viewsets.GenericViewSet):
    queryset = User.objects.prefetch_related("groups").order_by("id")
    http_method_names = ["get", "patch", "delete", "head", "options"]
    search_fields = ["email", "nom_complet"]
    ordering_fields = ["date_inscription", "email"]
    filterset_fields = ["is_active"]

    def get_permissions(self):
        if self.action == "retrieve":
            return [IsAuthenticated()]             # l'accès à l'objet est contrôlé dans retrieve()
        return [IsAdminUser()]                     # list, partial_update, destroy : administrateurs

    def get_serializer_class(self):
        return UserAdminSerializer if self.request.user.is_staff else UserSerializer

    def retrieve(self, request, *args, **kwargs):
        user = self.get_object()
        if not request.user.is_staff and user.pk != request.user.pk:
            raise PermissionDenied("Vous ne pouvez consulter que votre propre profil.")
        return Response(self.get_serializer(user).data)

    def perform_update(self, serializer):
        if serializer.instance.is_superuser and not self.request.user.is_superuser:
            raise PermissionDenied("Seul un super-utilisateur peut modifier un super-utilisateur.")
        serializer.save()

    def perform_destroy(self, instance):
        if instance.is_staff or instance.is_superuser:
            raise PermissionDenied("Un compte administrateur ne peut pas être supprimé par l'API.")
        soft_delete_user(instance)                 # suppression logique, pas de DELETE SQL
```

```python
# apps/comptes/urls_auth.py
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView, TokenVerifyView

from . import views_api as v

urlpatterns = [
    path("register/", v.RegisterView.as_view(), name="auth-register"),
    path("verify-email/", v.VerifyEmailView.as_view(), name="auth-verify-email"),
    path("login/", v.LoginView.as_view(), name="auth-login"),
    path("token/refresh/", TokenRefreshView.as_view(), name="auth-token-refresh"),
    path("token/verify/", TokenVerifyView.as_view(), name="auth-token-verify"),
    path("logout/", v.LogoutView.as_view(), name="auth-logout"),
    path("me/", v.MeView.as_view(), name="auth-me"),
    path("change-password/", v.ChangePasswordView.as_view(), name="auth-change-password"),
]
```

Points clés :

- **Routes publiques** (`register`, `verify-email`, `logout`) avec `authentication_classes = []` : un jeton expiré envoyé par un client n'y provoque pas de `401`.
- **`MeView.get_object()` renvoie `request.user`** : aucune clé primaire dans l'URL, donc **aucun risque d'accès à l'objet d'un autre** (IDOR).
- **`http_method_names`** retire `PUT` (une modification totale n'a pas de sens ici) : `PUT` → `405`.
- **`UserViewSet`** combine `ListModelMixin`, `RetrieveModelMixin`, `UpdateModelMixin`, `DestroyModelMixin` : pas de `create` (l'inscription passe par `/auth/register/`). `get_permissions()` donne *admin* pour liste/modification/suppression et *connecté* pour `retrieve`, où la règle « soi-même ou admin » est appliquée explicitement.
- **Protection des administrateurs** : on ne supprime jamais un compte `is_staff`/`is_superuser` par l'API, et seul un super-utilisateur modifie un super-utilisateur (`403`).
- **`LogoutView`** est publique : le *refresh token est le justificatif* (même choix que `TokenBlacklistView`), ce qui permet de se déconnecter avec un access token expiré.

### Parcours complet, étape par étape

**1. Inscription** — validation, e-mail unique, confirmation, hachage, compte inactif :

```http
POST /api/v1/auth/register/
{"email": "alice@exemple.fr", "nom_complet": "Alice Martin", "password": "Sup3r-Mot-de-passe!", "password_confirm": "Sup3r-Mot-de-passe!"}
```
```json
{"detail": "Compte créé. Consultez votre boîte mail pour l'activer.",
 "user": {"id": 1, "email": "alice@exemple.fr", "nom_complet": "Alice Martin", "date_inscription": "2026-12-02T05:50:41.975698Z", "role": "user"}}
```

Erreur (e-mail déjà pris — même avec une autre casse — et mots de passe différents) :

```json
{"erreur": {"code": 400, "details": {"email": ["Cette adresse e-mail est déjà utilisée."]}}}
```

L'e-mail contient un lien `http://localhost:3000/verify-email?uid=MQ&token=diy2wi-65cf…` ; le **front** lit `uid` et `token` et les envoie à l'API :

```http
POST /api/v1/auth/verify-email/
{"uid": "MQ", "token": "diy2wi-65cf3fef45539b80aaf00a3e9c0e1b68"}
```
```json
{"detail": "Adresse e-mail confirmée. Vous pouvez vous connecter."}
```

Un second appel avec le même lien renvoie `400 Lien invalide ou expiré` (usage unique). Le compte n'est activé que si `last_login is None` : un compte **désactivé après usage** ne peut pas être « réactivé » par un ancien lien.

> **Énumération de comptes.** Révéler « e-mail déjà utilisé » permet de savoir si une adresse est inscrite. C'est un compromis de confort. Pour un service sensible, répondez toujours `201` générique et envoyez un e-mail différent selon le cas ; combiné au throttling `register` (10/heure), le risque est réduit. Pour la **connexion**, DRF/Simple JWT renvoie déjà un message unique pour « mauvais mot de passe » et « compte inconnu ou inactif ».

**2. Connexion** — voir le chapitre précédent (`200` avec `access`, `refresh`, `user` ; `401` si identifiants invalides **ou compte non confirmé** ; `429` après 5 tentatives par minute).

**3. Déconnexion** :

```http
POST /api/v1/auth/logout/
{"refresh": "eyJhbGciOiJI…"}
```
`204 No Content`. Un refresh invalide donne `400`. Rejouer le refresh sur `/token/refresh/` donne ensuite `401`.

> **Limites de la révocation.** Logout **révoque le refresh**, pas l'access déjà émis : il reste utilisable jusqu'à 15 minutes. Le client doit **l'oublier** ; l'API ne peut pas le « reprendre ». C'est le prix de l'authentification sans état.

**4. Lecture** :

```http
GET /api/v1/auth/me/                      → 200  {"id": 1, "email": "alice@exemple.fr", "nom_complet": "Alice Martin", …, "role": "user"}
GET /api/v1/users/                        → 403 (utilisateur) | 200 paginé (administrateur)
GET /api/v1/users/2/                      → 403 (autre utilisateur) | 200 (soi-même ou admin)
GET /api/v1/users/?search=bob&ordering=-date_inscription   (admin)
```

**5. Modification** :

```http
PATCH /api/v1/auth/me/
{"nom_complet": "Alice M."}                                          → 200 profil mis à jour
{"nom_complet": "Alice M.", "is_staff": true, "groups": [1]}         → 200, mais is_staff/groups IGNORÉS
{"email": "nouveau@exemple.fr"}                                      → 400 current_password requis
{"email": "nouveau@exemple.fr", "current_password": "…"}             → 200
POST /api/v1/auth/change-password/
{"old_password": "…", "new_password": "…", "new_password_confirm": "…"}  → 200, toutes les sessions révoquées
```

Après un changement de mot de passe, tous les refresh sont en liste noire : l'utilisateur doit **se reconnecter** (le message le dit). L'e-mail est ici modifié immédiatement après ré-authentification ; en production, envoyez plutôt un lien de confirmation à la **nouvelle** adresse avant de l'appliquer.

**6. Suppression** :

| Appel | Résultat |
| --- | --- |
| `DELETE /auth/me/` (utilisateur) | `204` ; compte **désactivé** (`is_active=False`), connexion impossible (`401`), données conservées |
| `DELETE /auth/me/` (administrateur) | `403` : un compte admin ne s'auto-supprime pas par l'API |
| `DELETE /users/{id}/` (admin → utilisateur) | `204`, suppression logique |
| `DELETE /users/{id}/` (admin → admin) | `403` : comptes administrateurs protégés |
| `DELETE /users/{id}/` (utilisateur ordinaire) | `403` |

> **Suppression logique et RGPD.** Désactiver n'est pas effacer. Pour répondre à un droit à l'effacement, ajoutez une tâche d'**anonymisation** (remplacer `email` et `nom_complet` par des valeurs neutres) après un délai. Notez aussi que l'e-mail reste réservé (contrainte d'unicité) tant que la ligne existe.

### Rôles pratiques : créer le groupe « editeurs »

```python
from django.contrib.auth.models import Group, Permission

group, _ = Group.objects.get_or_create(name="editeurs")
group.permissions.set(Permission.objects.filter(
    codename__in=["publish_article", "add_categorie", "change_categorie", "delete_categorie"]))
```

À placer dans une migration de données ou une commande de gestion idempotente (voir « Permissions, groupes et `ContentType` en détail »). Ajoutez un utilisateur au groupe par l'admin Django, ou par `UserAdminSerializer` (champ `groups`) : le rôle `editor` apparaît alors dans `role`.

## Permissions et contrôle d'accès

### Fonctionnement

Une **permission** est une classe qui répond à deux questions :

| Méthode | Appelée | Question | Défaut |
| --- | --- | --- | --- |
| `has_permission(request, view)` | **Toujours**, avant la vue (`check_permissions`) | « Cet utilisateur peut-il appeler **cette vue** ? » | `True` |
| `has_object_permission(request, view, obj)` | **Seulement** quand la vue appelle `self.get_object()` | « Peut-il agir sur **cet objet** ? » | `True` |

```mermaid
flowchart TD
    R[Requête authentifiée ou anonyme] --> HP{"has_permission()<br/>de CHAQUE permission"}
    HP -- "une refuse" --> E1["401 si non authentifié<br/>sinon 403"]
    HP -- "toutes acceptent" --> V["Vue : list / retrieve / update…"]
    V --> GO["get_object()"]
    GO --> HO{"has_object_permission()"}
    HO -- refuse --> E2[403]
    HO -- accepte --> OK[Action exécutée]
    V -. "list : jamais get_object()" .-> LP["Filtrer le QuerySet<br/>(get_queryset)"]
```

> **Piège majeur.** `has_object_permission` **n'est jamais appelée par une liste** (`list`) ni par `create`. Pour qu'un utilisateur ne **voie** que ses objets, filtrez dans `get_queryset()` (comme pour les commandes). Les permissions d'objet protègent `retrieve`, `update`, `partial_update`, `destroy` et vos `@action(detail=True)`.

### Permissions natives

| Classe | Autorise | Exemple dans le projet |
| --- | --- | --- |
| `AllowAny` | Tout le monde | `/auth/register/`, `/auth/login/` |
| `IsAuthenticated` | Utilisateur connecté | `/auth/me/`, `/commandes/` |
| `IsAdminUser` | `user.is_staff` | `/users/` (liste, modification) |
| `IsAuthenticatedOrReadOnly` | Lecture pour tous, écriture pour les connectés | Défaut global, `/articles/` |
| `DjangoModelPermissions` | Selon les permissions **modèle** de Django (`blog.add_categorie`…) | — |
| `DjangoModelPermissionsOrAnonReadOnly` | Idem, avec **lecture anonyme** | `/categories/` |
| `DjangoObjectPermissions` | Permissions **modèle + objet** | Nécessite un backend d'objet |

**`DjangoModelPermissions`** convertit le verbe HTTP en permission Django :

| Verbe | Permission exigée |
| --- | --- |
| `POST` | `app.add_modele` |
| `PUT`, `PATCH` | `app.change_modele` |
| `DELETE` | `app.delete_modele` |
| `GET`, `HEAD`, `OPTIONS` | **aucune** (par défaut) |

Elle exige que la vue ait un `queryset` (ou `get_queryset`) pour connaître le modèle. Exemple du projet : `CategorieViewSet` utilise `DjangoModelPermissionsOrAnonReadOnly` ; le groupe `editeurs` possède `add/change/delete_categorie`, donc un éditeur crée une catégorie (`201`), un utilisateur ordinaire reçoit `403`, un anonyme `401` (testé).

**`DjangoObjectPermissions`** ajoute `user.has_perms(perms, obj)`. Le `ModelBackend` de Django **ignore** les objets (il répond « non » dès qu'un `obj` est fourni) : il faut un **backend d'objet**, comme `django-guardian` ou le backend écrit dans la section « Contrôle d'accès » (`apps/blog/backends.py`). Sans lui, tous les accès d'objet sont refusés.

### Permissions personnalisées

```python
# config/permissions.py
from rest_framework.permissions import SAFE_METHODS, BasePermission

class IsAdminOrReadOnly(BasePermission):
    """Lecture pour tous ; écriture réservée aux administrateurs (is_staff)."""
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS or bool(request.user and request.user.is_staff)

class IsOwnerOrAdminOrReadOnly(BasePermission):
    """Lecture libre ; modification/suppression par le propriétaire ou un administrateur."""
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        user = request.user
        owner = getattr(obj, getattr(view, "owner_field", "auteur"), None)
        return bool(user and user.is_authenticated and (user.is_staff or owner == user))

class HasPublishPermission(BasePermission):
    """Autorisation Django « blog.publish_article » (accordée au groupe « editeurs »)."""
    message = "Vous n'avez pas le droit de publier des articles."
    def has_permission(self, request, view):
        return bool(request.user and request.user.has_perm("blog.publish_article"))
```

- `SAFE_METHODS` = `("GET", "HEAD", "OPTIONS")`.
- `message` personnalise le texte du `403` ; `code` son identifiant.
- La classe est **réutilisable** : la vue précise le champ propriétaire (`owner_field = "auteur"` pour articles et commentaires, `"client"` pour une commande).

### Composer les permissions

La liste `permission_classes` est un **ET** : toutes doivent accepter. Les opérateurs `&`, `|` et `~` (sur les **classes**, pas les instances) expriment ET, OU, NON :

```python
permission_classes = [IsAuthenticated & (IsOwnerOrAdminOrReadOnly | IsAdminUser)]
```

### Permissions globales, par vue, par action

| Niveau | Comment | Exemple |
| --- | --- | --- |
| **Global** | `DEFAULT_PERMISSION_CLASSES` | `IsAuthenticatedOrReadOnly` |
| **Par vue** | `permission_classes = [...]` | `ProduitViewSet` : `IsAdminOrReadOnly` |
| **Par action (ViewSet)** | `@action(permission_classes=[...])` ou `get_permissions()` | `publier` : `IsAuthenticated` + `HasPublishPermission` |

```python
def get_permissions(self):                       # UserViewSet
    if self.action == "retrieve":
        return [IsAuthenticated()]               # NB : des INSTANCES, pas des classes
    return [IsAdminUser()]
```

> Dans `@action(permission_classes=…)`, la liste **remplace** celle de la classe. Pour la garder, répétez-la.

### Rôles : administrateur, éditeur, utilisateur

| Rôle | Définition | Articles | Catégories | Produits | Utilisateurs |
| --- | --- | --- | --- | --- | --- |
| **Anonyme** | Pas de jeton | Lire les publiés | Lire | Lire | — |
| **Utilisateur** | Connecté | Créer (brouillon) ; modifier/supprimer **les siens** ; commenter ; commander | Lire | Lire | Voir/modifier **son** profil |
| **Éditeur** | Groupe `editeurs` (permissions Django) | + **publier**, voir tous les brouillons | + créer/modifier/supprimer | Lire | — |
| **Administrateur** | `is_staff` | **Tout** modifier/supprimer | Tout | Écrire | Lister, modifier, désactiver |

Le contrôle combine **trois mécanismes**, chacun à sa place : les **groupes/permissions Django** (qui peut publier), `is_staff` (administration), et la **propriété** de l'objet (`auteur == request.user`).

### Contrôle d'accès aux objets : « ses propres articles »

Trois couches se complètent dans `ArticleViewSet` :

1. **Visibilité** (`get_queryset`) : anonyme → articles publiés ; utilisateur → publiés **+ ses brouillons** ; admin/éditeur → tout. Un brouillon d'autrui répond **`404`**, pas `403` : on ne révèle pas son existence.
2. **Permissions d'objet** (`IsOwnerOrAdminOrReadOnly`) : modifier ou supprimer un article visible mais appartenant à un autre → `403`.
3. **Règles métier** dans le sérialiseur (`validate_statut`) : un simple utilisateur ne peut pas poser `statut=publie`.

Résultats testés :

| Acteur | Action | Code |
| --- | --- | --- |
| Anonyme | `POST /articles/` | **401** |
| Bob | `PATCH /articles/{article d'Alice}/` | **403** |
| Alice | `PATCH` son article | **200** |
| Administrateur | `DELETE` l'article d'Alice | **204** |
| Bob | `GET` le brouillon d'Alice | **404** |
| Alice (simple utilisateur) | `POST /articles/{id}/publier/` | **403** |
| Éditrice | `POST /articles/{id}/publier/` | **200** |
| Alice | `POST /articles/archiver/` avec ses ids **et** ceux de Bob | `{"archives": 1}` (seuls les siens) |

> **Erreurs fréquentes.** (1) Compter sur `has_object_permission` pour une liste. (2) Lire l'auteur dans le corps de la requête au lieu de `request.user`. (3) Oublier `get_object()` dans une `@action` : l'objet est alors récupéré sans contrôle. (4) Mettre `IsAdminUser` sur une vue qui doit aussi servir les éditeurs : `IsAdminUser` ne regarde que `is_staff`.

## Vues, ViewSets et routeurs

### L'échelle des vues

| Niveau | Classes | Vous écrivez | Idéal pour |
| --- | --- | --- | --- |
| Fonction | `@api_view` | Tout, dans une fonction | Endpoint minuscule (`ping`) |
| **`APIView`** | `APIView` | Chaque méthode HTTP | Logique **non CRUD** (actions, agrégats) |
| **`GenericAPIView`** | + `queryset`, `serializer_class`, `get_object()`… | Les méthodes, en appelant les helpers | Base des suivantes |
| **Mixins** | `ListModelMixin`, `CreateModelMixin`, `RetrieveModelMixin`, `UpdateModelMixin`, `DestroyModelMixin` | Assembler les morceaux voulus | CRUD **partiel** sur mesure |
| **Vues génériques** | `ListAPIView`, `ListCreateAPIView`, `RetrieveUpdateDestroyAPIView`… | Presque rien | Une ou deux routes CRUD |
| **ViewSets** | `ViewSet`, `GenericViewSet`, `ReadOnlyModelViewSet`, `ModelViewSet` | Presque rien | **Ressource complète** + routeur |

```python
# 1. APIView : chaque méthode HTTP est à vous
class PublishedArticlesView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        articles = Article.objects.publies().select_related("auteur").prefetch_related("categories")
        return Response(ArticleSerializer(articles, many=True, context={"request": request}).data)

# 2. Vue-fonction
@api_view(["GET"])
@permission_classes([permissions.AllowAny])
def ping(request):
    return Response({"pong": True, "version": request.version})

# 3. Vue générique : liste + création
class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    permission_classes = [permissions.IsAdminUser]
```

(Ces trois vues, ainsi que celles de la suite, sont dans `apps/snippets/views.py` du projet de validation et testées.)

### `GenericAPIView`, mixins, `ModelViewSet`

`GenericAPIView` ajoute à `APIView` :

| Attribut / méthode | Rôle |
| --- | --- |
| `queryset`, `get_queryset()` | Les objets accessibles (**c'est ici qu'on filtre par utilisateur**) |
| `serializer_class`, `get_serializer_class()`, `get_serializer()` | Le sérialiseur (contexte `request` injecté) |
| `lookup_field`, `lookup_url_kwarg` | Champ de recherche de l'objet (`pk` par défaut ; `slug` pour les catégories) |
| `get_object()` | Retrouve l'objet, **404** sinon, **puis `check_object_permissions`** |
| `filter_backends`, `filter_queryset()` | Filtres, recherche, tri |
| `pagination_class`, `paginate_queryset()` | Pagination |

| Mixin | Action | Méthode HTTP | Code |
| --- | --- | --- | --- |
| `ListModelMixin` | `list` | `GET /ressources/` | 200 |
| `CreateModelMixin` | `create` | `POST /ressources/` | 201 |
| `RetrieveModelMixin` | `retrieve` | `GET /ressources/{id}/` | 200 |
| `UpdateModelMixin` | `update` / `partial_update` | `PUT` / `PATCH` | 200 |
| `DestroyModelMixin` | `destroy` | `DELETE` | 204 |

| ViewSet | Contient | Quand |
| --- | --- | --- |
| `ViewSet` | Rien (vous écrivez `list`, `retrieve`…) | Ressource non liée à un modèle |
| `GenericViewSet` | `GenericAPIView` + comportement ViewSet, **aucune action** | **Assembler** les mixins voulus |
| `ReadOnlyModelViewSet` | `list` + `retrieve` | Ressource en lecture seule (catalogue) |
| `ModelViewSet` | Les **six** actions | CRUD complet |

Deux exemples du projet : **`UserViewSet`** = `List + Retrieve + Update + Destroy` (pas de `create`) ; **`CommandeViewSet`** = `Create + List + Retrieve` (pas de modification : une commande évolue par `payer` et `annuler`). Ne prenez `ModelViewSet` que si **toutes** les routes ont du sens : sinon vous exposez des routes que vous devez ensuite interdire.

### Les points d'extension d'un ViewSet

```python
# apps/blog/views_api.py (extrait)
class ArticleViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrAdminOrReadOnly]
    owner_field = "auteur"
    filterset_class = ArticleFilter
    search_fields = ["titre", "contenu"]
    ordering_fields = ["publie_le", "titre", "nb_commentaires"]
    ordering = ["-publie_le"]

    def get_queryset(self):                      # QUOI : les objets visibles et optimisés
        ...
    def get_serializer_class(self):              # COMMENT : le sérialiseur selon l'action
        ...
    def get_permissions(self):                   # QUI : permissions dynamiques (facultatif)
        ...
    def perform_create(self, serializer):        # ajouter des données serveur à la création
        serializer.save(auteur=self.request.user)
    # perform_update(serializer) et perform_destroy(instance) : même principe
    # (ex. perform_destroy → suppression logique, comme UserViewSet)

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated, HasPublishPermission])
    def publier(self, request, pk=None):         # POST /articles/{id}/publier/
        article = self.get_object()
        article.publier()
        return Response({"statut": article.statut, "publie_le": article.publie_le})
```

| Hook | Utiliser pour |
| --- | --- |
| `get_queryset()` | Filtrer par utilisateur, `select_related`, annotations, `Prefetch` |
| `get_serializer_class()` | Un sérialiseur par action |
| `get_permissions()` | Permissions par action |
| `perform_create/update/destroy()` | Poser `auteur`, déclencher un effet de bord, **supprimer logiquement** |
| `@action(detail=…, methods=…, url_path=…, url_name=…, permission_classes=…, serializer_class=…)` | Route métier hors CRUD |

`@action(detail=True)` opère sur **un objet** (`/articles/{pk}/publier/`) ; `detail=False` sur **la collection** (`/articles/archiver/`, un traitement en masse). Le nom de la méthode devient la fin de l'URL (changez-le avec `url_path`).

### Routeurs et routes

```python
# config/api_v1.py
router = DefaultRouter()
router.register("users", UserViewSet, basename="user")
router.register("articles", ArticleViewSet, basename="article")
router.register("categories", CategorieViewSet, basename="categorie")
router.register("commentaires", CommentaireViewSet, basename="commentaire")
router.register("produits", ProduitViewSet, basename="produit")
router.register("commandes", CommandeViewSet, basename="commande")
```

Routes générées pour `articles` : `GET/POST /articles/`, `GET/PUT/PATCH/DELETE /articles/{id}/`, `POST /articles/{id}/publier/`, `POST /articles/archiver/`. Les noms (`article-list`, `article-detail`, `article-publier`) servent à `reverse()` et aux champs hyperliés.

| | `SimpleRouter` | `DefaultRouter` |
| --- | --- | --- |
| Routes des ViewSets | Oui | Oui |
| **Page racine** listant les ressources | Non | **Oui** (`api-root`) |
| Suffixes de format (`.json`) | Non | Oui |

Routes personnalisées : `@action` pour du métier ; `path("blog/stats/", BlogStatsView.as_view())` à côté du routeur pour une vue isolée ; ou `ArticleViewSet.as_view({"get": "list"})` à la main. `DefaultRouter(trailing_slash=False)` supprime le `/` final. Gardez **un seul** `DefaultRouter` par version (chacun crée une vue `api-root`).

### Choisir la bonne approche

```mermaid
flowchart TD
    Q{"Opération liée à un modèle<br/>et au CRUD standard ?"}
    Q -- Non --> A["APIView ou @api_view<br/>(logique métier, agrégats)"]
    Q -- Oui --> R{"Toutes les actions<br/>ont du sens ?"}
    R -- Oui --> M["ModelViewSet<br/>(+ @action pour le métier)"]
    R -- "Lecture seule" --> RO[ReadOnlyModelViewSet]
    R -- "Quelques-unes" --> G["GenericViewSet + mixins choisis"]
    Q -- "Une ou deux routes" --> GV["Vues génériques<br/>(ListCreateAPIView…)"]
```

| Besoin | Choix | Exemple |
| --- | --- | --- |
| Endpoint unique sans modèle | `@api_view` / `APIView` | `ping`, `blog/stats/` |
| CRUD complet d'un modèle | `ModelViewSet` | `produits`, `articles`, `categories` |
| Lecture seule | `ReadOnlyModelViewSet` | catalogue public |
| CRUD **partiel** | `GenericViewSet` + mixins | `users`, `commandes` |
| Opération métier sur un objet | `@action(detail=True)` | `publier`, `payer`, `annuler` |
| Traitement en masse | `@action(detail=False)` | `archiver` |

### Versionnement des API

```python
REST_FRAMEWORK |= {
    "DEFAULT_VERSIONING_CLASS": "rest_framework.versioning.NamespaceVersioning",
    "DEFAULT_VERSION": "v1", "ALLOWED_VERSIONS": ["v1"],
}
# config/api_v1.py : app_name = "v1"      config/urls.py : path("api/v1/", include("config.api_v1"))
```

`NamespaceVersioning` lit la version dans l'**espace de noms** de l'URL ; il faut donc que l'inclusion porte un namespace (ici `app_name = "v1"`). **Piège** : sans namespace, `request.version` vaut `None` sans erreur. Le versionnement est lu dans la vue par `request.version` (testé : `ping` renvoie `"v1"`) et par `reverse("v1:article-detail")`.

| Schéma | URL / en-tête | Remarque |
| --- | --- | --- |
| `URLPathVersioning` | `/api/v1/…` via un paramètre de chemin | Simple |
| **`NamespaceVersioning`** | `/api/v1/…` via namespace | Notre choix, clair avec `include()` |
| `AcceptHeaderVersioning` | `Accept: application/json; version=1.0` | URL stables, plus technique |
| `HostNameVersioning` | `v1.api.exemple.fr` | Infrastructure dédiée |
| `QueryParameterVersioning` | `?version=1.0` | Déconseillé (cache, lisibilité) |

Ajoutez `v2` en créant `config/api_v2.py` (nouveaux sérialiseurs/vues), en l'incluant sous `api/v2/` et en gardant `v1` **tel quel** jusqu'à sa fin de vie annoncée (en-tête `Deprecation`/`Sunset`).

## Pagination, filtrage, tri, recherche

```python
# apps/blog/pagination.py : pagination par curseur (stable et rapide sur de gros volumes)
from rest_framework.pagination import CursorPagination

class ArticleCursorPagination(CursorPagination):
    page_size = 20
    ordering = "-publie_le"
```

```python
# apps/blog/filters.py (django-filter : filtres personnalisés)
import django_filters
from .models import Article

class ArticleFilter(django_filters.FilterSet):
    depuis = django_filters.DateTimeFilter(field_name="publie_le", lookup_expr="gte")
    titre = django_filters.CharFilter(lookup_expr="icontains")
    categorie = django_filters.CharFilter(field_name="categories__slug", distinct=True)   # distinct : évite les doublons du JOIN

    class Meta:
        model = Article
        fields = ["statut", "auteur"]
```

Branchement dans `ArticleViewSet` : `filterset_class = ArticleFilter` (à la place de `filterset_fields`), et, pour un flux, `pagination_class = ArticleCursorPagination`. URL d'exemple : `/api/v1/articles/?statut=publie&search=django&ordering=-publie_le&page=2`.

### Pagination

| Pagination | Principe | Quand |
| --- | --- | --- |
| `PageNumberPagination` | `?page=2` (+ `page_size_query_param`, `max_page_size`) | Interfaces avec numéros de pages |
| `LimitOffsetPagination` | `?limit=20&offset=40` | Flexibilité ; lente sur de grands `offset` |
| **`CursorPagination`** | Curseur opaque basé sur l'ordre | **Gros volumes**, flux, pas de saut de pages |

```python
# config/api.py
class StandardPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = "page_size"      # ?page_size=50 : le client choisit…
    max_page_size = 100                      # …dans une limite (protège le serveur)
```

```json
{"count": 25, "next": "http://…/api/v1/articles/?page=2", "previous": null, "results": [ {…}, {…} ]}
```

`?page=99` → `404 Invalid page`. Avec `CursorPagination`, la réponse contient `next`/`previous` (URL avec `?cursor=…`) et pas de `count` ; l'`ordering` doit porter sur un champ **stable** (idéalement unique, comme une date de création).

### Filtrer, rechercher, trier

| Outil | Paramètre | Déclaration | Fournisseur |
| --- | --- | --- | --- |
| `DjangoFilterBackend` | `?statut=publie&categorie=django` | `filterset_fields` ou `filterset_class` | `django-filter` |
| `SearchFilter` | `?search=django` | `search_fields = ["titre", "contenu"]` | DRF natif |
| `OrderingFilter` | `?ordering=-publie_le,titre` | `ordering_fields`, `ordering` (défaut) | DRF natif |

- `SearchFilter` : préfixes de champ `^` (commence par), `=` (exact), `@` (plein texte, PostgreSQL), `$` (regex). Sans préfixe : `icontains`. Les termes multiples sont combinés en **ET**.
- **Whitelistez** `ordering_fields` : par défaut DRF autorise les champs du sérialiseur ; ne laissez pas trier sur un champ non indexé ou sensible.
- Filtrer sur une relation **multiple** (`categories__slug`) fait un `JOIN` qui peut **dupliquer** des lignes : d'où `distinct=True`. Ce même `JOIN` fausse un `Count("commentaires")` : on écrit `Count("commentaires", distinct=True)`.
- `ProduitFilter` du projet montre un filtre sur une colonne calculée (`prix_ttc`), un filtre `BooleanFilter(method=…)` (`?en_stock=true`) et des bornes (`prix_min`, `prix_max`).

## Limitation de débit, versionnement, erreurs

### Throttling

Le **throttling** limite le nombre de requêtes par client (réponse **`429`** avec l'en-tête `Retry-After`).

| Classe | Clé de comptage |
| --- | --- |
| `AnonRateThrottle` | Adresse IP (anonymes) |
| `UserRateThrottle` | Identifiant de l'utilisateur authentifié (sinon IP) |
| `ScopedRateThrottle` | Un **scope** par vue (`throttle_scope = "login"`) |

```python
"DEFAULT_THROTTLE_RATES": {"anon": "60/min", "user": "600/min",
                           "login": "5/min", "register": "10/hour", "password": "5/hour"},
```

```python
class LoginView(TokenObtainPairView):
    throttle_classes = [ScopedRateThrottle]      # remplace les throttles globaux pour cette vue
    throttle_scope = "login"                     # 5 tentatives / minute / client
```

Après 5 mauvais mots de passe, la 6e tentative donne :

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 59

{"erreur": {"code": 429, "details": {"detail": "Request was throttled. Expected available in 59 seconds."}}}
```

> **Limites.** Les compteurs vivent dans le **cache** Django : avec plusieurs processus ou serveurs, utilisez un cache **partagé** (Redis), sinon chaque processus compte à part. Derrière un proxy, configurez `NUM_PROXIES` pour que l'IP lue soit celle du client, pas celle du proxy. Dans les tests, videz le cache (`cache.clear()`) pour ne pas hériter des compteurs.

### Erreurs uniformes et exceptions personnalisées

```python
# config/api.py
from rest_framework.views import exception_handler

def error_handler(exc, context):
    """Format d'erreur uniforme : {"erreur": {"code": <HTTP>, "details": <détails>}}."""
    response = exception_handler(exc, context)          # gère APIException, Http404, PermissionDenied
    if response is not None:
        response.data = {"erreur": {"code": response.status_code, "details": response.data}}
    return response
```

```python
REST_FRAMEWORK["EXCEPTION_HANDLER"] = "config.api.error_handler"
```

| Erreur | `details` |
| --- | --- |
| Validation (400) | `{"titre": ["Titre trop court."]}` |
| Authentification / permission / 404 / 429 | `{"detail": "…"}` |
| Liste (`many=True`) | `{1: {"nom": ["…"]}}` (indexé par position) |

Format standard recommandé : **RFC 9457** (*Problem Details*) ; l'important est la **cohérence** d'un format unique pour tout le monde. Une **exception métier** se déclare en héritant d'`APIException` :

```python
class OutOfStock(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "Stock insuffisant."
    default_code = "out_of_stock"

# raise OutOfStock()  →  409 {"erreur": {"code": 409, "details": {"detail": "Stock insuffisant."}}}
```

`exception_handler` appelle aussi `set_rollback()` : si `ATOMIC_REQUESTS` est activé, la transaction de la requête est annulée quand une exception est convertie en réponse d'erreur.

## Fonctionnalités avancées : fichiers, masse, transactions, performances

### Upload de fichiers

Voir « Fichiers et images » (sérialiseurs). Dans le projet : `POST /produits/` en `multipart/form-data` avec un champ `image`. Validez **taille** (sérialiseur) et **nature** (Pillow), limitez le corps au niveau du serveur web (`DATA_UPLOAD_MAX_MEMORY_SIZE` ne couvre pas les fichiers : voir `FILE_UPLOAD_MAX_MEMORY_SIZE` et la limite du proxy), et stockez les fichiers **hors** du dossier du code.

### Opérations en masse

| Besoin | Technique | Exemple |
| --- | --- | --- |
| Créer N objets en une requête | `Serializer(data=[…], many=True)` + `transaction.atomic()` | ci-dessous |
| Modifier N objets | `queryset.update(...)` dans une `@action(detail=False)` | `articles/archiver/` |
| Supprimer N objets | `queryset.filter(pk__in=ids).delete()` | idem |

```python
class CategoryBulkCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        serializer = CategorieSerializer(data=request.data, many=True)      # many=True : ListSerializer
        serializer.is_valid(raise_exception=True)                           # une seule erreur → rien n'est créé
        with transaction.atomic():
            serializer.save()                                               # un INSERT par objet
        return Response(serializer.data, status=status.HTTP_201_CREATED)
```

Testé : envoyer `[{"nom": "C", "slug": "c"}, {"nom": "", "slug": "d"}]` renvoie `400` avec `{1: {"nom": …}}` et **aucune** catégorie n'est créée. Pour `archiver`, retenez que `QuerySet.update()` **contourne** `auto_now` et les signaux : on renseigne `modifie_le` à la main et on **restreint toujours** le QuerySet au propriétaire (sinon n'importe qui archive n'importe quoi). Plafonnez la taille (`max_length=100` sur `ListField`) pour éviter les abus.

### Transactions

`transaction.atomic()` garantit le **tout ou rien**. Dans le projet : création d'une commande (commande + lignes + stock) et annulation (statut + remise en stock). Alternative globale : `ATOMIC_REQUESTS = True` (une transaction par requête, mais elle englobe aussi les lectures et le rendu). Les effets externes (e-mail, tâche) doivent partir **après** le commit : `transaction.on_commit(lambda: …)`.

### Optimisation ORM : éviter le N+1

> **Définition — N+1.** 1 requête charge N objets, puis **1 requête de plus par objet** pour une relation (auteur, catégories…). Un sérialiseur qui lit `article.auteur` dans une boucle déclenche exactement cela.

```python
def get_queryset(self):
    qs = (Article.objects.select_related("auteur")                 # FK/OneToOne : JOIN
          .prefetch_related("categories")                          # M2M / relation inverse : 2e requête groupée
          .annotate(nb_commentaires=Count("commentaires", distinct=True)))   # calcul en base
    if self.action == "retrieve":
        qs = qs.prefetch_related(Prefetch("commentaires", queryset=Commentaire.objects.filter(valide=True)
                                          .select_related("auteur"), to_attr="commentaires_valides"))
    return qs
```

| Outil | Pour | Effet |
| --- | --- | --- |
| `select_related("auteur")` | `ForeignKey`, `OneToOne` | `JOIN`, une seule requête |
| `prefetch_related("categories")` | `ManyToMany`, relation inverse | 1 requête de plus pour **tous** les objets |
| `Prefetch(..., queryset=, to_attr=)` | Préchargement **filtré** | Ex. commentaires validés |
| `annotate(Count(...))` | Compteurs | Calcul SQL, pas de boucle Python |

**On le prouve avec un test** : `assertNumQueries(3)` sur la liste de 10 articles ayant chacun une catégorie : *count*, *articles + auteurs*, *catégories*. La liste des commandes coûte 4 requêtes (utilisateur JWT, *count*, commandes, lignes avec produit en `JOIN`) **quel que soit** le nombre de commandes. Voir aussi, pour Django 6.1, le mécanisme de chargement à la demande présenté dans la section « Relations et jointures : éviter le problème N+1 ».

### Cache des réponses

```python
@method_decorator(cache_page(60), name="dispatch")           # réponse mise en cache 60 s (identique pour tous)
class BlogStatsView(APIView):
    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response({"articles_publies": Article.objects.publies().count(), "categories": Categorie.objects.count()})
```

Le test le vérifie : une 2ᵉ requête renvoie encore `1` après création d'un article (réponse servie par le cache). Règles :

- Ne mettez en cache **que** des réponses **identiques pour tous** (publiques). Pour des réponses par utilisateur, ajoutez `@method_decorator(vary_on_headers("Authorization"))` ou, mieux, cachez la **donnée** (`cache.get/set` avec clé par utilisateur) plutôt que la réponse.
- Choisissez une durée courte ou invalidez explicitement (`cache.delete`) lors des écritures.
- Utilisez Redis (ou équivalent) en production pour un cache partagé entre processus.

## Documentation OpenAPI

**OpenAPI** est une description normalisée de l'API (points d'accès, paramètres, schémas, sécurité). Elle alimente la documentation interactive (Swagger UI, ReDoc) et permet de **générer des clients** typés (TypeScript, Python…). `drf-spectacular` la génère **à partir de votre code** (vues, sérialiseurs, permissions).

### Configuration

```python
# settings.py
INSTALLED_APPS += ["drf_spectacular"]
REST_FRAMEWORK["DEFAULT_SCHEMA_CLASS"] = "drf_spectacular.openapi.AutoSchema"

SPECTACULAR_SETTINGS = {
    "TITLE": "Blog & Boutique API",
    "DESCRIPTION": "API REST du blog et de la boutique (cours Django).",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,                  # n'inclut pas /api/schema/ dans le schéma lui-même
    "COMPONENT_SPLIT_REQUEST": True,                # schémas distincts lecture / écriture
    "SCHEMA_PATH_PREFIX": r"/api/v[0-9]",           # tags « articles », « auth »… au lieu de « api »
    "ENUM_NAME_OVERRIDES": {                        # deux champs « statut » : on nomme chaque énumération
        "ArticleStatutEnum": "apps.blog.models.Article.Statut",
        "CommandeStatutEnum": "apps.boutique.models.Commande.Statut",
    },
}
```

```python
# config/urls.py
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

urlpatterns += [
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),                           # le schéma OpenAPI 3
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),    # Swagger UI
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),          # ReDoc
]
```

```bash
python manage.py spectacular --file schema.yml                      # export OpenAPI 3
python manage.py spectacular --file schema.yml --validate --fail-on-warn   # en CI : le schéma doit être sans avertissement
```

Le schéma du projet contient **25 chemins** et un schéma de sécurité **`jwtAuth`** (`type: http, scheme: bearer, bearerFormat: JWT`) détecté automatiquement depuis Simple JWT : le bouton **Authorize** de Swagger UI accepte directement l'`access` token.

> **En production**, protégez la documentation si l'API est privée : `SPECTACULAR_SETTINGS["SERVE_PERMISSIONS"] = ["rest_framework.permissions.IsAdminUser"]` (et `SERVE_AUTHENTICATION`).

### `@extend_schema` : décrire ce que le code ne dit pas

| Paramètre | Rôle |
| --- | --- |
| `request=` | Sérialiseur du **corps** (ou `None`) |
| `responses=` | Sérialiseur par défaut, ou dict `{code: sérialiseur \| `OpenApiResponse` \| None}` |
| `parameters=[OpenApiParameter(...)]` | Paramètres de requête/en-tête/chemin |
| `examples=[OpenApiExample(...)]` | Exemples de requêtes/réponses |
| `tags`, `summary`, `description`, `operation_id`, `deprecated` | Organisation et libellés |
| `inline_serializer(name, fields)` | Définir une forme de réponse sans classe dédiée |

```python
@extend_schema(tags=["auth"], summary="Se connecter (obtenir les jetons JWT)", request=LoginSerializer,
               responses={200: LoginResponseSerializer,
                          401: OpenApiResponse(description="Identifiants invalides ou compte inactif"),
                          429: OpenApiResponse(description="Trop de tentatives")})
class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer
```

Même principe pour `register` (201/400), `verify-email`, `logout` (204/400), `change-password`, `me` (`PATCH` : requête `MeUpdateSerializer`, réponse `UserSerializer`) : voir les décorateurs des vues du chapitre « Gestion des comptes ». Exemple de paramètre et de réponse explicite :

```python
class ArticlesPublies(APIView):
    @extend_schema(parameters=[OpenApiParameter("q", str, description="Recherche")],
                   responses=ArticleSerializer(many=True))
    def get(self, request):
        articles = Article.objects.publies().filter(titre__icontains=request.query_params.get("q", ""))
        return Response(ArticleSerializer(articles, many=True).data)
```

### Les avertissements les plus courants (rencontrés en écrivant ce projet)

| Message | Cause | Correction |
| --- | --- | --- |
| *unable to guess serializer* | `APIView` sans `serializer_class` | `@extend_schema(request=…, responses=…)` |
| *Failed to obtain model through view's queryset* | `get_queryset()` suppose un vrai utilisateur | `if getattr(self, "swagger_fake_view", False): return Model.objects.none()` |
| *enum naming … collision* | Deux champs `statut` avec des choix différents | `ENUM_NAME_OVERRIDES` |
| *Encountered 2 components with identical names* | Deux `inline_serializer("X")` distincts | Définir **une fois** (constante de module) et réutiliser |
| Type d'un `SerializerMethodField` inconnu | Pas d'annotation | Annoter le retour (`-> str`) ou `@extend_schema_field(...)` |

Les clients générés (`openapi-generator`, `orval`) reflètent exactement ce schéma : un schéma propre = un client propre.

## Tests d'API

### La boîte à outils de test DRF

| Outil | Nature | Usage |
| --- | --- | --- |
| **`APITestCase`** | Sous-classe de `django.test.TestCase` (transaction annulée à chaque test), avec `self.client` = `APIClient` | Test standard |
| **`APIClient`** | Client HTTP complet (middleware, routage, auth) | Tests d'intégration d'endpoints |
| **`APIRequestFactory`** | Fabrique de **requêtes** sans routage ni middleware | Tester une **vue** ou une **permission** isolée |
| **`force_authenticate(request, user=…)`** | Contourne l'authentification d'une requête de la fabrique | Idem |
| `client.force_authenticate(user)` | Contourne l'authentification du client | Tests qui ne portent pas sur l'authentification |
| `client.credentials(HTTP_AUTHORIZATION=…)` | Ajoute des en-têtes à **toutes** les requêtes | Tester JWT pour de vrai |
| `APITransactionTestCase`, `APISimpleTestCase`, `APILiveServerTestCase` | Variantes (transactions réelles, sans base, serveur réel) | Cas particuliers |
| `RequestsClient` | Client basé sur `requests` | Serveur réel |

> **`APITestClient` n'existe pas** dans DRF : le nom correct est **`APIClient`**. Méfiez-vous des noms qui « sonnent juste » : vérifiez toujours dans la documentation avant de l'utiliser.

`APITestCase`, `APIClient` et `APIRequestFactory` sont **natifs** DRF ; `RefreshToken.for_user(user)` (pour fabriquer un jeton) vient de Simple JWT.

### Fabriques et authentification dans les tests

```python
# apps/comptes/tests/helpers.py — fabriques réutilisables par tous les tests d'API
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()
PASSWORD = "Sup3r-Mot-de-passe!"


def make_user(email="alice@exemple.fr", password=PASSWORD, **extra):
    extra.setdefault("nom_complet", "Alice Martin")
    return User.objects.create_user(email=email, password=password, **extra)


def make_admin(email="admin@exemple.fr"):
    return User.objects.create_user(email=email, password=PASSWORD, is_staff=True, nom_complet="Admin")


def make_editor(email="editor@exemple.fr"):
    group, _ = Group.objects.get_or_create(name="editeurs")
    group.permissions.set(Permission.objects.filter(
        codename__in=["publish_article", "add_categorie", "change_categorie", "delete_categorie"]))
    user = make_user(email=email, nom_complet="Edith Éditrice")
    user.groups.add(group)
    return user


def authenticate(client, user):
    """Place un access token valide dans l'en-tête Authorization (sans passer par /login/)."""
    client.credentials(HTTP_AUTHORIZATION=f"Bearer {RefreshToken.for_user(user).access_token}")
```

- `authenticate(client, user)` fabrique un **vrai** access token et le place dans `Authorization`, sans passer par `/login/` (plus rapide, mais **le chemin JWT complet est exercé**).
- `format="json"` fixe le `Content-Type` ; sans lui, `APIClient` envoie du **multipart** par défaut (réglage `TEST_REQUEST_DEFAULT_FORMAT`).
- `response.data` contient les **données avant rendu** ; `response.json()` le JSON réellement reçu.

### Les outils un par un (tests exécutés)

```python
# apps/blog/tests/test_snippets.py — les outils de test DRF, un par un
from datetime import timedelta

from django.core.cache import cache
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.test import APIClient, APIRequestFactory, APITestCase, force_authenticate
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken

from apps.comptes.tests.helpers import make_admin, make_user
from config.permissions import IsAdminOrReadOnly


class WhoAmI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({"email": request.user.email})


class FactoryTests(APITestCase):
    """APIRequestFactory : on appelle la vue DIRECTEMENT, sans routage ni middleware."""

    def test_view_in_isolation(self):
        factory = APIRequestFactory()
        request = factory.get("/whoami/")
        self.assertEqual(WhoAmI.as_view()(request).status_code, 401)           # anonyme
        force_authenticate(request, user=make_user())                          # contourne l'authentification
        response = WhoAmI.as_view()(request)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, {"email": "alice@exemple.fr"})

    def test_permission_class_in_isolation(self):
        request = APIRequestFactory().post("/x/")
        request.user = make_user()                                             # simple utilisateur
        self.assertFalse(IsAdminOrReadOnly().has_permission(request, view=None))
        request.user = make_admin()
        self.assertTrue(IsAdminOrReadOnly().has_permission(request, view=None))


class ClientTests(APITestCase):
    def setUp(self):
        cache.clear()
        self.user = make_user()

    def test_force_authenticate_skips_jwt(self):
        self.client.force_authenticate(user=self.user)                         # pas de jeton : on « triche » volontairement
        self.assertEqual(self.client.get("/api/v1/auth/me/").status_code, 200)
        self.client.force_authenticate(user=None)                              # retour à l'anonyme
        self.assertEqual(self.client.get("/api/v1/auth/me/").status_code, 401)

    def test_expired_access_token_is_rejected(self):
        token = AccessToken.for_user(self.user)
        token.set_exp(lifetime=-timedelta(seconds=1))                          # jeton déjà expiré
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        r = self.client.get("/api/v1/auth/me/")
        self.assertEqual(r.status_code, 401)
        self.assertEqual(r.data["erreur"]["details"]["code"], "token_not_valid")

    def test_token_of_deactivated_user_is_rejected(self):
        access = RefreshToken.for_user(self.user).access_token
        self.user.is_active = False
        self.user.save()
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
        self.assertEqual(self.client.get("/api/v1/auth/me/").status_code, 401)

    def test_two_independent_clients(self):
        admin_client = APIClient()
        admin_client.force_authenticate(make_admin())
        self.assertEqual(admin_client.get("/api/v1/users/").status_code, 200)
        self.assertEqual(self.client.get("/api/v1/users/").status_code, 401)   # self.client reste anonyme

    def test_formats(self):
        self.client.force_authenticate(self.user)
        r = self.client.post("/api/v1/commentaires/", {"article": 1, "texte": "x"})   # format par défaut : multipart
        self.assertEqual(r.status_code, 400)                                          # (article 1 n'existe pas)
        r = self.client.post("/api/v1/commentaires/", {"article": 1, "texte": "x"}, format="json")
        self.assertEqual(r.status_code, 400)
```

Résultats attendus : `WhoAmI` → **401** anonyme puis **200** avec `force_authenticate` ; la permission refuse l'utilisateur simple et accepte l'administrateur ; un access token **expiré** (`set_exp(lifetime=-1s)`) donne `401 token_not_valid` ; le jeton d'un compte **désactivé** est refusé ; deux clients restent **indépendants**.

### Ce qu'on teste, et où

| Domaine | Test du projet | Résultat attendu |
| --- | --- | --- |
| Sérialiseur (unitaire) | `ArticleSerializerTests` | Titre court → erreur sur `titre` seul ; `id`/`auteur` ignorés en entrée |
| CRUD | `ArticleAPITests` | `POST` 201, `PATCH` 200, `DELETE` 204, `PUT` incomplet 400 |
| Authentification | `RegisterTests`, `LoginAndTokensTests` | Inscription inactive + e-mail ; login 200 avec `user` ; mauvais identifiants 401 |
| JWT | rotation, logout, expiration | Ancien refresh **401** ; access survit au logout ; refresh refusé comme access |
| Permissions | `test_only_owner_or_admin_can_modify_or_delete` | anonyme 401, autre utilisateur 403, propriétaire 200, admin 204 |
| Anonyme / connecté | `test_visibility_of_drafts` | 1 article visible (anonyme, Bob) ; 2 (Alice, admin) |
| Erreurs | 400, 401, 403, 404 | Toujours `{"erreur": {"code": …}}` |
| Pagination | `test_pagination_filter_search_ordering` | 25 articles → page 1 : 20 ; page 2 : 5 ; page 99 : **404** |
| Filtrage / recherche / tri | idem | `categorie=django` → 5 ; `search=numero 07` → 1 ; `ordering=titre` |
| Performances | `assertNumQueries(3)` | Aucun N+1 |
| Intégration | `CommandeAPITests` | Commande → total, stock, rollback, isolation, payer/annuler |

```bash
python manage.py test                       # toute la suite : 68 tests (+ 2 tests d'extraits de ce chapitre)
python manage.py test apps.comptes          # une application
python manage.py test apps.blog.tests.test_api.ArticleAPITests.test_visibility_of_drafts
```

> **Vitesse.** Le hachage des mots de passe domine le temps d'exécution. En test, utilisez un hasher rapide : `PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]` dans un fichier de réglages de test (**jamais** en production). Videz le cache (`cache.clear()` dans `setUp`) dès que le **throttling** est actif, sinon les compteurs fuient d'un test à l'autre.

### Tester pour de vrai un accès refusé

Un bon test d'API vérifie **le refus autant que le succès** : anonyme, utilisateur ordinaire, propriétaire, administrateur — pour chaque route sensible. Ajoutez un test dès que vous écrivez une permission : c'est le seul moyen de garantir qu'un refactoring n'ouvre pas une faille.

## Sécurité des API REST

### Cartographie des risques

| Risque | Protection dans ce chapitre |
| --- | --- |
| Accès non authentifié aux routes privées | `DEFAULT_PERMISSION_CLASSES` + `IsAuthenticated` ; 401 testés |
| Accès à l'objet d'autrui (**IDOR/BOLA**) | `get_queryset()` filtré, permissions d'objet, `/auth/me/` sans identifiant |
| Élévation de privilèges (**mass assignment**) | `fields` en liste blanche, `read_only_fields`, `is_staff` jamais modifiable par API |
| Brute force, abus | `ScopedRateThrottle` (`login` 5/min), throttles globaux |
| Vol / réutilisation de jeton | Access court, rotation + liste noire, HTTPS, stockage prudent |
| Fuite de données | Sérialiseurs en liste blanche, message de connexion unique |
| Entrées malveillantes | Validation par sérialiseur, ORM paramétré, `max_length` |
| Surexploitation de ressources | Pagination bornée (`max_page_size`), `ListField(max_length=…)`, throttling |
| Mauvaise configuration | `DEBUG=False`, navigable désactivé, `check --deploy`, documentation protégée |

### CSRF et CORS : deux protections différentes

| | **CSRF** | **CORS** |
| --- | --- | --- |
| Menace | Un site tiers fait **envoyer le cookie** de l'utilisateur à votre API (action à son insu) | Un script d'un autre **domaine** lit vos réponses dans le navigateur |
| Concerne | **Authentification par cookie** (session) | Tout appel **inter-origines** depuis un navigateur |
| Mécanisme | Jeton CSRF (`X-CSRFToken`) vérifié par `SessionAuthentication` | En-têtes `Access-Control-Allow-Origin` posés par le serveur |
| Avec JWT en en-tête | **Sans objet** (le navigateur n'ajoute pas l'en-tête tout seul) | **Indispensable** si le front est sur un autre domaine |
| Outil | Django (`CsrfViewMiddleware`), DRF | `django-cors-headers` |

```python
MIDDLEWARE.insert(0, "corsheaders.middleware.CorsMiddleware")      # avant CommonMiddleware
CORS_ALLOWED_ORIGINS = ["https://app.exemple.fr"]                  # liste BLANCHE ; jamais CORS_ALLOW_ALL_ORIGINS en production
```

> **CORS n'est pas une sécurité côté serveur** : il instruit le *navigateur*. `curl` ignore CORS. Il ne remplace ni l'authentification ni les permissions. Voir aussi « CORS et API consommées par un front séparé » (section précédente).

### Gérer les JWT en sécurité

- **Clé de signature** : par défaut `SIGNING_KEY = SECRET_KEY`. Changer `SECRET_KEY` **invalide tous les jetons** ; utilisez une clé de signature **dédiée**, lue dans l'environnement, et planifiez sa rotation. Avec `RS256`/`EdDSA`, la clé publique peut être distribuée à d'autres services.
- **Durées courtes** pour l'accès, rotation du refresh, liste noire, `flushexpiredtokens` planifié.
- **Ne mettez rien de sensible** dans la charge (lisible par tous).
- **Changement de mot de passe, compte désactivé** : révoquer les refresh (`revoke_all_refresh_tokens`) ; `is_active` est revérifié à chaque requête.
- **Journaux** : masquez l'en-tête `Authorization` dans vos logs et outils de supervision.

### Brute force, throttling, mots de passe

- `login` : **5 tentatives/minute/client** (testé : la 6ᵉ donne `429`). Complétez par un verrouillage progressif par compte (paquet tiers `django-axes`) pour les services exposés.
- Mots de passe : jamais en clair ni dans les journaux ; hachage par `set_password`/`create_user` (PBKDF2 par défaut ; **Argon2** recommandé avec `argon2-cffi`) ; **validateurs** (`AUTH_PASSWORD_VALIDATORS`) appliqués à l'inscription et au changement ; changement avec **ancien mot de passe** ; révocation des sessions ensuite.
- Messages d'erreur de connexion **identiques** pour « inconnu » et « mauvais mot de passe ».

### Exposition accidentelle de données sensibles

- Jamais `fields = "__all__"` sur `Utilisateur` (`password`, `last_login`, `is_staff`…) ; un sérialiseur **public** et un sérialiseur **administrateur** distincts.
- Les identifiants séquentiels facilitent l'énumération : utilisez **UUID** (comme `Commande`) ou un `slug` pour les ressources publiques, **et** contrôlez l'accès.
- Ne renvoyez pas de traces d'erreur : `DEBUG = False`, renderer **JSON seul** en production (`DEFAULT_RENDERER_CLASSES`), gestionnaire d'erreurs uniforme.
- Attention aux champs calculés qui fuient (compteurs sur des objets masqués) et aux filtres qui permettent de **déduire** des données privées (`?auteur=…` sur des brouillons).

### HTTPS et secrets

```python
# settings/prod.py (voir la section « Déploiement » pour la liste complète)
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SESSION_COOKIE_SECURE = CSRF_COOKIE_SECURE = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")      # derrière un proxy de confiance
```

Sans HTTPS, **tout** circule en clair : mots de passe, access tokens, refresh tokens. `SECRET_KEY`, clé JWT, mots de passe de base et clés d'API vivent dans l'**environnement** ou un gestionnaire de secrets, jamais dans Git. Lancez `python manage.py check --deploy` avant chaque mise en production.

### OWASP API Security Top 10 (édition 2023) et notre API

| Risque OWASP | En clair | Protection dans le projet |
| --- | --- | --- |
| **API1** Broken Object Level Authorization | Accès à l'objet d'un autre en changeant l'id | `get_queryset()` filtré, `IsOwnerOrAdminOrReadOnly`, 404 sur objets masqués |
| **API2** Broken Authentication | Authentification faible/contournable | JWT court + rotation, throttle login, hachage fort, révocation |
| **API3** Broken Object Property Level Authorization | Lecture/écriture de **champs** interdits | Sérialiseurs en liste blanche, `read_only_fields` |
| **API4** Unrestricted Resource Consumption | Requêtes coûteuses, pas de limites | Throttling, `max_page_size`, `max_length` des listes, taille d'image |
| **API5** Broken Function Level Authorization | Appeler une **fonction** admin sans droit | `IsAdminUser` sur `/users/`, `HasPublishPermission` |
| **API6** Unrestricted Access to Sensitive Business Flows | Abus d'un flux métier (inscription, commande) | Throttle `register`, stock sous verrou, statuts non modifiables |
| **API7** Server Side Request Forgery | Le serveur appelle une URL fournie par le client | Ne jamais fetcher une URL du client sans liste blanche |
| **API8** Security Misconfiguration | `DEBUG`, CORS ouvert, en-têtes manquants | `check --deploy`, CORS en liste blanche, JSON seul |
| **API9** Improper Inventory Management | Anciennes versions/documentation oubliées | Versionnement `v1`, schéma OpenAPI à jour, docs protégées |
| **API10** Unsafe Consumption of APIs | Confiance aveugle envers une API tierce | Valider/limiter ce qu'on reçoit (voir « Consommer des API externes ») |

> Cette liste correspond à l'édition **2023** du projet OWASP ; vérifiez sur owasp.org si une version plus récente a été publiée.

## Projet pratique : l'API du blog et de la boutique

Ce projet assemble **toutes** les notions précédentes en une API unique, cohérente et testée. Tout le code ci-dessous a été exécuté : `python manage.py test` passe, `python manage.py spectacular --validate` ne produit aucun avertissement.

### Fonctionnalités

| Exigence | Réalisation |
| --- | --- |
| Utilisateurs + JWT | `/auth/register`, `verify-email`, `login`, `token/refresh`, `logout`, `me`, `change-password` ; `/users/` |
| CRUD **articles** | `ArticleViewSet` (+ `publier`, `archiver`) |
| CRUD **catégories** | `CategorieViewSet` (permissions de modèle, `lookup_field="slug"`) |
| CRUD **commentaires** | `CommentaireViewSet` |
| CRUD **produits** | `ProduitViewSet` (image, filtres de prix et de stock) |
| **Commandes** | `CommandeViewSet` (création imbriquée transactionnelle, `payer`, `annuler`) |
| Relations | `Article`→`Utilisateur`, `Article`↔`Categorie`, `Commentaire`→`Article`, `LigneCommande`→`Commande`/`Produit` |
| Sérialiseurs simples et imbriqués | `ArticleSerializer` / `ArticleDetailSerializer`, `CommandeSerializer` |
| Permissions rôle + propriétaire | `config/permissions.py`, groupe `editeurs`, `get_queryset` |
| Pagination, recherche, filtre, tri | `StandardPagination`, `ArticleFilter`, `ProduitFilter`, `SearchFilter`, `OrderingFilter` |
| Swagger | `/api/docs/` (Swagger UI), `/api/redoc/`, `/api/schema/` |
| Tests | 3 fichiers de tests d'API + sérialiseurs, JWT, permissions, N+1 |

### Architecture

```mermaid
flowchart TB
    subgraph config
      S[settings.py]
      U[urls.py]
      V1[api_v1.py : routeur + /auth/]
      API[api.py : pagination, erreurs]
      PERM[permissions.py]
    end
    subgraph apps.comptes
      CM[models : Utilisateur]
      CS[serializers.py]
      CV[views_api.py]
      CSV[services.py]
      CU[urls_auth.py]
    end
    subgraph apps.blog
      BM[models : Categorie, Article, Commentaire]
      BS[serializers.py]
      BF[filters.py]
      BV[views_api.py]
    end
    subgraph apps.boutique
      OM[models : Produit, Commande, LigneCommande]
      OS[serializers.py]
      OF[filters.py]
      OV[views_api.py]
    end
    U --> V1
    V1 --> CV & BV & OV
    CV --> CS --> CM
    CV --> CSV
    BV --> BS --> BM
    BV --> BF
    OV --> OS --> OM
    OV --> OF
    BV & OV --> PERM
    S --> API
```

```text
config/
  settings.py        # réglages DRF, JWT, CORS, OpenAPI
  urls.py            # admin, /api/v1/, schéma et documentation
  api_v1.py          # version 1 : routeur unique + /auth/
  api.py             # pagination standard, gestionnaire d'erreurs
  permissions.py     # permissions réutilisables
apps/
  comptes/           # models.py (Utilisateur : voir section Authentification), services.py, serializers.py,
                     # views_api.py, urls_auth.py, tests/ (helpers.py, test_auth.py)
  blog/              # models.py, serializers.py, filters.py, views_api.py, tests/
  boutique/          # models.py, serializers.py, filters.py, views_api.py, tests/
```

### Mise en route

```bash
uv add django djangorestframework djangorestframework-simplejwt django-filter drf-spectacular django-cors-headers pillow
python manage.py makemigrations comptes blog boutique
python manage.py migrate
python manage.py createsuperuser           # un administrateur (is_staff)
python manage.py runserver                 # http://localhost:8000/api/docs/
python manage.py test
```

> **Ordre des migrations.** `AUTH_USER_MODEL` doit être défini **avant** la première migration (voir la section « Authentification et autorisation »). `token_blacklist` a ses propres migrations : lancez `migrate` après l'avoir ajouté à `INSTALLED_APPS`.

### Réglages (`settings.py`)

```python
# config/settings.py (ajouts pour l'API)
# ───────────────────────── API REST (DRF) ─────────────────────────
from datetime import timedelta  # noqa: E402

AUTH_USER_MODEL = "comptes.Utilisateur"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

MIDDLEWARE.insert(0, "corsheaders.middleware.CorsMiddleware")      # avant CommonMiddleware
CORS_ALLOWED_ORIGINS = ["http://localhost:3000"]                   # front séparé autorisé

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework_simplejwt.authentication.JWTAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticatedOrReadOnly"],
    "DEFAULT_PAGINATION_CLASS": "config.api.StandardPagination",
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_THROTTLE_CLASSES": ["rest_framework.throttling.AnonRateThrottle", "rest_framework.throttling.UserRateThrottle"],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "60/min", "user": "600/min",
        "login": "5/min", "register": "10/hour", "password": "5/hour",     # scopes (ScopedRateThrottle)
    },
    "DEFAULT_VERSIONING_CLASS": "rest_framework.versioning.NamespaceVersioning",
    "DEFAULT_VERSION": "v1",
    "ALLOWED_VERSIONS": ["v1"],
    "EXCEPTION_HANDLER": "config.api.error_handler",
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,         # chaque /token/refresh/ renvoie un NOUVEAU refresh
    "BLACKLIST_AFTER_ROTATION": True,      # …et met l'ancien sur liste noire (défaut : False)
    "UPDATE_LAST_LOGIN": True,             # met à jour last_login à la connexion (défaut : False)
    "AUTH_HEADER_TYPES": ("Bearer",),
}

SPECTACULAR_SETTINGS = {
    "TITLE": "Blog & Boutique API",
    "DESCRIPTION": "API REST du blog et de la boutique (cours Django).",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "COMPONENT_SPLIT_REQUEST": True,
    "SCHEMA_PATH_PREFIX": r"/api/v[0-9]",                      # tags : « articles », « auth »… au lieu de « api »
    "ENUM_NAME_OVERRIDES": {                                    # deux champs « statut » : on nomme chaque énumération
        "ArticleStatutEnum": "apps.blog.models.Article.Statut",
        "CommandeStatutEnum": "apps.boutique.models.Commande.Statut",
    },
}

DEFAULT_FROM_EMAIL = "no-reply@exemple.fr"
FRONTEND_URL = "http://localhost:3000"
PASSWORD_RESET_TIMEOUT = 60 * 60 * 24                              # validité des liens signés : 24 h
```

### Fichiers de configuration

```python
# config/api.py
from rest_framework.pagination import PageNumberPagination
from rest_framework.views import exception_handler


class StandardPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = "page_size"      # ?page_size=50 (le client peut choisir…)
    max_page_size = 100                      # …dans une limite : protège le serveur


def error_handler(exc, context):
    """Format d'erreur uniforme : {"erreur": {"code": <HTTP>, "details": <détails>}}."""
    response = exception_handler(exc, context)          # gère APIException, Http404, PermissionDenied
    if response is not None:
        response.data = {"erreur": {"code": response.status_code, "details": response.data}}
    return response
```

```python
# config/permissions.py
from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminOrReadOnly(BasePermission):
    """Lecture pour tous ; écriture réservée aux administrateurs (is_staff)."""

    def has_permission(self, request, view):
        return request.method in SAFE_METHODS or bool(request.user and request.user.is_staff)


class IsOwnerOrAdminOrReadOnly(BasePermission):
    """Lecture libre ; modification/suppression par le propriétaire ou un administrateur."""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        user = request.user
        owner = getattr(obj, getattr(view, "owner_field", "auteur"), None)
        return bool(user and user.is_authenticated and (user.is_staff or owner == user))


class HasPublishPermission(BasePermission):
    """Autorisation Django « blog.publish_article » (accordée au groupe « editeurs »)."""
    message = "Vous n'avez pas le droit de publier des articles."

    def has_permission(self, request, view):
        return bool(request.user and request.user.has_perm("blog.publish_article"))
```

```python
# config/api_v1.py — point d'entrée unique de l'API version 1
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.blog.views_api import ArticleViewSet, BlogStatsView, CategorieViewSet, CommentaireViewSet
from apps.boutique.views_api import CommandeViewSet, ProduitViewSet
from apps.comptes.views_api import UserViewSet

app_name = "v1"                                   # devient le NAMESPACE lu par NamespaceVersioning

router = DefaultRouter()
router.register("users", UserViewSet, basename="user")
router.register("articles", ArticleViewSet, basename="article")
router.register("categories", CategorieViewSet, basename="categorie")
router.register("commentaires", CommentaireViewSet, basename="commentaire")
router.register("produits", ProduitViewSet, basename="produit")
router.register("commandes", CommandeViewSet, basename="commande")

urlpatterns = [
    path("auth/", include("apps.comptes.urls_auth")),
    path("blog/stats/", BlogStatsView.as_view(), name="blog-stats"),
    *router.urls,
]
```

```python
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("config.api_v1")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### Modèles complétés de la boutique

Les sections précédentes ne définissent que la clé de `Commande`. Pour l'API nous la complétons, et nous donnons à `LigneCommande` une clé simple : les clés primaires composites ne sont pas adaptées à une ressource exposée en `ModelSerializer` (consultez la documentation avant de les utiliser dans une API).

```python
import uuid
from decimal import Decimal

from django.conf import settings
from django.db import models


class Produit(models.Model):
    nom = models.CharField(max_length=150)
    prix_ht = models.DecimalField(max_digits=10, decimal_places=2)
    tva = models.DecimalField(max_digits=4, decimal_places=3, default=Decimal("0.200"))
    prix_ttc = models.GeneratedField(
        expression=models.F("prix_ht") * (1 + models.F("tva")),
        output_field=models.DecimalField(max_digits=12, decimal_places=2),
        db_persist=True,
    )
    quantite = models.PositiveIntegerField(default=0)
    metadonnees = models.JSONField(default=dict, blank=True)
    image = models.ImageField(upload_to="produits/", blank=True)

    def __str__(self):
        return self.nom


class Commande(models.Model):
    class Statut(models.TextChoices):
        PANIER = "panier", "Panier"
        PAYEE = "payee", "Payée"
        ANNULEE = "annulee", "Annulée"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="commandes")
    statut = models.CharField(max_length=10, choices=Statut, default=Statut.PANIER)
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-cree_le"]


class LigneCommande(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name="lignes")
    produit = models.ForeignKey(Produit, on_delete=models.PROTECT)
    quantite = models.PositiveIntegerField()
    prix_unitaire_ht = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["commande", "produit"], name="unique_produit_par_commande")]
```

`on_delete=PROTECT` sur `Commande.client` interdit de supprimer physiquement un utilisateur qui a des commandes : une raison de plus pour la **suppression logique**. Le champ `image` a été ajouté à `Produit`.

### Blog : filtres, vues

```python
# apps/blog/filters.py
import django_filters

from .models import Article


class ArticleFilter(django_filters.FilterSet):
    depuis = django_filters.DateTimeFilter(field_name="publie_le", lookup_expr="gte")
    titre = django_filters.CharFilter(lookup_expr="icontains")
    categorie = django_filters.CharFilter(field_name="categories__slug", distinct=True)   # distinct : évite les doublons du JOIN

    class Meta:
        model = Article
        fields = ["statut", "auteur"]
```

```python
# apps/blog/views_api.py
from django.db.models import Count, Prefetch, Q
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from drf_spectacular.utils import extend_schema, inline_serializer
from rest_framework import permissions, serializers, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from config.permissions import HasPublishPermission, IsOwnerOrAdminOrReadOnly

from .filters import ArticleFilter
from .models import Article, Categorie, Commentaire
from .serializers import (ArticleDetailSerializer, ArticleSerializer, BulkArchiveSerializer,
                          CategorieSerializer, CommentaireSerializer)


class ArticleViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrAdminOrReadOnly]
    owner_field = "auteur"                                   # lu par IsOwnerOrAdminOrReadOnly
    filterset_class = ArticleFilter
    search_fields = ["titre", "contenu"]
    ordering_fields = ["publie_le", "titre", "nb_commentaires"]
    ordering = ["-publie_le"]

    def get_queryset(self):
        qs = (Article.objects.select_related("auteur").prefetch_related("categories")
              .annotate(nb_commentaires=Count("commentaires", distinct=True)))
        if self.action == "retrieve":
            qs = qs.prefetch_related(Prefetch(
                "commentaires", queryset=Commentaire.objects.filter(valide=True).select_related("auteur"),
                to_attr="commentaires_valides"))
        user = self.request.user
        if user.is_staff or user.has_perm("blog.publish_article"):
            return qs                                        # administrateurs et éditeurs : tout voir
        if user.is_authenticated:                            # publiés + ses propres brouillons
            return qs.filter(Q(statut=Article.Statut.PUBLIE, publie_le__lte=timezone.now()) | Q(auteur=user))
        return qs.publies()                                  # anonyme : publiés seulement

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ArticleDetailSerializer
        if self.action == "archiver":
            return BulkArchiveSerializer
        return ArticleSerializer

    def perform_create(self, serializer):
        serializer.save(auteur=self.request.user)            # l'auteur vient du JWT, jamais du corps

    @extend_schema(request=None, responses=inline_serializer("PublishResult", {
        "statut": serializers.CharField(), "publie_le": serializers.DateTimeField()}))
    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated, HasPublishPermission])
    def publier(self, request, pk=None):                     # POST /articles/{id}/publier/
        article = self.get_object()
        article.publier()
        return Response({"statut": article.statut, "publie_le": article.publie_le})

    @extend_schema(request=BulkArchiveSerializer,
                   responses=inline_serializer("BulkArchiveResult", {"archives": serializers.IntegerField()}))
    @action(detail=False, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def archiver(self, request):                             # POST /articles/archiver/  {"ids": [1, 2, 3]}
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        qs = Article.objects.filter(pk__in=serializer.validated_data["ids"])
        if not request.user.is_staff:
            qs = qs.filter(auteur=request.user)              # on n'archive que ses propres articles
        count = qs.update(statut=Article.Statut.ARCHIVE, modifie_le=timezone.now())   # update() contourne auto_now
        return Response({"archives": count}, status=status.HTTP_200_OK)


class CommentaireViewSet(viewsets.ModelViewSet):
    serializer_class = CommentaireSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrAdminOrReadOnly]
    owner_field = "auteur"
    filterset_fields = ["article"]
    ordering_fields = ["cree_le"]

    def get_queryset(self):
        qs = Commentaire.objects.select_related("auteur", "article")
        return qs if self.request.user.is_staff else qs.filter(valide=True)

    def perform_create(self, serializer):
        serializer.save(auteur=self.request.user)


class CategorieViewSet(viewsets.ModelViewSet):
    queryset = Categorie.objects.all()                       # exigé par DjangoModelPermissions
    serializer_class = CategorieSerializer
    permission_classes = [permissions.DjangoModelPermissionsOrAnonReadOnly]
    lookup_field = "slug"                                    # /categories/python/ au lieu de /categories/3/
    search_fields = ["nom"]


@method_decorator(cache_page(60), name="dispatch")           # réponse mise en cache 60 s (identique pour tous)
class BlogStatsView(APIView):
    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    @extend_schema(responses=inline_serializer("BlogStats", {"articles_publies": serializers.IntegerField(),
                                                             "categories": serializers.IntegerField()}))
    def get(self, request):
        return Response({"articles_publies": Article.objects.publies().count(), "categories": Categorie.objects.count()})
```

Les sérialiseurs du blog ont été présentés au chapitre des sérialiseurs (`ArticleSerializer`, `ArticleDetailSerializer`, `CommentaireSerializer`, `CategorieSerializer`, `BulkArchiveSerializer`). Fichier complet :

```python
# apps/blog/serializers.py
from django.utils import timezone
from rest_framework import serializers

from .models import Article, Categorie, Commentaire


class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = ["id", "nom", "slug"]


class CommentaireSerializer(serializers.ModelSerializer):
    auteur = serializers.StringRelatedField(read_only=True)                 # fixé par la vue, jamais par le client

    class Meta:
        model = Commentaire
        fields = ["id", "article", "auteur", "texte", "cree_le", "valide"]
        read_only_fields = ["id", "cree_le", "valide"]

    def validate_article(self, article):
        if self.instance is not None and article != self.instance.article:   # on ne « déménage » pas un commentaire
            raise serializers.ValidationError("L'article d'un commentaire ne peut pas être modifié.")
        if article.statut != Article.Statut.PUBLIE:
            raise serializers.ValidationError("Les commentaires sont réservés aux articles publiés.")
        return article


class ArticleSerializer(serializers.ModelSerializer):
    auteur = serializers.StringRelatedField(read_only=True)
    categories = serializers.SlugRelatedField(slug_field="slug", many=True, queryset=Categorie.objects.all(), required=False)
    nb_commentaires = serializers.IntegerField(read_only=True)             # annotation du QuerySet

    class Meta:
        model = Article
        fields = ["id", "titre", "slug", "contenu", "auteur", "categories", "statut", "publie_le", "nb_commentaires"]
        read_only_fields = ["id", "publie_le"]
        validators = []          # désactive l'UniqueForDateValidator auto-généré (il exige slug ET publie_le, même en PATCH)

    def validate_titre(self, value: str) -> str:
        if len(value) < 5:
            raise serializers.ValidationError("Titre trop court.")
        return value

    def validate_statut(self, value):
        user = self.context["request"].user
        if value == Article.Statut.PUBLIE and not (user.is_staff or user.has_perm("blog.publish_article")):
            raise serializers.ValidationError("Vous n'avez pas le droit de publier : utilisez le statut « brouillon ».")
        return value

    def validate(self, attrs):
        statut = attrs.get("statut", getattr(self.instance, "statut", None))
        contenu = attrs.get("contenu", getattr(self.instance, "contenu", ""))
        if statut == Article.Statut.PUBLIE and not contenu:
            raise serializers.ValidationError("Contenu requis pour publier.")
        self._check_slug_unique_for_day(attrs)
        return attrs

    def _check_slug_unique_for_day(self, attrs):
        """Reproduit unique_for_date="publie_le" : un slug ne peut servir qu'une fois par jour."""
        slug = attrs.get("slug", getattr(self.instance, "slug", None))
        day = (self.instance.publie_le if self.instance else timezone.now()).date()
        duplicates = Article.objects.filter(slug=slug, publie_le__date=day)
        if self.instance:
            duplicates = duplicates.exclude(pk=self.instance.pk)
        if duplicates.exists():
            raise serializers.ValidationError({"slug": "Ce slug est déjà utilisé pour cette date."})


class ArticleDetailSerializer(ArticleSerializer):
    """Lecture d'un article : catégories et commentaires validés imbriqués (objets complets)."""
    categories = CategorieSerializer(many=True, read_only=True)
    commentaires = CommentaireSerializer(many=True, read_only=True, source="commentaires_valides")

    class Meta(ArticleSerializer.Meta):
        fields = ArticleSerializer.Meta.fields + ["commentaires", "cree_le", "modifie_le"]


class BulkArchiveSerializer(serializers.Serializer):
    ids = serializers.ListField(child=serializers.IntegerField(min_value=1), allow_empty=False, max_length=100)
```

### Boutique : filtres, vues

```python
# apps/boutique/filters.py
import django_filters

from .models import Produit


class ProduitFilter(django_filters.FilterSet):
    prix_min = django_filters.NumberFilter(field_name="prix_ttc", lookup_expr="gte")
    prix_max = django_filters.NumberFilter(field_name="prix_ttc", lookup_expr="lte")
    en_stock = django_filters.BooleanFilter(method="filter_en_stock")

    class Meta:
        model = Produit
        fields = []

    def filter_en_stock(self, queryset, name, value):
        return queryset.filter(quantite__gt=0) if value else queryset.filter(quantite=0)
```

```python
# apps/boutique/views_api.py
from django.db import transaction
from django.db.models import Prefetch
from drf_spectacular.utils import extend_schema, inline_serializer
from rest_framework import mixins, permissions, serializers, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from config.permissions import IsAdminOrReadOnly

from .filters import ProduitFilter
from .models import Commande, LigneCommande, Produit
from .serializers import CommandeSerializer, ProduitSerializer


STATUT_RESPONSE = inline_serializer("CommandeStatut", {"statut": serializers.CharField()})     # défini UNE fois : même nom = même composant


class ProduitViewSet(viewsets.ModelViewSet):
    queryset = Produit.objects.order_by("nom")
    serializer_class = ProduitSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_class = ProduitFilter
    search_fields = ["nom"]
    ordering_fields = ["nom", "prix_ht", "prix_ttc"]


class CommandeViewSet(mixins.CreateModelMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin,
                      viewsets.GenericViewSet):
    """Pas de PUT/PATCH/DELETE : une commande évolue par des ACTIONS métier (payer, annuler)."""
    serializer_class = CommandeSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["statut"]
    ordering_fields = ["cree_le"]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):          # génération du schéma : pas d'utilisateur réel
            return Commande.objects.none()
        qs = (Commande.objects.select_related("client")
              .prefetch_related(Prefetch("lignes", queryset=LigneCommande.objects.select_related("produit"))))
        return qs if self.request.user.is_staff else qs.filter(client=self.request.user)   # isolation des données

    @extend_schema(request=None, responses=STATUT_RESPONSE)
    @action(detail=True, methods=["post"])
    def payer(self, request, pk=None):
        commande = self.get_object()
        if commande.statut != Commande.Statut.PANIER:
            raise ValidationError("Seule une commande en attente peut être payée.")
        commande.statut = Commande.Statut.PAYEE
        commande.save(update_fields=["statut"])
        return Response({"statut": commande.statut})

    @extend_schema(request=None, responses=STATUT_RESPONSE)
    @action(detail=True, methods=["post"])
    def annuler(self, request, pk=None):
        commande = self.get_object()
        if commande.statut != Commande.Statut.PANIER:
            raise ValidationError("Seule une commande en attente peut être annulée.")
        with transaction.atomic():
            for ligne in commande.lignes.all():                 # remise en stock
                Produit.objects.filter(pk=ligne.produit_id).update(quantite=ligne.produit.quantite + ligne.quantite)
            commande.statut = Commande.Statut.ANNULEE
            commande.save(update_fields=["statut"])
        return Response({"statut": commande.statut})
```

Les sérialiseurs de la boutique (`ProduitSerializer`, `LigneCommandeSerializer`, `CommandeSerializer`) sont au chapitre des sérialiseurs ; ceux des comptes, les vues et les routes d'authentification au chapitre « Gestion des comptes ».

### Scénario complet en HTTP

```bash
# 1. Inscription, puis clic sur le lien reçu par e-mail
curl -X POST localhost:8000/api/v1/auth/register/ -H "Content-Type: application/json" \
  -d '{"email":"alice@exemple.fr","nom_complet":"Alice","password":"Sup3r-Mot-de-passe!","password_confirm":"Sup3r-Mot-de-passe!"}'
curl -X POST localhost:8000/api/v1/auth/verify-email/ -H "Content-Type: application/json" -d '{"uid":"MQ","token":"…"}'

# 2. Connexion : on récupère access + refresh
curl -X POST localhost:8000/api/v1/auth/login/ -H "Content-Type: application/json" \
  -d '{"email":"alice@exemple.fr","password":"Sup3r-Mot-de-passe!"}'
export ACCESS=eyJ…   REFRESH=eyJ…

# 3. Créer un brouillon (l'auteur vient du jeton)
curl -X POST localhost:8000/api/v1/articles/ -H "Authorization: Bearer $ACCESS" -H "Content-Type: application/json" \
  -d '{"titre":"Apprendre DRF","slug":"apprendre-drf","contenu":"…","statut":"brouillon"}'

# 4. Lecture publique, filtrée, paginée
curl "localhost:8000/api/v1/articles/?search=drf&ordering=-publie_le&page=1"

# 5. Commander (administrateur : créer le produit d'abord)
curl -X POST localhost:8000/api/v1/commandes/ -H "Authorization: Bearer $ACCESS" -H "Content-Type: application/json" \
  -d '{"lignes":[{"produit":1,"quantite":2}]}'
curl -X POST localhost:8000/api/v1/commandes/<uuid>/payer/ -H "Authorization: Bearer $ACCESS"

# 6. Renouveler puis se déconnecter
curl -X POST localhost:8000/api/v1/auth/token/refresh/ -H "Content-Type: application/json" -d "{\"refresh\":\"$REFRESH\"}"
curl -X POST localhost:8000/api/v1/auth/logout/ -H "Content-Type: application/json" -d "{\"refresh\":\"$REFRESH\"}"
```

### Tests automatisés du projet

Les trois fichiers ci-dessous couvrent les comptes, le blog et la boutique ; `helpers.py` (chapitre « Tests d'API ») fournit les fabriques.

**`apps/comptes/tests/test_auth.py`** : inscription, vérification, JWT, profil, CRUD administrateur (27 tests).

```python
# apps/comptes/tests/test_auth.py
import re

from django.core import mail
from django.core.cache import cache
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken
from rest_framework_simplejwt.tokens import RefreshToken

from .helpers import PASSWORD, User, authenticate, make_admin, make_user

REGISTER = "/api/v1/auth/register/"
LOGIN = "/api/v1/auth/login/"
REFRESH = "/api/v1/auth/token/refresh/"
LOGOUT = "/api/v1/auth/logout/"
ME = "/api/v1/auth/me/"


class RegisterTests(APITestCase):
    def setUp(self):
        cache.clear()                                   # le throttling s'appuie sur le cache : on repart de zéro

    def payload(self, **over):
        data = {"email": "bob@exemple.fr", "nom_complet": "Bob", "password": PASSWORD, "password_confirm": PASSWORD}
        return {**data, **over}

    def test_register_creates_inactive_user_and_sends_mail(self):
        r = self.client.post(REGISTER, self.payload(), format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        self.assertNotIn("password", r.data["user"])
        user = User.objects.get(email="bob@exemple.fr")
        self.assertFalse(user.is_active)                        # inactif tant que l'e-mail n'est pas confirmé
        self.assertNotEqual(user.password, PASSWORD)            # haché, jamais en clair
        self.assertTrue(user.password.startswith(("pbkdf2_", "argon2", "scrypt", "bcrypt")))
        self.assertEqual(len(mail.outbox), 1)

    def test_register_cannot_set_privileges(self):
        self.client.post(REGISTER, self.payload(is_staff=True, is_superuser=True), format="json")
        user = User.objects.get(email="bob@exemple.fr")
        self.assertFalse(user.is_staff or user.is_superuser)    # mass assignment impossible

    def test_duplicate_email_is_case_insensitive(self):
        make_user("bob@exemple.fr")
        r = self.client.post(REGISTER, self.payload(email="BOB@exemple.fr"), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("email", r.data["erreur"]["details"])

    def test_password_confirmation_and_strength(self):
        r = self.client.post(REGISTER, self.payload(password_confirm="autre"), format="json")
        self.assertIn("password_confirm", r.data["erreur"]["details"])
        r = self.client.post(REGISTER, self.payload(password="12345678", password_confirm="12345678"), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("password", r.data["erreur"]["details"])

    def test_verify_email_activates_account_once(self):
        self.client.post(REGISTER, self.payload(), format="json")
        match = re.search(r"uid=(?P<uid>[^&]+)&token=(?P<token>\S+)", mail.outbox[0].body)
        body = {"uid": match["uid"], "token": match["token"]}
        r = self.client.post("/api/v1/auth/verify-email/", body, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(User.objects.get(email="bob@exemple.fr").is_active)
        r = self.client.post("/api/v1/auth/verify-email/", body, format="json")      # lien à usage unique
        self.assertEqual(r.status_code, 400)

    def test_garbage_token_on_public_route_is_ignored(self):
        self.client.credentials(HTTP_AUTHORIZATION="Bearer n-importe-quoi")
        r = self.client.post(REGISTER, self.payload(), format="json")
        self.assertEqual(r.status_code, 201)                     # authentication_classes = [] sur la route publique


class LoginAndTokensTests(APITestCase):
    def setUp(self):
        cache.clear()
        self.user = make_user()

    def login(self, password=PASSWORD):
        return self.client.post(LOGIN, {"email": self.user.email, "password": password}, format="json")

    def test_login_returns_tokens_and_user(self):
        r = self.login()
        self.assertEqual(r.status_code, 200)
        self.assertEqual({"refresh", "access", "user"}, set(r.data))
        self.assertEqual(r.data["user"]["email"], "alice@exemple.fr")
        self.assertNotIn("password", r.data["user"])

    def test_bad_credentials_and_inactive_account_give_401(self):
        self.assertEqual(self.login("mauvais").status_code, 401)
        self.user.is_active = False
        self.user.save()
        self.assertEqual(self.login().status_code, 401)

    def test_login_is_throttled(self):
        codes = [self.login("mauvais").status_code for _ in range(6)]
        self.assertEqual(codes[:5], [401] * 5)
        self.assertEqual(codes[5], 429)                          # 6e tentative dans la minute

    def test_protected_route_requires_valid_bearer(self):
        self.assertEqual(self.client.get(ME).status_code, 401)   # pas d'en-tête
        self.client.credentials(HTTP_AUTHORIZATION="Bearer abc.def.ghi")
        r = self.client.get(ME)
        self.assertEqual(r.status_code, 401)
        self.assertEqual(r.data["erreur"]["details"]["code"], "token_not_valid")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.login().data['access']}")
        self.assertEqual(self.client.get(ME).status_code, 200)

    def test_refresh_token_cannot_be_used_as_access_token(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.login().data['refresh']}")
        self.assertEqual(self.client.get(ME).status_code, 401)

    def test_refresh_rotates_and_blacklists_old_token(self):
        old = self.login().data["refresh"]
        r = self.client.post(REFRESH, {"refresh": old}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertNotEqual(r.data["refresh"], old)              # ROTATE_REFRESH_TOKENS
        again = self.client.post(REFRESH, {"refresh": old}, format="json")
        self.assertEqual(again.status_code, 401)                 # BLACKLIST_AFTER_ROTATION : ancien refresh mort

    def test_logout_blacklists_refresh_token(self):
        refresh = self.login().data["refresh"]
        self.assertEqual(self.client.post(LOGOUT, {"refresh": refresh}, format="json").status_code, 204)
        self.assertEqual(BlacklistedToken.objects.count(), 1)
        self.assertEqual(self.client.post(REFRESH, {"refresh": refresh}, format="json").status_code, 401)
        self.assertEqual(self.client.post(LOGOUT, {"refresh": "xxx"}, format="json").status_code, 400)

    def test_access_token_survives_logout_until_expiry(self):
        """Limite à connaître : on ne peut pas « révoquer » un access token déjà émis."""
        data = self.login().data
        self.client.post(LOGOUT, {"refresh": data["refresh"]}, format="json")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {data['access']}")
        self.assertEqual(self.client.get(ME).status_code, 200)


class ProfileTests(APITestCase):
    def setUp(self):
        cache.clear()
        self.user = make_user()
        authenticate(self.client, self.user)

    def test_get_me(self):
        r = self.client.get(ME)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["role"], "user")

    def test_patch_me_updates_name_and_ignores_privileges(self):
        r = self.client.patch(ME, {"nom_complet": "Alice M.", "is_staff": True, "groups": [1]}, format="json")
        self.assertEqual(r.status_code, 200)
        self.user.refresh_from_db()
        self.assertEqual(self.user.nom_complet, "Alice M.")
        self.assertFalse(self.user.is_staff)

    def test_email_change_requires_current_password(self):
        r = self.client.patch(ME, {"email": "nouveau@exemple.fr"}, format="json")
        self.assertEqual(r.status_code, 400)
        r = self.client.patch(ME, {"email": "nouveau@exemple.fr", "current_password": PASSWORD}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["email"], "nouveau@exemple.fr")

    def test_email_change_to_existing_address_fails(self):
        make_user("bob@exemple.fr")
        r = self.client.patch(ME, {"email": "Bob@exemple.fr", "current_password": PASSWORD}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_change_password(self):
        refresh = str(RefreshToken.for_user(self.user))
        url = "/api/v1/auth/change-password/"
        bad = {"old_password": "faux", "new_password": "Nouveau-Mdp-9876!", "new_password_confirm": "Nouveau-Mdp-9876!"}
        self.assertEqual(self.client.post(url, bad, format="json").status_code, 400)
        good = {**bad, "old_password": PASSWORD}
        self.assertEqual(self.client.post(url, good, format="json").status_code, 200)
        self.assertEqual(self.client.post(REFRESH, {"refresh": refresh}, format="json").status_code, 401)   # sessions révoquées
        self.client.credentials()
        ok = self.client.post(LOGIN, {"email": self.user.email, "password": "Nouveau-Mdp-9876!"}, format="json")
        self.assertEqual(ok.status_code, 200)

    def test_delete_me_is_soft_delete(self):
        self.assertEqual(self.client.delete(ME).status_code, 204)
        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())   # la ligne existe toujours
        self.client.credentials()
        r = self.client.post(LOGIN, {"email": self.user.email, "password": PASSWORD}, format="json")
        self.assertEqual(r.status_code, 401)

    def test_admin_cannot_delete_own_account_through_api(self):
        authenticate(self.client, make_admin())
        self.assertEqual(self.client.delete(ME).status_code, 403)


class UserAdminTests(APITestCase):
    def setUp(self):
        cache.clear()
        self.user = make_user()
        self.other = make_user("bob@exemple.fr", nom_complet="Bob")
        self.admin = make_admin()

    def test_list_is_admin_only(self):
        self.assertEqual(self.client.get("/api/v1/users/").status_code, 401)       # anonyme
        authenticate(self.client, self.user)
        self.assertEqual(self.client.get("/api/v1/users/").status_code, 403)       # connecté mais pas admin
        authenticate(self.client, self.admin)
        r = self.client.get("/api/v1/users/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["count"], 3)
        self.assertNotIn("password", r.data["results"][0])

    def test_retrieve_self_or_admin_only(self):
        authenticate(self.client, self.user)
        self.assertEqual(self.client.get(f"/api/v1/users/{self.user.pk}/").status_code, 200)
        self.assertEqual(self.client.get(f"/api/v1/users/{self.other.pk}/").status_code, 403)
        self.assertEqual(self.client.get("/api/v1/users/9999/").status_code, 404)
        authenticate(self.client, self.admin)
        self.assertEqual(self.client.get(f"/api/v1/users/{self.other.pk}/").status_code, 200)

    def test_only_admin_can_patch_users_and_cannot_grant_staff(self):
        url = f"/api/v1/users/{self.other.pk}/"
        authenticate(self.client, self.user)
        self.assertEqual(self.client.patch(url, {"nom_complet": "X"}, format="json").status_code, 403)
        authenticate(self.client, self.admin)
        r = self.client.patch(url, {"nom_complet": "Robert", "is_staff": True, "is_active": False}, format="json")
        self.assertEqual(r.status_code, 200)
        self.other.refresh_from_db()
        self.assertEqual(self.other.nom_complet, "Robert")
        self.assertFalse(self.other.is_active)
        self.assertFalse(self.other.is_staff)                                       # is_staff est en lecture seule

    def test_staff_cannot_modify_superuser(self):
        boss = User.objects.create_superuser(email="root@exemple.fr", password=PASSWORD)
        authenticate(self.client, self.admin)
        self.assertEqual(self.client.patch(f"/api/v1/users/{boss.pk}/", {"nom_complet": "x"}, format="json").status_code, 403)

    def test_admin_soft_deletes_user_but_admin_accounts_are_protected(self):
        authenticate(self.client, self.admin)
        self.assertEqual(self.client.delete(f"/api/v1/users/{self.other.pk}/").status_code, 204)
        self.other.refresh_from_db()
        self.assertFalse(self.other.is_active)
        other_admin = make_admin("admin2@exemple.fr")
        self.assertEqual(self.client.delete(f"/api/v1/users/{other_admin.pk}/").status_code, 403)

    def test_put_is_not_allowed(self):
        authenticate(self.client, self.admin)
        self.assertEqual(self.client.put(f"/api/v1/users/{self.other.pk}/", {}, format="json").status_code, 405)
```

**`apps/blog/tests/test_api.py`** : sérialiseur, CRUD, visibilité, permissions, filtres, pagination, N+1, cache (21 tests).

```python
# apps/blog/tests/test_api.py
from datetime import timedelta

from django.core.cache import cache
from django.utils import timezone
from rest_framework.test import APIRequestFactory, APITestCase

from apps.blog.models import Article, Categorie, Commentaire
from apps.blog.serializers import ArticleSerializer
from apps.comptes.tests.helpers import authenticate, make_admin, make_editor, make_user

ARTICLES = "/api/v1/articles/"


def make_article(auteur, titre="Un titre valide", statut="publie", **extra):
    extra.setdefault("slug", titre.lower().replace(" ", "-"))
    return Article.objects.create(auteur=auteur, titre=titre, contenu="Contenu…", statut=statut, **extra)


class ArticleSerializerTests(APITestCase):
    """Tests unitaires de sérialiseur : pas de HTTP, juste la validation."""

    def setUp(self):
        self.user = make_user()
        request = APIRequestFactory().post("/")
        request.user = self.user
        self.context = {"request": request}

    def test_short_title_is_rejected(self):
        s = ArticleSerializer(data={"titre": "abc", "slug": "abc", "contenu": "x"}, context=self.context)
        self.assertFalse(s.is_valid())
        self.assertEqual(list(s.errors), ["titre"])

    def test_ordinary_user_cannot_publish(self):
        s = ArticleSerializer(data={"titre": "Titre valide", "slug": "t", "contenu": "x", "statut": "publie"}, context=self.context)
        self.assertFalse(s.is_valid())
        self.assertIn("statut", s.errors)

    def test_read_only_fields_are_ignored_on_input(self):
        s = ArticleSerializer(data={"titre": "Titre valide", "slug": "t", "contenu": "x", "id": 99, "auteur": "pirate"},
                              context=self.context)
        self.assertTrue(s.is_valid(), s.errors)
        self.assertNotIn("id", s.validated_data)
        self.assertNotIn("auteur", s.validated_data)


class ArticleAPITests(APITestCase):
    def setUp(self):
        cache.clear()
        self.alice = make_user()
        self.bob = make_user("bob@exemple.fr", nom_complet="Bob")
        self.admin = make_admin()
        self.editor = make_editor()

    # ── création ──
    def test_anonymous_cannot_create(self):
        r = self.client.post(ARTICLES, {}, format="json")
        self.assertEqual(r.status_code, 401)
        self.assertEqual(r.data["erreur"]["code"], 401)

    def test_create_sets_author_from_token_and_ignores_client_value(self):
        authenticate(self.client, self.alice)
        data = {"titre": "Titre valide", "slug": "titre-valide", "contenu": "Corps", "statut": "brouillon",
                "auteur": self.bob.pk}                               # tentative de mass assignment
        r = self.client.post(ARTICLES, data, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(Article.objects.get().auteur, self.alice)

    def test_validation_errors_use_uniform_format(self):
        authenticate(self.client, self.alice)
        r = self.client.post(ARTICLES, {"titre": "abc", "slug": "x", "contenu": "y"}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.data["erreur"]["details"]["titre"], ["Titre trop court."])

    def test_ordinary_user_cannot_create_published_article(self):
        authenticate(self.client, self.alice)
        r = self.client.post(ARTICLES, {"titre": "Titre valide", "slug": "t", "contenu": "c", "statut": "publie"}, format="json")
        self.assertEqual(r.status_code, 400)

    # ── visibilité ──
    def test_visibility_of_drafts(self):
        make_article(self.alice, "Article public")
        draft = make_article(self.alice, "Brouillon prive", statut="brouillon")
        self.assertEqual(self.client.get(ARTICLES).data["count"], 1)           # anonyme
        authenticate(self.client, self.bob)
        self.assertEqual(self.client.get(ARTICLES).data["count"], 1)           # autre utilisateur
        self.assertEqual(self.client.get(f"{ARTICLES}{draft.pk}/").status_code, 404)   # 404, pas 403 : on ne révèle rien
        authenticate(self.client, self.alice)
        self.assertEqual(self.client.get(ARTICLES).data["count"], 2)           # l'auteur voit son brouillon
        authenticate(self.client, self.admin)
        self.assertEqual(self.client.get(ARTICLES).data["count"], 2)

    # ── permissions objet ──
    def test_only_owner_or_admin_can_modify_or_delete(self):
        article = make_article(self.alice)
        url = f"{ARTICLES}{article.pk}/"
        self.assertEqual(self.client.patch(url, {"titre": "Nouveau titre"}, format="json").status_code, 401)
        authenticate(self.client, self.bob)
        self.assertEqual(self.client.patch(url, {"titre": "Nouveau titre"}, format="json").status_code, 403)
        self.assertEqual(self.client.delete(url).status_code, 403)
        authenticate(self.client, self.alice)
        self.assertEqual(self.client.patch(url, {"titre": "Nouveau titre"}, format="json").status_code, 200)
        authenticate(self.client, self.admin)
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertFalse(Article.objects.exists())

    def test_put_requires_all_required_fields_but_patch_does_not(self):
        article = make_article(self.alice)
        authenticate(self.client, self.alice)
        url = f"{ARTICLES}{article.pk}/"
        self.assertEqual(self.client.put(url, {"titre": "Nouveau titre"}, format="json").status_code, 400)
        self.assertEqual(self.client.patch(url, {"titre": "Nouveau titre"}, format="json").status_code, 200)

    def test_slug_must_be_unique_per_day(self):
        make_article(self.alice, "Premier article", slug="mon-slug")
        authenticate(self.client, self.alice)
        data = {"titre": "Deuxième article", "slug": "mon-slug", "contenu": "c", "statut": "brouillon"}
        r = self.client.post(ARTICLES, data, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("slug", r.data["erreur"]["details"])

    def test_not_found_uses_uniform_format(self):
        r = self.client.get(f"{ARTICLES}9999/")
        self.assertEqual(r.status_code, 404)
        self.assertEqual(r.data["erreur"]["code"], 404)

    # ── actions ──
    def test_publish_requires_django_permission(self):
        article = make_article(self.alice, statut="brouillon")
        url = f"{ARTICLES}{article.pk}/publier/"
        authenticate(self.client, self.alice)
        self.assertEqual(self.client.post(url).status_code, 403)               # son propre brouillon, mais pas la permission
        authenticate(self.client, self.editor)
        r = self.client.post(url)
        self.assertEqual(r.status_code, 200)
        article.refresh_from_db()
        self.assertEqual(article.statut, "publie")

    def test_bulk_archive_only_touches_own_articles(self):
        mine = make_article(self.alice, "Mon article un")
        theirs = make_article(self.bob, "Article de Bob")
        authenticate(self.client, self.alice)
        r = self.client.post(f"{ARTICLES}archiver/", {"ids": [mine.pk, theirs.pk]}, format="json")
        self.assertEqual(r.data, {"archives": 1})
        mine.refresh_from_db(); theirs.refresh_from_db()
        self.assertEqual((mine.statut, theirs.statut), ("archive", "publie"))
        self.assertEqual(self.client.post(f"{ARTICLES}archiver/", {"ids": []}, format="json").status_code, 400)

    # ── détail imbriqué ──
    def test_detail_nests_categories_and_valid_comments(self):
        article = make_article(self.alice)
        article.categories.add(Categorie.objects.create(nom="Python", slug="python"))
        Commentaire.objects.create(article=article, auteur=self.bob, texte="Bravo")
        Commentaire.objects.create(article=article, auteur=self.bob, texte="Spam", valide=False)
        r = self.client.get(f"{ARTICLES}{article.pk}/")
        self.assertEqual(r.data["categories"], [{"id": 1, "nom": "Python", "slug": "python"}])
        self.assertEqual([c["texte"] for c in r.data["commentaires"]], ["Bravo"])

    # ── pagination, filtre, recherche, tri ──
    def test_pagination_filter_search_ordering(self):
        cat = Categorie.objects.create(nom="Django", slug="django")
        now = timezone.now()
        for i in range(25):
            a = make_article(self.alice, f"Article numero {i:02d}", publie_le=now - timedelta(days=i))
            if i % 5 == 0:
                a.categories.add(cat)
        page1 = self.client.get(ARTICLES).data
        self.assertEqual((page1["count"], len(page1["results"])), (25, 20))
        self.assertIsNotNone(page1["next"])
        self.assertEqual(len(self.client.get(ARTICLES, {"page": 2}).data["results"]), 5)
        self.assertEqual(self.client.get(ARTICLES, {"page": 99}).status_code, 404)             # page hors limites
        self.assertEqual(len(self.client.get(ARTICLES, {"page_size": 5}).data["results"]), 5)
        self.assertEqual(self.client.get(ARTICLES, {"categorie": "django"}).data["count"], 5)
        self.assertEqual(self.client.get(ARTICLES, {"search": "numero 07"}).data["count"], 1)
        first = self.client.get(ARTICLES, {"ordering": "titre"}).data["results"][0]
        self.assertEqual(first["titre"], "Article numero 00")

    def test_list_uses_constant_number_of_queries(self):
        for i in range(10):
            a = make_article(self.alice, f"Article numero {i:02d}")
            a.categories.add(Categorie.objects.create(nom=f"Cat {i}", slug=f"cat-{i}"))
        with self.assertNumQueries(3):            # count + articles(+auteur) + categories ; pas de N+1
            self.client.get(ARTICLES)

    def test_stats_endpoint_is_cached(self):
        make_article(self.alice)
        self.assertEqual(self.client.get("/api/v1/blog/stats/").data["articles_publies"], 1)
        make_article(self.alice, "Un autre article")
        self.assertEqual(self.client.get("/api/v1/blog/stats/").data["articles_publies"], 1)   # réponse en cache


class CommentaireAndCategorieTests(APITestCase):
    def setUp(self):
        cache.clear()
        self.alice = make_user()
        self.bob = make_user("bob@exemple.fr", nom_complet="Bob")
        self.article = make_article(self.alice)

    def test_comment_flow_and_ownership(self):
        authenticate(self.client, self.bob)
        r = self.client.post("/api/v1/commentaires/", {"article": self.article.pk, "texte": "Super"}, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["auteur"], "bob@exemple.fr")
        url = f"/api/v1/commentaires/{r.data['id']}/"
        authenticate(self.client, self.alice)
        self.assertEqual(self.client.delete(url).status_code, 403)             # l'auteur de l'ARTICLE n'est pas l'auteur du commentaire
        authenticate(self.client, self.bob)
        self.assertEqual(self.client.delete(url).status_code, 204)

    def test_cannot_comment_on_draft(self):
        draft = make_article(self.alice, "Brouillon prive", statut="brouillon")
        authenticate(self.client, self.bob)
        r = self.client.post("/api/v1/commentaires/", {"article": draft.pk, "texte": "x"}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_categories_use_model_permissions(self):
        self.assertEqual(self.client.get("/api/v1/categories/").status_code, 200)                      # lecture anonyme
        self.assertEqual(self.client.post("/api/v1/categories/", {"nom": "X", "slug": "x"}, format="json").status_code, 401)
        authenticate(self.client, self.bob)
        self.assertEqual(self.client.post("/api/v1/categories/", {"nom": "X", "slug": "x"}, format="json").status_code, 403)
        authenticate(self.client, make_editor())
        r = self.client.post("/api/v1/categories/", {"nom": "Python", "slug": "python"}, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(self.client.get("/api/v1/categories/python/").status_code, 200)               # lookup_field = "slug"
```

**`apps/boutique/tests/test_api.py`** : produits, upload, commandes transactionnelles (13 tests).

```python
# apps/boutique/tests/test_api.py
import io
import shutil
import tempfile
from decimal import Decimal

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings
from PIL import Image
from rest_framework.test import APITestCase

from apps.boutique.models import Commande, Produit
from apps.comptes.tests.helpers import authenticate, make_admin, make_user

PRODUITS = "/api/v1/produits/"
COMMANDES = "/api/v1/commandes/"


def make_image(name="photo.png"):
    buffer = io.BytesIO()
    Image.new("RGB", (10, 10), "red").save(buffer, format="PNG")
    return SimpleUploadedFile(name, buffer.getvalue(), content_type="image/png")


class ProduitAPITests(APITestCase):
    def setUp(self):
        self.admin, self.user = make_admin(), make_user()
        self.media = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.media, ignore_errors=True)

    def test_read_public_write_admin_only(self):
        self.assertEqual(self.client.get(PRODUITS).status_code, 200)
        data = {"nom": "Clavier", "prix_ht": "50.00", "quantite": 10}
        self.assertEqual(self.client.post(PRODUITS, data, format="json").status_code, 401)
        authenticate(self.client, self.user)
        self.assertEqual(self.client.post(PRODUITS, data, format="json").status_code, 403)
        authenticate(self.client, self.admin)
        r = self.client.post(PRODUITS, data, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(Decimal(r.data["prix_ttc"]), Decimal("60.00"))      # colonne générée, en lecture seule

    def test_client_cannot_write_generated_price(self):
        authenticate(self.client, self.admin)
        r = self.client.post(PRODUITS, {"nom": "X", "prix_ht": "10.00", "prix_ttc": "1.00"}, format="json")
        self.assertEqual(Decimal(r.data["prix_ttc"]), Decimal("12.00"))

    def test_invalid_price(self):
        authenticate(self.client, self.admin)
        r = self.client.post(PRODUITS, {"nom": "X", "prix_ht": "-5"}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_image_upload_multipart(self):
        authenticate(self.client, self.admin)
        with override_settings(MEDIA_ROOT=self.media):
            r = self.client.post(PRODUITS, {"nom": "Souris", "prix_ht": "20.00", "image": make_image()}, format="multipart")
        self.assertEqual(r.status_code, 201)
        self.assertTrue(r.data["image"].endswith(".png"))

    def test_non_image_upload_is_rejected(self):
        authenticate(self.client, self.admin)
        fake = SimpleUploadedFile("virus.png", b"pas une image", content_type="image/png")
        r = self.client.post(PRODUITS, {"nom": "Souris", "prix_ht": "20.00", "image": fake}, format="multipart")
        self.assertEqual(r.status_code, 400)

    def test_filters(self):
        Produit.objects.create(nom="Clavier", prix_ht="50", quantite=3)
        Produit.objects.create(nom="Écran", prix_ht="200", quantite=0)
        self.assertEqual(self.client.get(PRODUITS, {"prix_max": 100}).data["count"], 1)
        self.assertEqual(self.client.get(PRODUITS, {"en_stock": "true"}).data["count"], 1)
        self.assertEqual(self.client.get(PRODUITS, {"search": "cran"}).data["count"], 1)


class CommandeAPITests(APITestCase):
    def setUp(self):
        self.alice, self.bob = make_user(), make_user("bob@exemple.fr", nom_complet="Bob")
        self.clavier = Produit.objects.create(nom="Clavier", prix_ht="50.00", quantite=5)
        self.ecran = Produit.objects.create(nom="Écran", prix_ht="200.00", quantite=1)

    def order(self, *lines):
        return {"lignes": [{"produit": p.pk, "quantite": q} for p, q in lines]}

    def test_create_order_computes_total_and_decrements_stock(self):
        authenticate(self.client, self.alice)
        r = self.client.post(COMMANDES, self.order((self.clavier, 2), (self.ecran, 1)), format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["statut"], "panier")
        self.assertEqual(r.data["total_ttc"], "360.00")                    # (2×50 + 200) × 1,2
        self.assertEqual(r.data["lignes"][0]["produit_nom"], "Clavier")
        self.clavier.refresh_from_db()
        self.assertEqual(self.clavier.quantite, 3)

    def test_client_cannot_choose_price_or_status(self):
        authenticate(self.client, self.alice)
        body = {"statut": "payee", "lignes": [{"produit": self.clavier.pk, "quantite": 1, "prix_unitaire_ht": "0.01"}]}
        r = self.client.post(COMMANDES, body, format="json")
        self.assertEqual(r.data["statut"], "panier")
        self.assertEqual(r.data["lignes"][0]["prix_unitaire_ht"], "50.00")

    def test_insufficient_stock_rolls_back_everything(self):
        authenticate(self.client, self.alice)
        r = self.client.post(COMMANDES, self.order((self.clavier, 2), (self.ecran, 5)), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertFalse(Commande.objects.exists())                       # la transaction a tout annulé
        self.clavier.refresh_from_db()
        self.assertEqual(self.clavier.quantite, 5)                        # stock du premier produit intact

    def test_validation_of_lines(self):
        authenticate(self.client, self.alice)
        self.assertEqual(self.client.post(COMMANDES, {"lignes": []}, format="json").status_code, 400)
        dup = self.order((self.clavier, 1), (self.clavier, 1))
        self.assertEqual(self.client.post(COMMANDES, dup, format="json").status_code, 400)
        self.assertEqual(self.client.post(COMMANDES, self.order((self.clavier, 0)), format="json").status_code, 400)

    def test_orders_are_private(self):
        authenticate(self.client, self.alice)
        order_id = self.client.post(COMMANDES, self.order((self.clavier, 1)), format="json").data["id"]
        authenticate(self.client, self.bob)
        self.assertEqual(self.client.get(COMMANDES).data["count"], 0)
        self.assertEqual(self.client.get(f"{COMMANDES}{order_id}/").status_code, 404)
        self.client.credentials()
        self.assertEqual(self.client.get(COMMANDES).status_code, 401)
        authenticate(self.client, make_admin())
        self.assertEqual(self.client.get(f"{COMMANDES}{order_id}/").status_code, 200)

    def test_pay_and_cancel_actions(self):
        authenticate(self.client, self.alice)
        oid = self.client.post(COMMANDES, self.order((self.clavier, 2)), format="json").data["id"]
        self.assertEqual(self.client.post(f"{COMMANDES}{oid}/annuler/").data, {"statut": "annulee"})
        self.clavier.refresh_from_db()
        self.assertEqual(self.clavier.quantite, 5)                        # remis en stock
        self.assertEqual(self.client.post(f"{COMMANDES}{oid}/payer/").status_code, 400)   # plus payable
        self.assertEqual(self.client.delete(f"{COMMANDES}{oid}/").status_code, 405)       # pas de DELETE exposé

    def test_n_plus_one_on_list(self):
        authenticate(self.client, self.alice)
        for _ in range(3):
            self.client.post(COMMANDES, self.order((self.clavier, 1)), format="json")
        with self.assertNumQueries(4):     # utilisateur (JWT) + count + commandes + lignes (produit en JOIN)
            self.client.get(COMMANDES)
```

## Bonnes pratiques DRF

- **Optimisez** `get_queryset()` (`select_related`, `prefetch_related`, annotations) : le **N+1** est le piège n°1 (un sérialiseur qui accède à une relation l'exécute pour chaque objet). Prouvez-le avec `assertNumQueries`.
- Séparez les sérialiseurs de **lecture** et d'**écriture** si nécessaire (`get_serializer_class`), et ne renvoyez jamais plus de champs que nécessaire.
- **Versionnez** l'API, **paginez** toujours les listes, **limitez** le débit, **uniformisez** les erreurs.
- Ne divulguez pas d'**identifiants séquentiels** sensibles (UUID / slug) ni de champs internes ; vérifiez la **propriété** des objets (IDOR) dans `get_queryset()` **et** dans les permissions.
- **Fermé par défaut** : permission globale restrictive, routes publiques déclarées explicitement.
- Exprimez le **métier** par des `@action` (`publier`, `payer`) plutôt que par des `PATCH` de champs de statut.
- Posez les valeurs sensibles **côté serveur** (`perform_create`), jamais depuis le corps.
- Documentez avec **drf-spectacular** (schéma sans avertissement en CI) et testez avec `APIClient` : succès **et** refus.
- Sortez les effets de bord (e-mails, tâches) **après** le commit (`transaction.on_commit`).

## À retenir

- DRF = parsers + authentification + permissions + throttling + sérialiseurs (validation) + ViewSets (actions) + routeurs (URL) + renderers + réglages globaux ; une exception est toujours convertie en réponse.
- **Authentification ≠ autorisation** : 401 (qui êtes-vous ?) contre 403 (vous n'avez pas le droit) ; `has_object_permission` ne protège pas les listes.
- **JWT** : accès court + refresh avec rotation et liste noire ; l'accès déjà émis ne se révoque pas ; stockage prudent ; HTTPS obligatoire.
- Les comptes se gèrent par **deux familles** d'endpoints : actions sur *soi* (`/auth/…`) et ressource administrée (`/users/…`), avec suppression **logique** et comptes administrateurs protégés.
- Protégez-vous du **mass assignment** (liste blanche, `read_only`, valeurs serveur) et des **IDOR**.
- Pagination, filtres, throttling et versionnement sont des **fondamentaux**, pas des options.
- Optimisez le QuerySet ; **testez les cas refusés** autant que les cas réussis.

---

# Authentification des API : JWT et alternatives

*(Section ajoutée : JWT et jetons étaient absents du guide d'origine.)*

## Objectifs d'apprentissage

Choisir une méthode d'authentification adaptée à l'application ; comprendre la structure et les limites d'un **JWT** ; configurer `djangorestframework-simplejwt` (jetons d'accès et de rafraîchissement, rotation, liste noire) ; stocker les jetons côté client de façon sûre ; configurer CORS et CSRF pour un front séparé.

## Quelle méthode choisir ?

| Méthode | Principe | Idéal pour | Remarques |
| --- | --- | --- | --- |
| **Session + cookie** (+ CSRF) | Cookie `HttpOnly` géré par Django | **SPA du même domaine**, applications web | Simple et sûr ; protéger contre le CSRF |
| **Jeton DRF (`TokenAuthentication`)** | Un jeton **opaque** stocké en base | Scripts, services internes | Pas d'expiration native, un jeton par utilisateur |
| **JWT** (*JSON Web Token*) | Jeton **signé** et **autoporteur** (accès court + rafraîchissement) | Applications **mobiles**, **SPA** multi-domaines, microservices | **Sans état** côté serveur ; révocation à gérer (liste noire) |
| **OAuth 2.0 / OpenID Connect** | Délégation à un fournisseur d'identité | **SSO**, API publiques, « se connecter avec… » | `django-oauth-toolkit`, `django-allauth` |
| **Clé d'API** | Secret statique par client | Intégrations serveur-à-serveur | `djangorestframework-api-key` |

> **Définition — JWT.** Un **JSON Web Token** est une chaîne `en-tête.charge_utile.signature`, chaque partie étant encodée en Base64URL. L'**en-tête** indique l'algorithme, la **charge utile** (*payload*) contient des **revendications** (*claims* : `sub` sujet, `exp` expiration, `iat` émission, vos champs), la **signature** garantit l'intégrité. Le serveur peut vérifier un jeton **sans consulter la base** (d'où « sans état »). **Il est encodé, pas chiffré** : tout le monde peut lire son contenu.

## JWT avec `djangorestframework-simplejwt`

```bash
uv add djangorestframework-simplejwt
```

```python
# settings.py
from datetime import timedelta

REST_FRAMEWORK["DEFAULT_AUTHENTICATION_CLASSES"] = ["rest_framework_simplejwt.authentication.JWTAuthentication"]

INSTALLED_APPS += ["rest_framework_simplejwt", "rest_framework_simplejwt.token_blacklist"]   # blacklist : révocation des refresh

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=10),        # court !
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,                         # un nouveau refresh à chaque renouvellement
    "BLACKLIST_AFTER_ROTATION": True,                      # l'ancien refresh est révoqué
    "UPDATE_LAST_LOGIN": True,
    "ALGORITHM": "HS256",                                  # ou RS256 / ES256 avec clés publique/privée
    "SIGNING_KEY": SECRET_KEY,                             # idéalement une clé DÉDIÉE
    "AUTH_HEADER_TYPES": ("Bearer",),
}
```

```python
# config/urls.py
from django.urls import path
from rest_framework_simplejwt.views import TokenBlacklistView, TokenObtainPairView, TokenRefreshView, TokenVerifyView

urlpatterns += [
    path("api/auth/jeton/", TokenObtainPairView.as_view(), name="jeton"),         # POST {username, password} → {access, refresh}
    path("api/auth/jeton/rafraichir/", TokenRefreshView.as_view(), name="jeton-refresh"),
    path("api/auth/jeton/verifier/", TokenVerifyView.as_view()),
    path("api/auth/deconnexion/", TokenBlacklistView.as_view()),                  # révoque un refresh
]
```

```bash
# Obtenir les jetons
curl -X POST http://localhost:8000/api/auth/jeton/ -H "Content-Type: application/json" -d '{"username":"alice","password":"secret"}'
# → {"refresh": "eyJ…", "access": "eyJ…"}

# Appeler l'API
curl http://localhost:8000/api/v1/articles/ -H "Authorization: Bearer eyJ…"

# Renouveler l'accès
curl -X POST http://localhost:8000/api/auth/jeton/rafraichir/ -H "Content-Type: application/json" -d '{"refresh":"eyJ…"}'
```

**Flux complet :** (1) le client envoie identifiants → (2) reçoit **access** (court, 10 min) et **refresh** (long, 7 jours) → (3) envoie `Authorization: Bearer <access>` sur chaque appel → (4) quand l'access expire (`401`), il présente le **refresh** pour en obtenir un nouveau → (5) à la déconnexion, le refresh est mis sur **liste noire**. Pourquoi deux jetons ? Un access volé est dangereux peu de temps ; le refresh, plus précieux, circule rarement et peut être révoqué.

### Personnaliser le contenu du jeton

```python
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

class MonSerializerJeton(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["nom"] = user.get_full_name()                  # revendications : peu de données, jamais de secrets
        token["roles"] = list(user.groups.values_list("name", flat=True))
        return token

class MonJetonView(TokenObtainPairView):
    serializer_class = MonSerializerJeton
```

**Connexion par e-mail** : définissez `USERNAME_FIELD = "email"` sur le modèle utilisateur ; le sérialiseur l'utilise automatiquement.

## Où stocker les jetons côté client ?

| Stockage | Risque | Avis |
| --- | --- | --- |
| `localStorage` / `sessionStorage` | **Lisible par n'importe quel script** (XSS) | À éviter pour le refresh token |
| **Cookie `HttpOnly` + `Secure` + `SameSite`** | Non lisible par JS ; protéger du CSRF | Recommandé pour le **refresh** (ou les deux) |
| Mémoire JS (variable) | Perdu au rechargement | Pour l'**access token** de courte durée |
| Mobile : Keychain / Keystore | — | Recommandé |

> `simplejwt` ne gère **pas** les cookies nativement : utilisez un paquet dédié (ex. **`dj-rest-auth`** avec `JWT_AUTH_COOKIE`, ou **`django-allauth` headless**) ou écrivez des vues qui posent le refresh en cookie `HttpOnly`.

## Bonnes pratiques JWT

- **Access court** (5–15 min) + **refresh** plus long, **rotation** et **liste noire**.
- **HTTPS obligatoire** ; clé de signature **secrète et dédiée** (ou **RS256/ES256** pour des clients qui vérifient sans connaître le secret).
- **Ne mettez pas de données sensibles** dans le jeton : il est **encodé, pas chiffré**.
- Vérifiez **`exp`**, `iss`, `aud` ; prévoyez la **révocation** (changement de mot de passe, déconnexion).
- Un JWT n'est **pas** toujours le bon choix : pour une application web classique ou une SPA du même domaine, les **sessions + cookies** sont plus simples et plus sûres.

## Alternatives et compléments

| Paquet | Rôle |
| --- | --- |
| **`dj-rest-auth`** | Points d'accès prêts : connexion, déconnexion, inscription, réinitialisation, JWT/cookies (s'appuie sur allauth) |
| **`django-allauth` (headless)** | API d'authentification complète (sessions ou jetons), réseaux sociaux, 2FA, passkeys |
| **`django-rest-knox`** | Jetons **opaques** hachés, **un par appareil**, expiration, révocation |
| **`django-oauth-toolkit`** | Serveur **OAuth 2.0 / OIDC** |
| **`djangorestframework-api-key`** | Clés d'API par client |
| **`django-ninja-jwt`** | JWT pour **Django Ninja** (port de simplejwt) |
| **`PyJWT`** | Bibliothèque de bas niveau (encoder / décoder des JWT) |

## CORS et API consommées par un front séparé

> **Définition — CORS** (*Cross-Origin Resource Sharing*). Mécanisme du navigateur qui bloque, par défaut, les requêtes JavaScript vers une **autre origine** (schéma + domaine + port). Le serveur doit autoriser explicitement les origines de confiance par des en-têtes de réponse.

```bash
uv add django-cors-headers
```

```python
INSTALLED_APPS += ["corsheaders"]
MIDDLEWARE.insert(0, "corsheaders.middleware.CorsMiddleware")      # avant CommonMiddleware
CORS_ALLOWED_ORIGINS = ["https://app.exemple.fr", "http://localhost:5173"]
CORS_ALLOW_CREDENTIALS = True                                      # uniquement si cookies / sessions
CSRF_TRUSTED_ORIGINS = ["https://app.exemple.fr"]
```

> **N'utilisez jamais** `CORS_ALLOW_ALL_ORIGINS = True` en production, surtout avec `CORS_ALLOW_CREDENTIALS = True`. CORS **ne remplace pas** l'authentification : c'est une protection du **navigateur**, pas du serveur.

## Sessions + CSRF pour une SPA du même site

```python
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_HTTPONLY = False          # le JS doit lire le cookie csrftoken pour l'envoyer en en-tête X-CSRFToken
```

Le client envoie `X-CSRFToken` sur les requêtes modifiantes ; DRF `SessionAuthentication` applique la vérification CSRF.

## À retenir

- Application web / SPA même domaine : **sessions + CSRF**. Mobile ou multi-domaines : **JWT court + refresh** en rotation.
- Un JWT est **lisible** par tous ; stockez le refresh dans un cookie `HttpOnly` ou le trousseau sécurisé.
- **CORS** est restrictif par liste blanche ; jamais ouvert à tous.

---

# Django Ninja, GraphQL et API externes

*(Section ajoutée : frameworks et approches complémentaires.)*

## Objectifs d'apprentissage

Écrire une API typée avec **Django Ninja** et la comparer à DRF ; comprendre les principes de **GraphQL** et le rôle de Strawberry ; **consommer des API externes** de façon robuste (délais, erreurs, cache, tests) ; recevoir des **webhooks** en sécurité.

## Django Ninja : API typées, façon FastAPI

**Django Ninja** utilise les **annotations de types** Python et **Pydantic** : peu de code, validation automatique, **OpenAPI** intégrée, support **async**. Le type d'un paramètre décrit à la fois sa **validation** et sa **documentation**.

```bash
uv add django-ninja
```

```python
# apps/blog/api.py
from django.utils.text import slugify
from ninja import Field, ModelSchema, NinjaAPI, Query, Schema
from ninja.pagination import paginate
from ninja.security import HttpBearer

from apps.comptes.models import Utilisateur
from .models import Article

api = NinjaAPI(title="Mon API", version="1.0.0")                      # docs : /api/docs

class Jeton(HttpBearer):                                                # authentification par jeton
    def authenticate(self, request, token):
        return Utilisateur.objects.filter(api_jeton=token).first()      # suppose un champ api_jeton (CharField unique)

class ArticleOut(ModelSchema):
    class Meta:
        model = Article
        fields = ["id", "titre", "contenu", "publie_le"]

class ArticleIn(Schema):
    titre: str = Field(min_length=5, max_length=200)
    contenu: str

class Filtres(Schema):
    q: str | None = None

@api.get("/articles", response=list[ArticleOut])
@paginate
def lister(request, filtres: Query[Filtres]):
    qs = Article.objects.publies()
    return qs.filter(titre__icontains=filtres.q) if filtres.q else qs

@api.post("/articles", response={201: ArticleOut}, auth=Jeton())
def creer(request, donnees: ArticleIn):
    article = Article.objects.create(auteur=request.auth, slug=slugify(donnees.titre), **donnees.model_dump())
    return 201, article

@api.get("/articles/{article_id}", response=ArticleOut)
async def detail(request, article_id: int):                            # vue asynchrone
    return await Article.objects.aget(pk=article_id)
```

```python
# config/urls.py
from django.urls import path
from apps.blog.api import api

urlpatterns += [path("api/", api.urls)]
```

**Lecture guidée :** un **`Schema`** (Pydantic) décrit les données d'entrée/sortie ; `response=` fixe le schéma de réponse par code HTTP (`{201: ArticleOut}`) ; `Query[Filtres]` lit les paramètres d'URL ; `@paginate` ajoute la pagination ; `auth=` branche l'authentification ; une fonction `async def` est naturellement asynchrone.

|  | **DRF** | **Django Ninja** |
| --- | --- | --- |
| Validation | Sérialiseurs | **Pydantic** (types Python) |
| Syntaxe | Classes (ViewSets) | **Fonctions annotées** |
| Documentation | drf-spectacular | **Intégrée** (OpenAPI) |
| Async | Partiel | **Natif** |
| Écosystème | **Immense** (filtres, auth, extensions) | Plus récent, en croissance |
| Idéal | Grandes API, écosystème riche | API rapides à écrire, équipes à l'aise avec FastAPI |

Authentification JWT : **`django-ninja-jwt`**.

## GraphQL avec Strawberry

> **Définition — GraphQL.** Langage de requête pour API où le **client décrit précisément les champs** voulus et reçoit exactement cela, en **un seul point d'entrée** (`/graphql/`). Il évite le *sur-chargement* (champs inutiles) et le *sous-chargement* (plusieurs appels REST) mais déplace la complexité vers le serveur.

```bash
uv add strawberry-graphql-django
```

```python
# apps/blog/schema.py
import strawberry
import strawberry_django
from strawberry import auto

from apps.comptes.models import Utilisateur
from .models import Article

@strawberry_django.type(Utilisateur)
class UtilisateurType:
    id: auto
    username: auto

@strawberry_django.type(Article)
class ArticleType:
    id: auto
    titre: auto
    auteur: UtilisateurType

@strawberry.type
class Query:
    articles: list[ArticleType] = strawberry_django.field()

schema = strawberry.Schema(query=Query)
```

```python
# config/urls.py
from django.urls import path
from strawberry.django.views import GraphQLView
from apps.blog.schema import schema

urlpatterns += [path("graphql/", GraphQLView.as_view(schema=schema))]
```

Alternatives : **Graphene-Django**, **Ariadne**. **Points d'attention :** GraphQL expose un langage de requête : **limitez la profondeur et la complexité** (une requête imbriquée peut coûter très cher), évitez le **N+1** (*DataLoaders*, optimiseurs de `strawberry-django`), gérez les permissions **par champ**, et désactivez l'**introspection** en production si nécessaire.

## Consommer des API externes

```bash
uv add httpx
```

```python
# apps/blog/services.py
import httpx
from django.conf import settings

def meteo(ville: str) -> dict:
    with httpx.Client(timeout=5.0) as client:                        # TOUJOURS un délai d'expiration
        r = client.get(
            "https://api.exemple.com/meteo",
            params={"q": ville},
            headers={"Authorization": f"Bearer {settings.METEO_CLE}"},
        )
        r.raise_for_status()
        return r.json()

async def meteo_async(ville: str) -> dict:                            # dans une vue asynchrone
    async with httpx.AsyncClient(timeout=5.0) as client:
        r = await client.get("https://api.exemple.com/meteo", params={"q": ville})
        r.raise_for_status()
        return r.json()
```

| Bonne pratique | Détail |
| --- | --- |
| **Délai d'expiration** | Sans `timeout`, une API lente peut **bloquer tous vos workers** |
| **Ne pas bloquer** une requête web sur une API lente | Déportez vers une **tâche en arrière-plan** (section « Tâches en arrière-plan ») |
| **Cache** | Mettre en cache les réponses (`cache.get_or_set`) |
| **Nouvelles tentatives** et limites | `tenacity`, transports `httpx` avec *retries* ; attention à l'idempotence |
| **Erreurs** | Gérer `httpx.HTTPError`, délais, formats inattendus |
| **Secrets** | Clés dans les variables d'environnement |
| **Tests** | `respx` (httpx), `responses` / `requests-mock` ; **jamais** de réseau réel dans les tests |
| **SSRF** | Valider les URL fournies par l'utilisateur (liste blanche, interdire les IP privées) |

## Webhooks (recevoir des événements)

> **Définition — webhook.** Appel HTTP que **le service externe** (paiement, GitHub…) envoie **à votre serveur** quand un événement se produit : c'est un « rappel » inversé, qui évite d'interroger sans cesse l'API.

```python
# apps/boutique/views.py
import hashlib
import hmac

from django.conf import settings
from django.http import HttpResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt          # justifié ici : requête serveur-à-serveur authentifiée par signature
from django.views.decorators.http import require_POST

from apps.blog.tasks import traiter_evenement                 # tâche présentée en section « Tâches en arrière-plan »

@csrf_exempt
@require_POST
def webhook_paiement(request):
    signature = request.headers.get("X-Signature", "")
    attendu = hmac.new(settings.WEBHOOK_SECRET.encode(), request.body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, attendu):            # comparaison à temps constant
        return HttpResponseBadRequest("signature invalide")
    traiter_evenement.delay(request.body.decode())              # répondre vite (2xx), traiter en arrière-plan
    return HttpResponse(status=202)
```

- **Pourquoi `csrf_exempt` ici ?** Il n'y a pas de navigateur ni de cookie : le CSRF n'a pas de sens ; l'authenticité est garantie par la **signature HMAC**.
- **Toujours vérifier la signature**, avec une **comparaison à temps constant** (`hmac.compare_digest`) pour éviter les attaques par chronométrie.
- Rendre le traitement **idempotent** (l'émetteur peut renvoyer un événement : mémorisez son identifiant) et **répondre rapidement** (2xx) en déportant le travail.

## À retenir

- **Ninja** = API rapides à écrire, typées, async ; **DRF** = écosystème le plus riche ; **GraphQL** = requêtes flexibles mais à encadrer.
- Appels sortants : **timeout**, erreurs gérées, cache, tests sans réseau. Webhooks : **signature** + idempotence + réponse rapide.

---

# Programmation asynchrone, ASGI et WebSockets

## Objectifs d'apprentissage

Expliquer la différence WSGI/ASGI et synchrone/asynchrone ; écrire des vues asynchrones et **mélanger** sync/async correctement ; mettre en place des **WebSockets** avec Channels ; utiliser les **SSE** ; déployer en ASGI.

## WSGI et ASGI

|  | **WSGI** | **ASGI** |
| --- | --- | --- |
| Modèle | **Synchrone** (une requête = un thread) | **Asynchrone**, HTTP + **WebSockets** + SSE |
| Serveurs | Gunicorn, uWSGI | **Uvicorn**, **Daphne**, **Hypercorn**, **Granian** |
| Point d'entrée | `config/wsgi.py` | `config/asgi.py` |
| Usage | Applications classiques | Temps réel, nombreuses E/S concurrentes |

> **Concept — boucle d'événements.** En asynchrone, **un seul thread** exécute plusieurs tâches de façon **coopérative** : quand une tâche attend (`await` une réponse réseau), la boucle en fait avancer une autre. Idéal pour les **E/S** (réseau, base) ; inutile pour le calcul pur (CPU), qui bloquerait la boucle.

Django s'exécute très bien en **WSGI** (Gunicorn). Passez en **ASGI** si vous avez besoin de **WebSockets**, de **SSE**, ou de nombreuses **E/S concurrentes** (appels d'API en parallèle).

## Vues asynchrones

```python
import asyncio

import httpx
from django.http import JsonResponse

from apps.blog.models import Article

async def tableau_de_bord(request):
    async with httpx.AsyncClient(timeout=5) as client:
        meteo, actus = await asyncio.gather(                   # appels externes en PARALLÈLE
            client.get("https://api.a.fr/meteo"), client.get("https://api.b.fr/actus"))
    total = await Article.objects.acount()
    return JsonResponse({"meteo": meteo.json(), "actus": actus.json(), "articles": total})
```

`asyncio.gather` lance les deux appels **en même temps** : la durée totale est celle du plus lent, pas la somme.

### Mélanger synchrone et asynchrone

```python
import asyncio

from asgiref.sync import async_to_sync, sync_to_async

def fonction_synchrone(x: int) -> int:
    return x * 2

async def fonction_async(x: int) -> int:
    return x + 1

async def exemple():
    resultat = await sync_to_async(fonction_synchrone)(21)   # appeler du code sync depuis async
    print(resultat)                                          # 42

asyncio.run(exemple())

valeur = async_to_sync(fonction_async)(41)                   # l'inverse : appeler du code async depuis du sync
print(valeur)                                                # 42
```

> **Ne bloquez jamais la boucle d'événements** (appels `requests`, `time.sleep`, calculs lourds) : utilisez `httpx.AsyncClient`, `asyncio.sleep`, ou `sync_to_async` / une tâche en arrière-plan. Les **middlewares** synchrones forcent des conversions : préférez des middlewares **compatibles async** (section « Middleware »). Django interdit certaines opérations de base de données synchrones dans un contexte asynchrone (`SynchronousOnlyOperation`) pour vous protéger.

## Django Channels : WebSockets

> **Définition — WebSocket.** Canal de communication **bidirectionnel et persistant** entre navigateur et serveur, idéal pour le temps réel (chat, notifications, tableaux de bord). Django seul ne les gère pas : on ajoute **Channels**.

```bash
uv add channels channels-redis daphne
```

```python
# settings.py
INSTALLED_APPS = ["daphne", *INSTALLED_APPS, "channels"]                # daphne en premier : runserver devient ASGI
ASGI_APPLICATION = "config.asgi.application"
CHANNEL_LAYERS = {"default": {"BACKEND": "channels_redis.core.RedisChannelLayer", "CONFIG": {"hosts": [env("REDIS_URL")]}}}
# Tests / développement : "channels.layers.InMemoryChannelLayer"
```

```python
# config/asgi.py
import os
from django.core.asgi import get_asgi_application
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django_asgi = get_asgi_application()                                      # avant d'importer le code des apps

from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from channels.security.websocket import AllowedHostsOriginValidator
from apps.chat.routing import websocket_urlpatterns

application = ProtocolTypeRouter({
    "http": django_asgi,
    "websocket": AllowedHostsOriginValidator(AuthMiddlewareStack(URLRouter(websocket_urlpatterns))),
})
```

```python
# apps/chat/consumers.py
import json

from channels.generic.websocket import AsyncWebsocketConsumer

class SalonConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.groupe = f"salon_{self.scope['url_route']['kwargs']['salon']}"
        if not self.scope["user"].is_authenticated:
            await self.close(code=4401)
            return
        await self.channel_layer.group_add(self.groupe, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        await self.channel_layer.group_discard(self.groupe, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        await self.channel_layer.group_send(
            self.groupe,
            {"type": "message.chat", "texte": data["texte"], "auteur": self.scope["user"].username},
        )

    async def message_chat(self, event):                                   # type « message.chat » → méthode message_chat
        await self.send(text_data=json.dumps({"texte": event["texte"], "auteur": event["auteur"]}))
```

```python
# apps/chat/routing.py
from django.urls import path
from .consumers import SalonConsumer

websocket_urlpatterns = [path("ws/salon/<str:salon>/", SalonConsumer.as_asgi())]
```

**Vocabulaire Channels :** un **consumer** est l'équivalent d'une vue pour un WebSocket ; la **couche de canaux** (*channel layer*, Redis) permet à des consommateurs de **s'envoyer des messages** et de former des **groupes** (tous les connectés d'un salon) ; `scope` contient l'utilisateur et les paramètres de route ; `type` d'un message est converti en nom de méthode (les `.` deviennent `_`).

> **Sécurité :** authentifiez les WebSockets (cookie de session via `AuthMiddlewareStack`, ou jeton dans la chaîne de requête / premier message), validez l'**origine** (`AllowedHostsOriginValidator`) et limitez la taille et la fréquence des messages.

## Événements envoyés par le serveur (SSE)

Plus simples que les WebSockets pour du **flux unidirectionnel** (notifications, progression d'une tâche) :

```python
import asyncio

from django.http import StreamingHttpResponse

async def flux(request):
    async def generateur():
        for i in range(10):
            yield f"data: {i}\n\n"
            await asyncio.sleep(1)
    return StreamingHttpResponse(generateur(), content_type="text/event-stream")
```

Le navigateur consomme ce flux avec l'API `EventSource` ; la reconnexion automatique est intégrée. Fonctionne sur HTTP ordinaire (traverse mieux proxys et pare-feu qu'un WebSocket).

## Déployer en ASGI

```bash
uvicorn config.asgi:application --host 0.0.0.0 --port 8000 --workers 4
# ou Gunicorn + worker Uvicorn (paquet uvicorn-worker)
gunicorn config.asgi:application -k uvicorn_worker.UvicornWorker -w 4 -b 0.0.0.0:8000
daphne -b 0.0.0.0 -p 8000 config.asgi:application
```

Derrière Nginx, relayez les en-têtes `Upgrade` et `Connection` pour les WebSockets (section « Nginx (proxy inverse) »).

## À retenir

- ASGI = HTTP + WebSockets + SSE, async natif ; **ne bloquez jamais la boucle**.
- `sync_to_async` / `async_to_sync` assurent la passerelle ; `asyncio.gather` parallélise les E/S.
- Channels pour le temps réel : consumers, groupes, couche Redis, authentification et origine à vérifier.

---

# Tâches en arrière-plan

## Objectifs d'apprentissage

Comprendre pourquoi et quand déporter un traitement hors de la requête HTTP ; connaître l'architecture producteur / file / worker ; utiliser le **framework de tâches intégré** (Django 6.0) et **Celery** (tâches, nouvelles tentatives, planification, chaînes, supervision) ; appliquer les règles d'**idempotence** et de **transaction** ; choisir la bonne solution.

## Pourquoi déporter des traitements ?

Une requête web doit répondre en **quelques centaines de millisecondes**. Les opérations **lentes ou fragiles** (envoi d'e-mails, génération de PDF, appels d'API tierces, traitement d'images, rapports, synchronisations) ne doivent **pas** s'exécuter dans la requête : elles ralentissent l'utilisateur, occupent un worker web et échouent avec la requête si le service externe tombe. On les **met en file d'attente** ; un **worker** (processus séparé) les exécute.

```text
Vue ──enqueue──> File (Redis, RabbitMQ, base) ──> Worker ──> exécute la tâche
  ↓ réponse immédiate
```

| Terme | Définition |
| --- | --- |
| **Producteur** | Le code (vue, service) qui **met la tâche en file** |
| **File / courtier** (*broker*) | Stockage intermédiaire des messages (Redis, RabbitMQ, PostgreSQL) |
| **Worker** | Processus qui **consomme** la file et exécute les tâches |
| **Backend de résultats** | Lieu où l'on retrouve l'état et le résultat d'une tâche |
| **Planificateur** (*beat*) | Déclenche des tâches **périodiques** (cron applicatif) |
| **Idempotence** | Rejouer une tâche ne produit pas d'effet supplémentaire |

**Garantie de livraison.** La plupart des systèmes offrent *« au moins une fois »* : une tâche peut s'exécuter **deux fois** (worker interrompu, nouvelle tentative). C'est pourquoi **toute tâche doit être idempotente**.

## Framework de tâches intégré *(Django 6.0, ajout)*

Django 6.0 introduit une **API standard** pour définir et mettre en file des tâches. Django fournit l'**interface** ; l'**exécution en production** est confiée à un **backend** (implémentation) externe.

```python
# settings.py
TASKS = {"default": {"BACKEND": "django.tasks.backends.immediate.ImmediateBackend"}}   # exécution immédiate (développement / tests)
# Production : un backend externe (ex. paquet django-tasks avec un backend base de données, ou d'autres backends tiers)
```

```python
# apps/blog/tasks.py
from django.core.mail import send_mail
from django.tasks import task

from apps.comptes.models import Utilisateur

@task
def envoyer_bienvenue(utilisateur_id: int) -> None:
    utilisateur = Utilisateur.objects.get(pk=utilisateur_id)
    send_mail("Bienvenue", "Merci de votre inscription.", None, [utilisateur.email])

# Dans une vue / un modèle
def inscrire(utilisateur):
    resultat = envoyer_bienvenue.enqueue(utilisateur.pk)           # met en file (et n'appelle PAS la fonction)
    print(resultat.id)
```

**Ce qu'il faut comprendre :**

- `@task` transforme la fonction en objet *tâche* ; **`.enqueue(...)`** la met en file et renvoie immédiatement un **résultat** (identifiant, état). Appeler la fonction directement l'exécute « normalement », sans file.
- Les arguments doivent être **sérialisables** (nombres, textes, listes, dictionnaires) : passez un **identifiant**, pas un objet de modèle (voir la section « Celery »).
- Le **backend immédiat** exécute la tâche sur-le-champ, dans le même processus : parfait pour développer et tester, **inutilisé en production**.
- Le framework définit aussi des réglages par tâche (file nommée, priorité, exécution différée) ; leur disponibilité dépend du **backend** choisi.

> **Mise en garde.** Le framework intégré **ne fournit pas de worker de production** : vérifiez la documentation officielle (« Tasks ») et l'état des backends tiers avant de l'adopter ; **Celery** reste la solution la plus éprouvée.

## Celery

**Celery** est le système de tâches distribuées de référence : files multiples, planification, nouvelles tentatives, chaînes, résultats, supervision.

```bash
uv add celery redis django-celery-beat django-celery-results flower
```

```python
# config/celery.py
import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
app = Celery("config")
app.config_from_object("django.conf:settings", namespace="CELERY")      # réglages préfixés CELERY_
app.autodiscover_tasks()                                                  # trouve tasks.py dans les apps

# config/__init__.py
from .celery import app as celery_app

__all__ = ("celery_app",)
```

```python
# settings.py
CELERY_BROKER_URL = env("REDIS_URL", default="redis://localhost:6379/0")
CELERY_RESULT_BACKEND = "django-db"                                       # django-celery-results
CELERY_TIMEZONE = "Europe/Paris"
CELERY_TASK_TRACK_STARTED = True
CELERY_TASK_TIME_LIMIT = 300                                              # tue la tâche après 300 s
CELERY_BEAT_SCHEDULER = "django_celery_beat.schedulers:DatabaseScheduler" # tâches périodiques éditables dans l'admin
```

- `config_from_object(..., namespace="CELERY")` fait lire à Celery les réglages Django qui commencent par `CELERY_`.
- `autodiscover_tasks()` importe automatiquement le fichier `tasks.py` de chaque app installée.
- Le `import` dans `config/__init__.py` garantit que l'application Celery est chargée au démarrage de Django (nécessaire pour `@shared_task`).

### Écrire et appeler des tâches

```python
# apps/blog/tasks.py
import json
import logging

from celery import shared_task
from django.core.mail import send_mail
from django.db import transaction

from apps.comptes.models import Utilisateur

logger = logging.getLogger(__name__)

@shared_task(bind=True, autoretry_for=(ConnectionError,), retry_backoff=True, retry_kwargs={"max_retries": 5})
def envoyer_bienvenue(self, utilisateur_id: int) -> None:
    utilisateur = Utilisateur.objects.get(pk=utilisateur_id)             # passer des IDENTIFIANTS, pas des objets
    send_mail("Bienvenue", "Merci de votre inscription.", None, [utilisateur.email])

@shared_task
def envoyer_confirmation(commande_id: str) -> None:
    logger.info("Confirmation envoyée pour la commande %s", commande_id)

@shared_task
def traiter_evenement(corps: str) -> None:
    evenement = json.loads(corps)
    logger.info("Événement reçu : %s", evenement.get("type"))

# Appels (dans une vue ou un service)
def inscrire(utilisateur):
    envoyer_bienvenue.delay(utilisateur.pk)                                           # file immédiatement
    envoyer_bienvenue.apply_async(args=[utilisateur.pk], countdown=60)                # dans 60 s
    # Après la validation de la transaction (sinon le worker peut ne pas trouver l'objet)
    transaction.on_commit(lambda: envoyer_bienvenue.delay(utilisateur.pk))
```

| Notion | Explication |
| --- | --- |
| `@shared_task` | Crée une tâche **indépendante de l'instance Celery** (idéal pour les apps réutilisables) |
| `.delay(*args)` | Raccourci de `.apply_async(args=...)` : met en file |
| `.apply_async(countdown=, eta=, queue=, expires=)` | Contrôle fin : délai, heure précise, file, expiration |
| `bind=True` | La tâche reçoit `self` (état, nouvelles tentatives manuelles `self.retry()`) |
| `autoretry_for` + `retry_backoff` | Nouvelle tentative **automatique** sur certaines exceptions, avec délai **exponentiel** |
| `max_retries` | Nombre maximal de tentatives |

**Deux règles critiques :**

1. **Passez des identifiants (JSON sérialisable), jamais des instances de modèle** : l'objet peut avoir changé entre la mise en file et l'exécution, et la sérialisation échouerait. La tâche **relit** l'objet.
2. **`transaction.on_commit`** : si vous mettez en file **avant** la validation de la transaction, le worker (très rapide) peut chercher une ligne **pas encore visible** et échouer.

```bash
celery -A config worker -l info          # worker
celery -A config beat -l info            # planificateur (tâches périodiques)
celery -A config flower                  # supervision web (http://localhost:5555)
```

### Chaînes, groupes, accords (*canvas*)

```python
from celery import chain, chord, group, shared_task

@shared_task
def telecharger(url: str) -> str:
    return f"contenu de {url}"

@shared_task
def traiter(contenu: str) -> str:
    return contenu.upper()

@shared_task
def notifier(resultat: str) -> str:
    return f"notifié : {resultat}"

@shared_task
def redimensionner(image_id: int) -> int:
    return image_id

@shared_task
def callback(resultats: list[int]) -> int:
    return sum(resultats)

chain(telecharger.s("https://exemple.fr"), traiter.s(), notifier.s())()       # l'une après l'autre (le résultat est transmis)
group(redimensionner.s(i) for i in [1, 2, 3])()                                # en parallèle
chord(group(redimensionner.s(i) for i in [1, 2, 3]))(callback.s())             # parallèle + rappel final
```

- **`chain`** : enchaîne des tâches, chaque résultat devenant le premier argument de la suivante.
- **`group`** : lance des tâches **en parallèle**.
- **`chord`** : un groupe suivi d'un **rappel** quand **toutes** ont fini.
- `.s()` crée une **signature** (appel différé d'une tâche avec ses arguments).

### Tâches périodiques

```python
# apps/blog/tasks.py
from datetime import timedelta

from celery import shared_task
from django.utils import timezone

from .models import Article

@shared_task
def nettoyer() -> int:
    limite = timezone.now() - timedelta(days=90)
    nombre, _ = Article.objects.filter(statut="brouillon", cree_le__lt=limite).delete()
    return nombre

# settings.py
from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    "nettoyage-nocturne": {"task": "apps.blog.tasks.nettoyer", "schedule": crontab(hour=3, minute=0)},
}
```

Avec `django-celery-beat`, le planning vit **en base** et se modifie dans l'**admin** sans redéploiement. **Ne lancez qu'une seule instance de `beat`**, sinon les tâches se déclenchent en double.

### Bonnes pratiques Celery

- **Idempotentes**, **petites**, avec **délai maximal** (`time_limit`, `soft_time_limit`).
- **Surveillez** (Flower, Sentry), configurez **nouvelles tentatives** avec *backoff* et **files dédiées** (`task_routes`) pour isoler les tâches lourdes des rapides.
- Testez avec `CELERY_TASK_ALWAYS_EAGER = True` (exécution immédiate) ou en appelant directement la fonction.
- Ne bloquez pas un worker sur une tâche qui attend le résultat d'une autre (risque d'interblocage) : utilisez des chaînes.

## Alternatives et choix

| Outil | Caractéristiques |
| --- | --- |
| **Django Tasks** (6.0) | API **intégrée**, standard ; backends en évolution |
| **Celery** | Le plus complet : planification, files multiples, flux (*canvas*) |
| **Huey** | **Léger**, simple (Redis) |
| **Dramatiq** (`django-dramatiq`) | Fiable, plus simple que Celery |
| **RQ** (`django-rq`) | Très simple, basé sur Redis |
| **Procrastinate** | File de tâches **sur PostgreSQL** (pas de courtier à exploiter) |
| **Django-Q2** | Tâches simples avec l'ORM comme courtier |
| **Cron + commandes de gestion** | Tâches périodiques simples |

> **Choix** : besoin simple → **Django Tasks / Huey / Procrastinate / cron** ; besoin riche (planification, flux, forte volumétrie) → **Celery**.

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| Passer un objet de modèle en argument | Passer l'identifiant |
| Mise en file avant la validation de la transaction | `transaction.on_commit` |
| Tâche non idempotente rejouée (double e-mail, double facturation) | Clé d'idempotence, test d'état avant action |
| Aucun délai maximal | `time_limit` |
| Plusieurs `beat` | Une seule instance |

## À retenir

- Tout ce qui est lent ou externe se déporte dans un **worker** ; la vue répond immédiatement.
- Livraison *au moins une fois* → **idempotence** obligatoire ; **identifiants** en arguments ; **`on_commit`**.
- Django Tasks pour les besoins simples ; Celery pour les besoins riches.

---

# Frontend moderne avec Django

*(Section ajoutée : les approches actuelles pour construire l'interface.)*

## Objectifs d'apprentissage

Choisir l'approche front adaptée à un projet ; construire une interface dynamique avec **HTMX** et des **fragments de template** ; intégrer Tailwind et Vite ; organiser une **SPA** consommant une API Django ; appliquer le principe « commencer simple ».

## Panorama des approches

| Approche | Principe | Idéal pour |
| --- | --- | --- |
| **Templates Django classiques** | HTML **rendu côté serveur** | Sites de contenu, back-offices |
| **HTMX + Alpine.js** | Le serveur renvoie des **fragments HTML** ; interactivité sans SPA | Applications riches **sans** framework JavaScript lourd |
| **Composants de template** (`django-cotton`, `django-components`) | Composants réutilisables en HTML | Design systems côté serveur |
| **Tailwind CSS** (+ Vite) | Classes utilitaires CSS | Interfaces modernes |
| **SPA** (React, Vue, Svelte) + **DRF / Ninja** | Front séparé, API JSON | Applications très interactives, équipes front dédiées |
| **Inertia.js** (`inertia-django`) | Pages React/Vue pilotées par les vues Django, **sans API** | Monolithe moderne |

> **Définition — SPA** (*Single-Page Application*). Application dont le navigateur charge **une seule page**, puis gère la navigation et l'affichage en JavaScript, en échangeant des **données JSON** avec le serveur. **Rendu côté serveur (SSR)** : le serveur produit le HTML complet à chaque page (approche classique de Django). Le choix entre les deux conditionne l'architecture, l'équipe, le référencement et la complexité.

## HTMX avec `django-htmx`

> **Définition — HTMX.** Petite bibliothèque JavaScript qui permet à **n'importe quel élément HTML** d'envoyer une requête (`hx-get`, `hx-post`…) et d'**insérer la réponse HTML** dans la page (`hx-target`, `hx-swap`), sans écrire de JavaScript. Le serveur reste la source de vérité et renvoie des **fragments**.

```bash
uv add django-htmx
```

```python
INSTALLED_APPS += ["django_htmx"]
MIDDLEWARE += ["django_htmx.middleware.HtmxMiddleware"]                 # ajoute request.htmx
```

```django
<script src="https://unpkg.com/htmx.org@2.0.4" defer></script>
<body hx-headers='{"X-CSRFToken": "{{ csrf_token }}"}'>

<input type="search" name="q" placeholder="Rechercher…"
       hx-get="{% url 'blog:liste' %}" hx-trigger="input changed delay:300ms" hx-target="#resultats" hx-push-url="true">
<div id="resultats">{% partial liste-articles %}</div>
```

```python
# apps/blog/views.py
from django.shortcuts import render
from .models import Article

def liste(request):
    q = request.GET.get("q", "")
    articles = Article.objects.publies().filter(titre__icontains=q)
    gabarit = "blog/liste.html#liste-articles" if request.htmx else "blog/liste.html"   # fragment (6.0) si requête HTMX
    return render(request, gabarit, {"articles": articles})
```

**Lecture guidée :**

- `hx-get` : requête `GET` déclenchée par `hx-trigger` (ici : à chaque saisie, avec 300 ms d'anti-rebond, c'est-à-dire une requête seulement quand l'utilisateur s'arrête de taper).
- `hx-target="#resultats"` : élément qui reçoit la réponse ; `hx-swap` (par défaut `innerHTML`) précise comment l'insérer ; `hx-push-url="true"` met à jour l'URL du navigateur (retour arrière, partage de lien).
- `request.htmx` (fourni par `django-htmx`) permet à **la même vue** de servir la page complète (premier chargement, robots d'indexation) **ou** le seul fragment (requête HTMX).
- Le **CSRF** passe par l'en-tête `X-CSRFToken` défini une fois sur `<body>`.

> Avec les **partiels de template** (Django 6.0, section « Fragments de template : `partialdef` »), une seule page sert à la fois la **page complète** et le **fragment** : fini les dizaines de petits fichiers `_fragment.html`.

**Cas d'usage typiques :** recherche instantanée, pagination/« voir plus », validation de champ à la volée, édition « en ligne », suppression sans rechargement, onglets, notifications par `HX-Trigger`.

**Alpine.js** complète HTMX pour les **petits comportements purement client** (menu déroulant, modale, onglet) : `<div x-data="{ ouvert: false }"><button @click="ouvert = !ouvert">Menu</button><nav x-show="ouvert">…</nav></div>`.

## Tailwind et ressources front

| Besoin | Outil |
| --- | --- |
| **Tailwind CSS** | `django-tailwind-cli` (sans Node) ou `django-tailwind` ; ou compilation par Vite |
| **Vite** (JS, CSS, rechargement à chaud) | **`django-vite`** |
| Bibliothèques JS | `npm` + bundler, ou *import maps* |
| Compression / empreintes | **WhiteNoise**, `django-compressor` |
| Composants | `django-cotton`, `django-components`, `django-slippers` |
| Icônes | `django-heroicons`, `django-lucide` |

**Tailwind** est un framework CSS « utilitaire » : on compose l'apparence avec de petites classes (`px-4 py-2 rounded bg-blue-600 text-white`) au lieu d'écrire du CSS. **Vite** est un outil de compilation (*bundler*) rapide qui assemble JS/CSS et offre le **rechargement à chaud** ; `django-vite` fait le lien : en développement il pointe vers le serveur Vite, en production vers les fichiers compilés (avec empreintes) collectés par `collectstatic`.

## SPA + Django

- **API** : DRF ou Ninja ; **authentification** : sessions (même domaine) ou JWT (section « Authentification des API : JWT et alternatives ») ; **CORS** configuré.
- **Servir le build** du front : par Nginx / CDN, ou via `TemplateView` + WhiteNoise pour une SPA simple.
- **Types partagés** : générez des clients TypeScript depuis le schéma **OpenAPI** (`drf-spectacular` + `openapi-typescript` / `orval`) : les contrats d'API restent synchronisés.
- En développement : Vite sur le port `5173` + Django sur `8000`, avec un **proxy** Vite vers Django ou CORS.
- **Coût caché d'une SPA** : deux bases de code, deux déploiements, authentification et CORS à gérer, référencement (SEO) à traiter, état à synchroniser. À n'assumer que si le besoin le justifie.

## Ordre de conseil

1. **Commencez simple** : templates + **HTMX** couvrent l'immense majorité des besoins.
2. Ajoutez **Alpine.js** pour de petits comportements côté client.
3. Passez à une **SPA** seulement si l'interactivité (éditeur riche, tableaux complexes, mode hors-ligne) l'exige.

## À retenir

- Le rendu **serveur** + **HTMX** est souvent le meilleur rapport simplicité / interactivité pour Django.
- Une SPA ajoute une API, du CORS/JWT, du SEO à gérer : à choisir en connaissance de cause.
- Les **partiels** (6.0) permettent de servir page complète et fragment depuis un même template.

---

# Tests

## Objectifs d'apprentissage

Situér les niveaux de tests et choisir l'outil adapté ; écrire des tests Django (`TestCase`, client HTTP, `assertNumQueries`) puis des tests `pytest-django` ; fabriquer des données avec `factory_boy` ; isoler le temps, le réseau et les tâches (mocks) ; accélérer la suite ; écrire des tests E2E ; mettre en place couverture et intégration continue.

## Pourquoi et quoi tester

> **Définition.** Un **test automatisé** est un programme qui exécute votre code dans des conditions contrôlées et **vérifie** un résultat attendu. Il documente le comportement, détecte les **régressions** (une modification qui casse l'existant) et rend les mises à jour de Django et le refactoring sûrs.

| Niveau | Cible | Outils |
| --- | --- | --- |
| **Unitaires** | Fonctions, modèles, formulaires, services | `TestCase`, `pytest` |
| **Intégration** | Vues + base + templates | `Client`, `APIClient` |
| **Bout en bout (E2E)** | Navigateur réel | **Playwright**, Selenium |
| **Non-régression, performance** | Requêtes SQL, charge | `assertNumQueries`, `locust`, `k6` |

La **pyramide des tests** recommande beaucoup de tests unitaires (rapides, précis), un nombre modéré de tests d'intégration, et peu de tests E2E (lents, fragiles mais proches de l'utilisateur).

## Tests Django (`unittest`)

```python
# apps/blog/tests/test_views.py
from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from apps.blog.models import Article

User = get_user_model()

class ArticleTests(TestCase):
    @classmethod
    def setUpTestData(cls):                                         # exécuté UNE fois par classe (rapide)
        cls.alice = User.objects.create_user("alice", "a@exemple.fr", "motdepasse-solide")
        cls.article = Article.objects.create(titre="Bonjour", slug="bonjour", contenu="…" * 50,
                                             auteur=cls.alice, statut="publie")

    def test_liste_affiche_les_articles_publies(self):
        r = self.client.get(reverse("blog:liste"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Bonjour")
        self.assertTemplateUsed(r, "blog/liste.html")

    def test_creation_exige_la_connexion(self):
        r = self.client.get(reverse("blog:creer"))
        self.assertRedirects(r, f"{reverse('login')}?next={reverse('blog:creer')}")

    def test_creation(self):
        self.client.force_login(self.alice)
        r = self.client.post(reverse("blog:creer"),
                             {"titre": "Nouveau", "slug": "nouveau", "contenu": "x" * 120, "statut": "brouillon"})
        self.assertEqual(r.status_code, 302)
        self.assertTrue(Article.objects.filter(titre="Nouveau", auteur=self.alice).exists())

    def test_nombre_de_requetes(self):
        with self.assertNumQueries(2):                              # détecte les régressions N+1
            self.client.get(reverse("blog:liste"))

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_email(self):
        self.client.post(reverse("contact"),
                         {"nom": "A", "email": "a@b.fr", "sujet": "q", "message": "Bonjour tout le monde"})
        self.assertEqual(len(mail.outbox), 1)
```

```bash
python manage.py test                              # tous les tests
python manage.py test apps.blog.tests.test_views.ArticleTests.test_creation
python manage.py test --parallel --keepdb          # en parallèle, en conservant la base de test
```

**Mécanique.** Django crée une **base de test** vide (préfixe `test_`), applique les migrations, exécute les tests, puis la détruit : **vos données réelles ne sont jamais touchées**. Avec `TestCase`, chaque test s'exécute dans une **transaction annulée** à la fin : les tests restent indépendants et rapides. `setUpTestData` crée les données **une fois par classe** (les objets sont remis à neuf pour chaque test) ; `setUp` s'exécute avant **chaque** test.

| Classe | Usage |
| --- | --- |
| `SimpleTestCase` | Sans base de données |
| `TestCase` | Chaque test dans une **transaction annulée** |
| `TransactionTestCase` | Teste le comportement transactionnel (`on_commit`, verrous), plus lent |
| `LiveServerTestCase` / `StaticLiveServerTestCase` | Serveur réel pour Selenium / Playwright |

Outils : `Client` (HTTP complet, cookies, session), `RequestFactory` (vue isolée, sans middlewares), `override_settings`, `mail.outbox`, `assertContains`, `assertRedirects`, `assertFormError`, `assertNumQueries`, `skipUnless`, `self.client.force_login(user)`.

## Le client de test, `RequestFactory` et les assertions en détail *(ajout)*

### `Client` : un navigateur simulé

Le `Client` (`django.test.Client`, disponible via `self.client` dans `TestCase`) envoie des requêtes **à travers toute la pile** (middlewares, URLconf, vue, templates), **sans serveur réseau**, et conserve **cookies et session** d'une requête à l'autre.

```python
Client(enforce_csrf_checks=False, raise_request_exception=True, headers=None, **defaults)
```

| Méthode | Rôle |
| --- | --- |
| `get(path, data=None, follow=False, secure=False, headers=None, **extra)` | `GET` (`data` devient la chaîne de requête) |
| `post(path, data=None, content_type=MULTIPART_CONTENT, follow=False, ...)` | `POST` (multipart par défaut ; `content_type="application/json"` + `json.dumps` pour du JSON) |
| `put`, `patch`, `delete`, `head`, `options`, `trace` | Autres verbes |
| `login(**credentials)` | Connecte via `authenticate()` (passe par les backends ; renvoie `bool`) |
| `force_login(user, backend=None)` | Connecte **sans** vérifier de mot de passe (plus rapide, à préférer) |
| `logout()` | Déconnecte |
| `client.session` | Session du client (modifiable : `s = self.client.session; s["k"] = "v"; s.save()`) |
| `client.cookies` | Cookies (`SimpleCookie`) |

Le **`follow=True`** suit les redirections ; `response.redirect_chain` liste les étapes. Pour tester les redirections sans les suivre, utilisez `assertRedirects`.

| Attribut de la réponse | Contenu |
| --- | --- |
| `response.status_code`, `response.content`, `response.headers` | Réponse HTTP |
| `response.context` | Contexte du dernier template rendu (`response.context["page_obj"]`) |
| `response.templates` | Templates utilisés |
| `response.resolver_match` | Route résolue |
| `response.wsgi_request` | L'objet `request` réellement traité (permet d'inspecter `request.user`, `request.session`) |
| `response.json()` | Corps décodé si `Content-Type` JSON |

### Assertions utiles

| Assertion | Vérifie |
| --- | --- |
| `assertContains(r, "texte", count=None, status_code=200, html=False)` / `assertNotContains` | Présence d'un texte (et statut) |
| `assertRedirects(r, url, status_code=302, target_status_code=200, fetch_redirect_response=True)` | Redirection vers `url` |
| `assertTemplateUsed(r, "x.html")` / `assertTemplateNotUsed` | Template utilisé |
| `assertFormError(form, champ, erreurs)` | Erreur de formulaire (4.1+ : on passe le **formulaire**, `r.context["form"]`) |
| `assertQuerySetEqual(qs, valeurs, ordered=True)` | Contenu d'un QuerySet |
| `assertNumQueries(n)` | Nombre de requêtes SQL |
| `assertJSONEqual(brut, attendu)` | Égalité de JSON |
| `assertHTMLEqual(a, b)` | Égalité de HTML (insensible aux espaces / ordre des attributs) |
| `assertRaisesMessage(exc, "message")` | Exception avec un message |
| `assertLogs("logger", level="WARNING")` | Journal émis |
| `self.subTest(...)` | Variantes dans une boucle |

### `RequestFactory` : tester une vue isolée

```python
# apps/blog/tests/test_vues_unitaires.py
from django.contrib.auth.models import AnonymousUser
from django.contrib.sessions.middleware import SessionMiddleware
from django.test import RequestFactory, TestCase

from apps.blog.views import tableau_de_bord
from apps.comptes.models import Utilisateur

class VueIsoleeTests(TestCase):
    def setUp(self):
        self.rf = RequestFactory()
        self.user = Utilisateur.objects.create_user("a@exemple.fr", "mdp-tres-solide")

    def test_anonyme(self):
        request = self.rf.get("/tableau-de-bord/")
        request.user = AnonymousUser()                           # NON posé automatiquement : pas de middlewares
        response = tableau_de_bord(request)
        self.assertEqual(response.status_code, 302)              # login_required redirige

    def test_connecte(self):
        request = self.rf.get("/tableau-de-bord/")
        request.user = self.user
        SessionMiddleware(lambda r: None).process_request(request)   # ajoute request.session si la vue en a besoin
        request.session.save()
        self.assertEqual(tableau_de_bord(request).status_code, 200)
```

`RequestFactory` fabrique l'objet `request` **seul** : ni session, ni utilisateur, ni messages, ni CSRF. Utile pour les tests unitaires de vues, de middlewares et de tags ; pour un test de bout en bout, utilisez `Client`.

### Tester la sécurité et les autorisations

```python
# apps/blog/tests/test_securite.py
from django.contrib.auth.models import Group, Permission
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from apps.blog.models import Article
from apps.comptes.models import Utilisateur

class SecuriteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.alice = Utilisateur.objects.create_user("alice@exemple.fr", "mdp-tres-solide")
        cls.bob = Utilisateur.objects.create_user("bob@exemple.fr", "mdp-tres-solide")
        cls.article = Article.objects.create(titre="A", slug="a", contenu="x" * 120, auteur=cls.alice, statut="brouillon")

    def test_anonyme_redirige_vers_connexion(self):
        url = reverse("blog:modifier", kwargs={"pk": self.article.pk})
        self.assertRedirects(self.client.get(url), f"{reverse('comptes:connexion')}?next={url}")

    def test_idor_un_autre_utilisateur_recoit_404(self):
        self.client.force_login(self.bob)                        # connecté, mais pas propriétaire
        r = self.client.get(reverse("blog:modifier", kwargs={"pk": self.article.pk}))
        self.assertEqual(r.status_code, 404)

    def test_permission_requise(self):
        self.client.force_login(self.alice)
        url = reverse("blog:publier", kwargs={"pk": self.article.pk})
        self.assertEqual(self.client.post(url).status_code, 403)             # sans permission
        self.alice.user_permissions.add(Permission.objects.get(codename="publish_article"))
        self.alice = Utilisateur.objects.get(pk=self.alice.pk)               # recharger : cache de permissions
        self.client.force_login(self.alice)
        self.assertEqual(self.client.post(url).status_code, 302)

    def test_csrf_est_applique(self):
        client = Client(enforce_csrf_checks=True)                # le Client de test ignore le CSRF par défaut
        client.force_login(self.alice)
        r = client.post(reverse("blog:creer"), {"titre": "X"})
        self.assertEqual(r.status_code, 403)

    def test_deconnexion_exige_post(self):
        self.client.force_login(self.alice)
        self.assertEqual(self.client.get(reverse("comptes:deconnexion")).status_code, 405)
        self.client.post(reverse("comptes:deconnexion"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_redirection_ouverte_refusee(self):
        r = self.client.post(reverse("comptes:connexion") + "?next=https://pirate.example",
                             {"username": "alice@exemple.fr", "password": "mdp-tres-solide"})
        self.assertRedirects(r, reverse("accueil"), fetch_redirect_response=False)     # le domaine externe est ignoré (suppose LOGIN_REDIRECT_URL = « accueil »)

    def test_en_tetes_de_securite(self):
        r = self.client.get(reverse("accueil"))
        self.assertEqual(r.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(r.headers["X-Frame-Options"], "DENY")

    @override_settings(MIDDLEWARE=["django.middleware.security.SecurityMiddleware"], SECURE_SSL_REDIRECT=True)
    def test_redirection_https(self):
        r = self.client.get("/", secure=False)
        self.assertEqual(r.status_code, 301)
```

> **Réflexe.** Pour chaque règle d'accès, écrivez le test du **refus** (anonyme, mauvais propriétaire, permission manquante) en plus du test d'accès nominal.

### Tester les e-mails, la réinitialisation de mot de passe et les middlewares

```python
from django.core import mail
from django.test import TestCase
from django.urls import reverse

class ReinitialisationTests(TestCase):
    def test_flux_complet(self):
        Utilisateur.objects.create_user("alice@exemple.fr", "ancien-mdp-solide")
        self.client.post(reverse("comptes:mdp-oublie"), {"email": "alice@exemple.fr"})
        self.assertEqual(len(mail.outbox), 1)                              # le backend « locmem » est utilisé automatiquement en test
        # Réponse identique pour une adresse inconnue (pas d'énumération) :
        r = self.client.post(reverse("comptes:mdp-oublie"), {"email": "inconnu@exemple.fr"})
        self.assertRedirects(r, reverse("comptes:mdp-oublie-envoye"))
        self.assertEqual(len(mail.outbox), 1)                              # aucun e-mail supplémentaire
```

| Outil | Usage |
| --- | --- |
| `mail.outbox` | Liste des e-mails « envoyés » (backend en mémoire installé automatiquement par le lanceur de tests) |
| `self.settings(...)` / `@override_settings(...)` | Modifier des réglages le temps d'un test |
| `@modify_settings(MIDDLEWARE={"append": [...]})` | Ajouter/retirer un élément d'une liste de réglages |
| `self.assertLogs("django.security", level="WARNING")` | Vérifier qu'un événement de sécurité est journalisé |
| `AsyncClient`, `AsyncRequestFactory` | Tester des vues `async` (`await self.async_client.get(...)`) |
| `@tag("lent")` + `manage.py test --tag lent` | Étiqueter / filtrer les tests |

## `pytest-django`

```bash
uv add --dev pytest pytest-django pytest-cov pytest-xdist factory-boy faker pytest-factoryboy
```

```ini
# pytest.ini
[pytest]
DJANGO_SETTINGS_MODULE = config.settings.test
python_files = tests.py test_*.py *_tests.py
addopts = --reuse-db --strict-markers -ra
```

```python
import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_liste(client, article_factory):                       # `client` : fourni par pytest-django
    article_factory.create_batch(3, statut="publie")
    r = client.get(reverse("blog:liste"))
    assert r.status_code == 200 and r.context["articles"].count() == 3

def test_requetes(client, django_assert_num_queries, db):
    with django_assert_num_queries(2):
        client.get(reverse("blog:liste"))

def test_admin(admin_client):
    assert admin_client.get("/admin/").status_code == 200
```

**Pourquoi pytest ?** Tests en **fonctions simples** avec `assert` (messages d'échec détaillés), **fixtures** composables, **paramétrage** (`@pytest.mark.parametrize`), écosystème de plugins. Le marqueur **`django_db`** (ou la fixture `db`) autorise l'accès à la base : sans lui, un test qui interroge la base échoue (protection contre des accès accidentels). Fixtures utiles : `client`, `admin_client`, `rf`, `db`, `transactional_db`, `settings`, `mailoutbox`, `django_assert_num_queries`, `live_server`.

## Données de test : `factory_boy`

```python
# apps/blog/tests/factories.py
import factory
from django.contrib.auth import get_user_model
from factory.django import DjangoModelFactory

from apps.blog.models import Article

User = get_user_model()

class UtilisateurFactory(DjangoModelFactory):
    class Meta:
        model = User

    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.LazyAttribute(lambda o: f"{o.username}@exemple.fr")
    password = factory.PostGenerationMethodCall("set_password", "motdepasse")

class ArticleFactory(DjangoModelFactory):
    class Meta:
        model = Article

    titre = factory.Faker("sentence", locale="fr_FR")
    slug = factory.Sequence(lambda n: f"article-{n}")
    contenu = factory.Faker("paragraph", nb_sentences=8, locale="fr_FR")
    auteur = factory.SubFactory(UtilisateurFactory)

# conftest.py
from pytest_factoryboy import register          # fixtures article_factory, utilisateur_factory

from apps.blog.tests.factories import ArticleFactory, UtilisateurFactory

register(UtilisateurFactory)
register(ArticleFactory)
```

- `Sequence` produit une valeur **unique** par objet ; `LazyAttribute` calcule une valeur **à partir des autres champs** ; `SubFactory` crée l'objet lié (l'auteur) ; `Faker` génère du contenu réaliste.
- **Factories plutôt que fixtures JSON** : plus lisibles, plus faciles à maintenir quand le modèle change ; on ne spécifie que ce qui compte pour le test (`statut="publie"`). Alternative : **`model_bakery`**.

## Tester des API

Voir 19.8 (`APIClient`). Authentification : `client.force_authenticate(user)` ou `client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")`. Testez les **codes** (201, 400, 401, 403, 404), le **format** des erreurs, la pagination et les **permissions par rôle**.

## Mocks, temps et services externes

> **Définition — mock.** Objet de remplacement qui simule une dépendance (API externe, horloge, envoi d'e-mail) pour rendre le test **rapide, déterministe et sans effet de bord**.

```python
from datetime import timedelta
from unittest import mock

from django.utils import timezone
from freezegun import freeze_time              # ou time-machine

from apps.blog.models import Article
from apps.blog.services import meteo
from apps.blog.tasks import traiter_evenement

@freeze_time("2026-10-14 12:00")
def test_publication_planifiee(db, django_user_model):
    auteur = django_user_model.objects.create_user("alice", "alice@exemple.fr", "x")
    Article.objects.create(titre="Futur", slug="futur", contenu="x", auteur=auteur, statut="publie",
                           publie_le=timezone.now() + timedelta(days=1))
    assert Article.objects.publies().count() == 0              # l'article planifié n'est pas encore visible

@mock.patch("apps.blog.services.httpx.Client.get")
def test_meteo(mock_get, settings):
    settings.METEO_CLE = "cle-de-test"
    mock_get.return_value.json.return_value = {"temp": 20}
    assert meteo("Paris") == {"temp": 20}

# Tâches Celery : appeler la fonction directement (sans worker ni courtier)
def test_tache_appelee_directement():
    assert traiter_evenement('{"type": "paiement"}') is None
```

- **Règle du `mock.patch`** : on remplace le nom **là où il est utilisé** (`apps.blog.services.httpx...`), pas là où il est défini.
- `freeze_time` fige l'horloge : indispensable pour tester dates d'expiration, publications planifiées, périodes d'essai.
- Outils : **`respx`** (httpx), **`responses`** / `requests-mock`, **`moto`** (AWS), `pytest-mock`. **Aucun appel réseau réel** dans les tests unitaires.

## Réglages de test rapides

```python
# config/settings/test.py
from .base import *

PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]       # TESTS UNIQUEMENT : hachage rapide
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.InMemoryStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}
CELERY_TASK_ALWAYS_EAGER = True
```

Le hachage de mots de passe est volontairement lent (sécurité) : un hacheur rapide **dans les tests uniquement** accélère nettement une suite qui crée beaucoup d'utilisateurs. Autres accélérateurs : `--reuse-db` / `--keepdb`, `pytest -n auto` (parallèle), `setUpTestData`, SQLite en mémoire pour les tests simples (mais **testez sur PostgreSQL en CI** si vous utilisez ses fonctions spécifiques).

## Tests E2E avec Playwright

```bash
uv add --dev pytest-playwright && playwright install
```

```python
def test_connexion(live_server, page):
    page.goto(f"{live_server.url}/comptes/login/")
    page.get_by_label("Nom d'utilisateur").fill("alice")
    page.get_by_label("Mot de passe").fill("motdepasse")
    page.get_by_role("button", name="Connexion").click()
    assert page.get_by_text("Bonjour alice").is_visible()
```

Un test E2E pilote un **vrai navigateur**. Repérez les éléments par **rôle, libellé ou texte** (`get_by_role`, `get_by_label`), comme un utilisateur (et comme un lecteur d'écran), plutôt que par classes CSS fragiles. Réservez-les aux **parcours critiques** (inscription, paiement). Avec `pytest-django`, utilisez `live_server` ; en mode `unittest`, `StaticLiveServerTestCase`.

## Couverture et intégration continue

```bash
pytest --cov=apps --cov-report=term-missing --cov-fail-under=80
```

```yaml
# .github/workflows/ci.yml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:17
        env: { POSTGRES_PASSWORD: postgres, POSTGRES_DB: test }
        ports: ["5432:5432"]
        options: >-
          --health-cmd pg_isready --health-interval 5s --health-timeout 5s --health-retries 10
    env:
      DATABASE_URL: postgres://postgres:postgres@localhost:5432/test
      SECRET_KEY: test-key
      DJANGO_SETTINGS_MODULE: config.settings.test
    steps:
      - uses: actions/checkout@v6
      - uses: astral-sh/setup-uv@v6
      - run: uv sync --frozen
      - run: uv run ruff check . && uv run ruff format --check .
      - run: uv run mypy .
      - run: uv run python manage.py makemigrations --check --dry-run
      - run: uv run pytest -n auto --cov=apps
```

La **couverture** (*coverage*) mesure la part du code exécutée par les tests ; c'est un **indicateur** (un code non couvert est forcément non testé), pas une garantie de qualité (un code couvert peut être mal vérifié). L'**intégration continue (CI)** exécute automatiquement lint, types, contrôle des migrations et tests à chaque `push`, sur une base **PostgreSQL réelle**.

## Bonnes pratiques

- Un test = **un comportement**, nom explicite, **indépendant** des autres (méthode **Arrange – Act – Assert** : préparer, agir, vérifier).
- Testez **cas nominaux, limites et refusés** (permissions !) ; un bogue corrigé appelle un test qui l'aurait attrapé.
- **`assertNumQueries`** sur les pages sensibles ; mode `fetch_mode(FETCH_RAISE)` (6.1) pour repérer les N+1.
- Vérifiez en CI : `makemigrations --check`, `manage.py check --deploy`, linting, types.
- Ne testez pas Django lui-même : testez **votre** logique.

## À retenir

- **Pyramide** : beaucoup d'unitaires, quelques intégrations, peu d'E2E.
- `TestCase` / pytest-django + factories + mocks (réseau, temps) + `assertNumQueries`.
- Une CI qui exécute lint, types, migrations, tests sur PostgreSQL est le filet de sécurité du projet.

---

# Sécurité

## Objectifs d'apprentissage

Connaître les protections intégrées de Django et leurs limites ; appliquer la liste de contrôle de production ; configurer une **Content Security Policy** ; identifier et corriger les vulnérabilités courantes (OWASP) ; gérer secrets, dépendances, limitation de débit et sécurité d'infrastructure.

## Les protections intégrées

Django est **sûr par défaut** à condition de ne pas contourner ses mécanismes.

| Menace | Protection Django |
| --- | --- |
| **Injection SQL** | ORM et requêtes **paramétrées** |
| **XSS** | Échappement automatique des templates ; **CSP** (6.0) |
| **CSRF** | Middleware + `{% csrf_token %}` |
| **Clickjacking** | `XFrameOptionsMiddleware` (`X_FRAME_OPTIONS`) |
| **Fixation / vol de session** | Cookies `HttpOnly`, clé régénérée à la connexion |
| **Mots de passe** | Hachage PBKDF2 / Argon2, validateurs |
| **Host header** | `ALLOWED_HOSTS` |
| **Téléversements** | Noms nettoyés, limites de taille |
| **HTTPS** | `SECURE_SSL_REDIRECT`, HSTS |

> **Définition — clickjacking.** Attaque qui charge votre site dans un `<iframe>` invisible sur une page piégée pour tromper l'utilisateur et lui faire cliquer sur vos boutons à son insu. `X-Frame-Options: DENY` interdit l'inclusion dans un cadre.

## Liste de contrôle de production

```bash
python manage.py check --deploy
```

```python
DEBUG = False
SECRET_KEY = env("SECRET_KEY")                          # longue, aléatoire, jamais versionnée ; rotation via SECRET_KEY_FALLBACKS
ALLOWED_HOSTS = ["exemple.fr", "www.exemple.fr"]

SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_HSTS_SECONDS = 31_536_000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SECURE = True
CSRF_TRUSTED_ORIGINS = ["https://exemple.fr"]
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"
X_FRAME_OPTIONS = "DENY"
DATA_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024
```

| Réglage | Effet |
| --- | --- |
| `SECURE_SSL_REDIRECT` | Redirige tout le HTTP vers HTTPS |
| `SECURE_HSTS_*` | Le navigateur n'utilise plus que HTTPS pour ce domaine (commencez par une durée courte avant d'activer `PRELOAD`, difficile à annuler) |
| `*_COOKIE_SECURE` / `HTTPONLY` / `SAMESITE` | Cookies HTTPS seul / illisibles par JS / limités en contexte inter-sites |
| `SECURE_CONTENT_TYPE_NOSNIFF` | Interdit au navigateur de « deviner » le type d'un fichier |
| `SECURE_REFERRER_POLICY` | Limite l'URL transmise au site de destination |
| `SECURE_CROSS_ORIGIN_OPENER_POLICY` | Isole la fenêtre des autres origines |
| `DATA_UPLOAD_MAX_MEMORY_SIZE` | Plafond de la taille d'un corps de requête |

## Content Security Policy *(Django 6.0, ajout)*

> **Définition — CSP.** Politique, annoncée par un en-tête HTTP, qui dit au navigateur **de quelles sources** il peut charger scripts, styles, images, cadres, etc. Même si un attaquant réussit à injecter du HTML (XSS), le navigateur **refuse d'exécuter** un script non autorisé : l'impact est très réduit.

Django 6.0 l'intègre :

```python
from django.utils.csp import CSP

MIDDLEWARE += ["django.middleware.csp.ContentSecurityPolicyMiddleware"]
TEMPLATES[0]["OPTIONS"]["context_processors"] += ["django.template.context_processors.csp"]

SECURE_CSP_REPORT_ONLY = {                               # 1) commencer en mode « rapport » seulement
    "default-src": [CSP.SELF],
    "script-src": [CSP.SELF, CSP.NONCE],                 # nonce généré par requête
    "style-src": [CSP.SELF, CSP.NONCE],
    "img-src": [CSP.SELF, "data:", "https:"],
    "object-src": [CSP.NONE],
    "base-uri": [CSP.NONE],
    "frame-ancestors": [CSP.NONE],
    "report-uri": "/csp-report/",
}
# 2) puis passer à l'application stricte : SECURE_CSP = {...}
```

```django
<script nonce="{{ csp_nonce }}">/* script en ligne autorisé */</script>
```

- Une **directive** (`script-src`, `img-src`…) liste les sources permises ; `CSP.SELF` = votre propre origine ; `CSP.NONE` = rien.
- Un **nonce** est une valeur aléatoire **unique par requête** : seuls les scripts portant ce nonce s'exécutent. C'est ce qui permet des scripts en ligne **sans** `'unsafe-inline'`.
- **Démarche** : d'abord `SECURE_CSP_REPORT_ONLY` (le navigateur **signale** les violations sans rien bloquer), corrigez ce qui est signalé, puis activez `SECURE_CSP`.
- Évitez `'unsafe-inline'` et `'unsafe-eval'`, qui annulent l'intérêt de la CSP. `json_script` (7.3) est compatible avec une CSP stricte. Pour les versions antérieures : **`django-csp`**.

## CSRF en détail *(ajout)*

> **Rappel.** Le navigateur joint **automatiquement** les cookies (dont la session) à toute requête vers votre domaine, quel que soit le site qui l'a déclenchée. Le CSRF exploite cette propriété ; la parade consiste à exiger une preuve que la requête provient **de vos propres pages**.

### Fonctionnement exact (`CsrfViewMiddleware`)

1. À la première page qui utilise `{% csrf_token %}` (ou `get_token(request)`), Django pose un cookie **`csrftoken`** contenant un **secret** de 32 caractères (ou le stocke en session si `CSRF_USE_SESSIONS = True`).
2. `{% csrf_token %}` écrit dans le formulaire un champ caché `csrfmiddlewaretoken`. Ce jeton est un **dérivé masqué** du secret (il change à chaque affichage : protection contre l'attaque *BREACH*).
3. Pour toute requête **non sûre** (`POST`, `PUT`, `PATCH`, `DELETE`), le middleware contrôle, **dans l'ordre** :
   - l'en-tête **`Origin`**, s'il est présent : il doit correspondre à l'hôte de la requête ou figurer dans `CSRF_TRUSTED_ORIGINS` ;
   - pour une requête **HTTPS sans `Origin`**, l'en-tête **`Referer`**, vérifié de façon stricte (même origine ou origine de confiance) ;
   - le **jeton** : champ `csrfmiddlewaretoken` **ou** en-tête `X-CSRFToken`, comparé au secret du cookie/session.
4. Échec : réponse **403** produite par la vue `CSRF_FAILURE_VIEW` (par défaut `django.views.csrf.csrf_failure`) ; avec `DEBUG = True`, la raison précise est affichée.

Les méthodes **sûres** (`GET`, `HEAD`, `OPTIONS`, `TRACE`) ne sont **jamais** contrôlées : **ne modifiez jamais d'état dans un `GET`**.

### Réglages

| Réglage | Défaut | Rôle |
| --- | --- | --- |
| `CSRF_COOKIE_NAME` | `"csrftoken"` | Nom du cookie |
| `CSRF_COOKIE_AGE` | `31449600` (1 an) | Durée de vie |
| `CSRF_COOKIE_SECURE` | `False` | `True` en production |
| `CSRF_COOKIE_HTTPONLY` | `False` | `True` si votre JavaScript n'a **pas** besoin de lire le cookie (le jeton est alors passé par le HTML) |
| `CSRF_COOKIE_SAMESITE` | `"Lax"` | Restriction inter-sites |
| `CSRF_COOKIE_DOMAIN`, `CSRF_COOKIE_PATH` | `None`, `"/"` | Portée (un domaine partagé entre sous-domaines **élargit** la surface d'attaque) |
| `CSRF_USE_SESSIONS` | `False` | Stocke le secret dans la session (pas de cookie dédié) ; exige `SessionMiddleware` avant |
| `CSRF_HEADER_NAME` | `"HTTP_X_CSRFTOKEN"` | Clé `META` de l'en-tête attendu (donc `X-CSRFToken`) |
| `CSRF_TRUSTED_ORIGINS` | `[]` | Origines **avec schéma** autorisées pour les requêtes inter-origines (`["https://app.exemple.fr"]`) |
| `CSRF_FAILURE_VIEW` | `django.views.csrf.csrf_failure` | Chemin pointé de la vue d'échec |

### Décorateurs

| Décorateur | Effet |
| --- | --- |
| `@csrf_exempt` | **Désactive** le contrôle pour la vue (webhooks signés, API à jeton non lié aux cookies). À manier avec précaution |
| `@csrf_protect` | Active le contrôle pour une vue même si le middleware est retiré |
| `@requires_csrf_token` | Rend `{% csrf_token %}` utilisable sans rejeter la requête |
| `@ensure_csrf_cookie` | Force l'envoi du cookie (pages sans formulaire qui font du JavaScript `fetch`) |

### Requêtes JavaScript (`fetch`)

```django
{# templates/base.html #}
<meta name="csrf-token" content="{{ csrf_token }}">
```

```javascript
// static/js/api.js
const jeton = document.querySelector('meta[name="csrf-token"]').content;

async function envoyer(url, donnees) {
  const reponse = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-CSRFToken": jeton },
    credentials: "same-origin",            // joint les cookies uniquement vers le même site
    body: JSON.stringify(donnees),
  });
  if (!reponse.ok) throw new Error(`HTTP ${reponse.status}`);
  return reponse.json();
}
```

### Quand l'exemption est légitime

Un point d'accès qui s'authentifie **par un en-tête** (`Authorization: Bearer …`, signature HMAC de webhook) et **non par un cookie** n'est pas vulnérable au CSRF, car le navigateur d'une victime n'ajoute pas cet en-tête tout seul. Dans ce cas seulement, `@csrf_exempt` est acceptable — et la vue doit **vérifier la signature**. Dans tous les autres cas, gardez la protection.

```python
import hashlib, hmac
from django.conf import settings
from django.http import HttpResponse, HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

@csrf_exempt                                            # pas de cookie de session ici : l'authenticité vient de la signature
@require_POST
def webhook(request):
    attendu = hmac.new(settings.WEBHOOK_SECRET.encode(), request.body, hashlib.sha256).hexdigest()
    recu = request.headers.get("X-Signature", "")
    if not hmac.compare_digest(attendu, recu):          # comparaison en temps constant
        return HttpResponseForbidden()
    return HttpResponse(status=204)
```

> **Tests.** Le `Client` de test **désactive** le contrôle CSRF par défaut ; utilisez `Client(enforce_csrf_checks=True)` pour tester qu'un `POST` sans jeton est rejeté (voir « Tests »).

## XSS et échappement en détail *(ajout)*

### Ce que Django fait pour vous

Le moteur de templates **échappe automatiquement** `<`, `>`, `&`, `"` et `'` dans toute variable `{{ ... }}`. L'échappement est correct **dans un contexte HTML (texte et attributs entre guillemets)**. Il ne suffit **pas** dans les autres contextes :

| Contexte | Exemple | Sûr ? | Remède |
| --- | --- | --- | --- |
| Texte HTML | `<p>{{ commentaire }}</p>` | Oui | — |
| Attribut **entre guillemets** | `<input value="{{ valeur }}">` | Oui | **Toujours** mettre des guillemets |
| Attribut **sans guillemets** | `<input value={{ valeur }}>` | **Non** | Guillemets obligatoires |
| URL dans `href`/`src` | `<a href="{{ url }}">` | **Non** : `javascript:alert(1)` passe | Valider le **schéma** (`http`, `https`) à l'enregistrement |
| Dans un `<script>` | `<script>var n = "{{ nom }}";</script>` | **Non** | `{{ donnees\|json_script:"id" }}` |
| Dans un gestionnaire `onclick=` | `onclick="f('{{ x }}')"` | **Non** | Éviter ; `data-*` + JS externe |
| Dans une feuille de style | `style="color: {{ c }}"` | **Non** | Liste blanche de valeurs |

```django
{# Transmettre des données à JavaScript SANS risque : json_script #}
{{ stats|json_script:"stats-data" }}
<script>
  const stats = JSON.parse(document.getElementById("stats-data").textContent);
</script>
```

### Les échappatoires dangereuses

| Outil | Effet | Précaution |
| --- | --- | --- |
| `{{ x\|safe }}` | N'échappe **pas** | Uniquement pour du HTML que **vous** avez produit ou assaini |
| `{% autoescape off %}…{% endautoescape %}` | Désactive l'échappement du bloc | Très rarement justifié |
| `mark_safe(chaine)` | Déclare une chaîne sûre : **plus aucune protection** | Jamais sur une valeur issue d'une saisie |
| `format_html(gabarit, *args)` | Assemble du HTML en **échappant les arguments** | **À préférer à `mark_safe` + f-string** |
| `conditional_escape`, `escape` (`django.utils.html`) | Échappent explicitement | Dans du code Python qui construit du HTML |
| `strip_tags`, filtre `striptags` | Retire les balises | **Pas une défense XSS** (ne garantit pas un résultat sûr) |
| `urlize` | Transforme les URL en liens | N'échappe pas dans tous les cas si combiné à `safe` |

```python
from django.utils.html import format_html, format_html_join

# BON : les arguments sont échappés
def lien_profil(user):
    return format_html('<a href="{}">{}</a>', user.get_absolute_url(), user.get_full_name())

# MAUVAIS : f-string + mark_safe → XSS si user.nom contient du HTML
# return mark_safe(f'<a href="{user.get_absolute_url()}">{user.nom}</a>')

def liste_tags(tags):
    return format_html("<ul>{}</ul>", format_html_join("", "<li>{}</li>", ((t.nom,) for t in tags)))
```

Pour du **HTML riche saisi par les utilisateurs** (éditeur WYSIWYG, Markdown), assainissez avec une liste blanche de balises et d'attributs (`nh3`, ou `bleach`) **à l'enregistrement et/ou à l'affichage**, puis seulement ensuite marquez le résultat comme sûr.

**Défense en profondeur :** en-tête **CSP** (voir « Content Security Policy »), cookies de session `HttpOnly`, `X-Content-Type-Options: nosniff`, et — pour les liens saisis — un validateur restreint aux schémas web :

```python
# apps/blog/models.py
from django.core.validators import URLValidator

class Lien(models.Model):
    url = models.URLField(validators=[URLValidator(schemes=["http", "https"])])
```

## Cookies : attributs, préfixes et bonnes pratiques *(ajout)*

| Attribut | Rôle | Recommandation |
| --- | --- | --- |
| `Secure` | Envoi en HTTPS seulement | **Toujours** en production |
| `HttpOnly` | Illisible depuis JavaScript | Session : **oui** ; CSRF : oui si possible |
| `SameSite=Lax` | Pas d'envoi sur les sous-requêtes inter-sites ; envoi sur une navigation `GET` de haut niveau | Défaut de Django, bon compromis |
| `SameSite=Strict` | Jamais envoyé inter-sites | Plus sûr, mais un lien externe vers votre site arrive « déconnecté » |
| `SameSite=None` | Toujours envoyé (exige `Secure`) | Uniquement pour les contenus intégrés tiers |
| `Domain` | Partage avec les sous-domaines | Ne le définissez **que si nécessaire** |
| `Max-Age` / `Expires` | Durée | La plus courte possible |
| Préfixe **`__Host-`** | Le navigateur impose `Secure`, `Path=/` et **aucun** `Domain` : le cookie ne peut pas être écrasé par un sous-domaine | Recommandé pour la session |

```python
# settings/prod.py : cookies durcis
SESSION_COOKIE_NAME = "__Host-sessionid"       # exige Secure, Path="/", pas de SESSION_COOKIE_DOMAIN
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True                  # défaut
SESSION_COOKIE_SAMESITE = "Lax"                 # défaut
CSRF_COOKIE_NAME = "__Host-csrftoken"
CSRF_COOKIE_SECURE = True
CSRF_COOKIE_SAMESITE = "Lax"
```

Règles : **aucune donnée sensible** dans un cookie en clair (préférez la session serveur) ; un cookie **signé** n'est pas chiffré ; la taille totale des cookies d'un domaine est limitée (environ 4 Ko par cookie) ; les cookies sont envoyés à **chaque** requête (y compris les images) : gardez-les petits.

## HTTPS, proxys et en-tête `Host` *(ajout)*

### `ALLOWED_HOSTS` : se protéger de l'en-tête `Host` forgé

Django compare l'hôte demandé à `ALLOWED_HOSTS` (via `get_host()`) et lève `DisallowedHost` (réponse **400**) sinon. Sans cela, un attaquant pourrait faire générer au site de **faux liens** (e-mails de réinitialisation pointant vers son domaine : *host header poisoning*).

| Entrée | Signification |
| --- | --- |
| `"exemple.fr"` | Domaine exact |
| `".exemple.fr"` | `exemple.fr` **et** tous ses sous-domaines |
| `"*"` | Tout (**à proscrire** en production) |

*(Avec `DEBUG = True` et une liste vide, `localhost`, `127.0.0.1` et `[::1]` sont acceptés.)*

### Derrière un proxy inverse (Nginx, load balancer, CDN)

L'application ne voit que la connexion **du proxy** : sans configuration, elle croit être en HTTP, avec l'hôte interne.

| Réglage | Rôle | Condition de sûreté |
| --- | --- | --- |
| `SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")` | Fait de `request.is_secure()` la valeur `True` quand le proxy annonce HTTPS | Le proxy **doit supprimer ou réécrire** cet en-tête venant du client, et l'application **ne doit être joignable que par le proxy** |
| `USE_X_FORWARDED_HOST = True` | `get_host()` lit `X-Forwarded-Host` | Seulement si le proxy le fixe lui-même ; sinon, laissez `False` et faites transmettre `Host` |
| `USE_X_FORWARDED_PORT = True` | `get_port()` lit `X-Forwarded-Port` | Idem |
| `SECURE_SSL_REDIRECT = True` | Redirige HTTP → HTTPS | Sans `SECURE_PROXY_SSL_HEADER`, **boucle de redirections** derrière un proxy TLS |
| `SECURE_REDIRECT_EXEMPT = [r"^sante/$"]` | Expressions régulières de chemins **non redirigés** | Pour une sonde de santé en HTTP interne |
| `SECURE_SSL_HOST` | Hôte de la redirection HTTPS | Rarement utile |

```nginx
# Nginx en bordure (premier proxy) : on ÉCRASE les en-têtes du client plutôt que de les accumuler
location / {
    proxy_pass http://127.0.0.1:8000;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Forwarded-For $remote_addr;      # remplace la valeur éventuellement forgée par le client
}
```

> **Piège classique.** Activer `SECURE_PROXY_SSL_HEADER` alors que l'application est exposée directement : n'importe quel client peut envoyer `X-Forwarded-Proto: https` et faire croire à Django que la connexion est sécurisée (cookies `Secure`, contournement de `SECURE_SSL_REDIRECT`). Fermez l'accès direct (pare-feu, réseau privé, socket Unix).

### HSTS : déployer progressivement

`SECURE_HSTS_SECONDS` demande aux navigateurs de **n'utiliser que HTTPS** pendant la durée indiquée. Une erreur est **difficile à annuler** (les navigateurs mémorisent la consigne). Procédez par paliers :

```python
SECURE_HSTS_SECONDS = 3600                  # 1) une heure : on vérifie que tout fonctionne en HTTPS
# SECURE_HSTS_SECONDS = 2592000             # 2) un mois
# SECURE_HSTS_SECONDS = 31536000            # 3) un an
SECURE_HSTS_INCLUDE_SUBDOMAINS = False      # True seulement si TOUS les sous-domaines sont en HTTPS
SECURE_HSTS_PRELOAD = False                 # True = engagement pour la liste « preload » des navigateurs (quasi irréversible)
```

## En-têtes HTTP de sécurité : tableau de référence *(ajout)*

| En-tête | Fourni par | Réglage / défaut | Rôle |
| --- | --- | --- | --- |
| `Strict-Transport-Security` | `SecurityMiddleware` | `SECURE_HSTS_SECONDS` (`0`) | Force HTTPS |
| `X-Content-Type-Options: nosniff` | `SecurityMiddleware` | `SECURE_CONTENT_TYPE_NOSNIFF` (`True`) | Interdit au navigateur de « deviner » le type MIME |
| `Referrer-Policy` | `SecurityMiddleware` | `SECURE_REFERRER_POLICY` (`"same-origin"`) | Limite les fuites d'URL via `Referer` |
| `Cross-Origin-Opener-Policy` | `SecurityMiddleware` | `SECURE_CROSS_ORIGIN_OPENER_POLICY` (`"same-origin"`) | Isole la fenêtre des autres origines |
| `X-Frame-Options` | `XFrameOptionsMiddleware` | `X_FRAME_OPTIONS` (`"DENY"`) | Anti-clickjacking |
| `Content-Security-Policy` | `ContentSecurityPolicyMiddleware` *(6.0)* | `SECURE_CSP`, `SECURE_CSP_REPORT_ONLY` | Liste blanche des sources de scripts, styles, images… |
| `Permissions-Policy`, `Cross-Origin-Resource-Policy`, `Cross-Origin-Embedder-Policy` | **Pas natif** | Middleware maison (voir « Middleware ») ou proxy | Restreint les API du navigateur / isole les ressources |
| `Cache-Control: private, no-store` | `@never_cache`, `@cache_control` | — | Empêche de mettre en cache les pages personnelles |
| `Vary: Cookie` | `SessionMiddleware` | Automatique si la session est lue | Évite de servir à un utilisateur la page d'un autre depuis un cache partagé |

**Vérification :** `python manage.py check --deploy` (avertissements `security.W…`) et un test de l'en-tête de réponse (`self.assertEqual(r.headers["X-Frame-Options"], "DENY")`).

## Sécurité des fichiers téléversés : compléments *(ajout)*

La liste de contrôle de la section « Fichiers statiques et médias » se met en pratique ainsi :

```python
# apps/blog/models.py
import uuid
from pathlib import Path

from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models

def chemin_aleatoire(instance, nom_fichier: str) -> str:
    """Nom serveur aléatoire : on ne réutilise jamais le nom fourni par le client (traversée de chemin, écrasement)."""
    return f"documents/{uuid.uuid4().hex}{Path(nom_fichier).suffix.lower()}"

def valider_taille(fichier):
    if fichier.size > 5 * 1024 * 1024:
        raise ValidationError("Fichier trop volumineux (5 Mo maximum).", code="trop_gros")

def valider_signature_pdf(fichier):
    debut = fichier.read(5)
    fichier.seek(0)                                              # revenir au début, sinon le fichier serait tronqué à l'enregistrement
    if debut != b"%PDF-":
        raise ValidationError("Ce fichier n'est pas un PDF valide.", code="pas_un_pdf")

class Document(models.Model):
    proprietaire = models.ForeignKey("comptes.Utilisateur", on_delete=models.CASCADE)
    fichier = models.FileField(upload_to=chemin_aleatoire,
                               validators=[FileExtensionValidator(["pdf"]), valider_taille, valider_signature_pdf])
```

| Réglage | Défaut | Rôle |
| --- | --- | --- |
| `FILE_UPLOAD_MAX_MEMORY_SIZE` | 2,5 Mo | Au-delà, le fichier est écrit sur disque temporaire (**ce n'est pas une limite** de taille) |
| `DATA_UPLOAD_MAX_MEMORY_SIZE` | 2,5 Mo | Limite du corps **hors fichiers** |
| `DATA_UPLOAD_MAX_NUMBER_FIELDS` | 1000 | Nombre maximal de champs dans une requête |
| `DATA_UPLOAD_MAX_NUMBER_FILES` | 100 | Nombre maximal de fichiers par requête |
| `FILE_UPLOAD_PERMISSIONS` | `0o644` | Droits des fichiers enregistrés |
| `FILE_UPLOAD_DIRECTORY_PERMISSIONS` | `None` | Droits des répertoires créés |
| `FILE_UPLOAD_TEMP_DIR` | `None` | Dossier temporaire |
| `FILE_UPLOAD_HANDLERS` | mémoire + fichier temporaire | Gestionnaires de téléversement (quotas, barres de progression) |

La **vraie** limite de taille se pose **en amont** : `client_max_body_size` (Nginx) ou équivalent, avant même que Django reçoive le corps. Pour les **images**, `ImageField` vérifie avec Pillow que le fichier est une image ; contre les « bombes de décompression », gardez la limite `Image.MAX_IMAGE_PIXELS` de Pillow. Les fichiers **SVG** et **HTML** téléversés sont de potentiels vecteurs de **XSS** : ne les servez pas depuis votre domaine principal (domaine de médias séparé, `Content-Disposition: attachment`).

## `SECRET_KEY` : à quoi elle sert, et ce que sa fuite permet *(ajout)*

| Utilisation | Conséquence d'une fuite |
| --- | --- |
| **Signature** des données (`django.core.signing` : cookies signés, sessions `signed_cookies`, messages en cookie) | Forgeage de données signées |
| **Hachage d'authentification de session** (`HASH_SESSION_KEY`) et moteur de session `signed_cookies` | Avec un hachage de mot de passe connu, forgeage du hachage de session ; avec `signed_cookies`, forgeage d'une session entière |
| **Jetons** de réinitialisation de mot de passe et d'activation | Création de liens de réinitialisation valides |
| `salted_hmac()` (utilisé en interne par plusieurs fonctionnalités) | Idem |

Une `SECRET_KEY` doit être **longue, aléatoire et unique** (`django.core.management.utils.get_random_secret_key()`) ; `check --deploy` signale les clés faibles. En cas de fuite : générez une nouvelle clé, placez l'**ancienne** dans `SECRET_KEY_FALLBACKS` le temps de la migration, puis retirez-la.

## Journaux de sécurité *(ajout)*

Django émet des journaux dédiés : `django.security.csrf` (échecs CSRF), `django.security.DisallowedHost`, `django.security.SuspiciousOperation` (et sous-loggers : `SuspiciousFileOperation`, `SuspiciousMultipartForm`…), `django.request` (erreurs 4xx/5xx), `django.server`. Configurez-les dans `LOGGING` pour **alerter** (Sentry, e-mail aux `ADMINS`) sur les rafales de `SuspiciousOperation` : elles trahissent souvent un balayage ou une attaque. Ne journalisez **jamais** de mots de passe, jetons, en-tête `Authorization` ni cookies (`sensitive_variables` / `sensitive_post_parameters` masquent ces valeurs dans les rapports d'erreur).

## Les vulnérabilités à connaître

| Faille | Cause | Parade |
| --- | --- | --- |
| **XSS** | `\|safe`, `mark_safe`, `innerHTML` avec des données utilisateur | Laisser l'échappement ; assainir avec **`nh3`** / `bleach` si HTML riche ; CSP |
| **Injection SQL** | `raw()` / `extra()` / `cursor.execute` avec f-strings | **Paramètres** (`%s`) ; ORM |
| **CSRF** | Pas de jeton | `{% csrf_token %}`, `X-CSRFToken`, cookies `SameSite` |
| **IDOR** (accès direct à un objet) | Pas de contrôle de propriété | **Filtrer par utilisateur** (`get_object_or_404(Article, pk=pk, auteur=request.user)`), permissions d'objet |
| **Mass assignment** | `fields = "__all__"` | Liste **explicite** de champs |
| **Redirection ouverte** | `redirect(request.GET["next"])` | `url_has_allowed_host_and_scheme()` |
| **Traversée de chemin / upload** | Nom de fichier utilisateur | Valider, renommer, hors racine web |
| **SSRF** | Appeler une URL fournie par l'utilisateur | Liste blanche, bloquer les IP privées |
| **Désérialisation** | `pickle` sur des données non fiables | JSON uniquement |
| **Fuite d'informations** | `DEBUG = True`, traces d'erreurs | `DEBUG = False`, Sentry, pages d'erreur génériques |
| **Énumération** | Messages « utilisateur inconnu » | Messages identiques |
| **Force brute** | Connexions illimitées | `django-axes`, `django-ratelimit`, throttling DRF |

**Comprendre chaque famille :**

- **XSS** (*Cross-Site Scripting*) : un script fourni par un attaquant est exécuté dans le navigateur de la victime (vol de session, actions à sa place). Django l'empêche par défaut en échappant le HTML ; la faille apparaît quand **vous** désactivez cet échappement.
- **IDOR** (*Insecure Direct Object Reference*) : changer `/commandes/42/` en `/commandes/43/` donne accès à la commande d'un autre. Parade : ne jamais faire confiance à l'identifiant, **toujours filtrer par propriétaire**.
- **Mass assignment** : un attaquant ajoute `is_staff=on` à un formulaire ; avec `fields = "__all__"`, le champ serait pris en compte.
- **Redirection ouverte** : `?next=https://site-pirate.fr` utilisé pour une phishing crédible ; on vérifie que la cible est un hôte autorisé.
- **SSRF** (*Server-Side Request Forgery*) : l'attaquant fait appeler par **votre serveur** une adresse interne (métadonnées cloud, base interne).

```python
from django.http import HttpResponseRedirect
from django.utils.http import url_has_allowed_host_and_scheme

def apres_connexion(request):
    suivant = request.POST.get("next", "")
    if not url_has_allowed_host_and_scheme(suivant, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        suivant = "/"
    return HttpResponseRedirect(suivant)
```

```python
from django.http import HttpResponse
from django.views.decorators.debug import sensitive_post_parameters

@sensitive_post_parameters("motdepasse")          # masquées dans les rapports d'erreur
def connexion(request):
    return HttpResponse("Connexion")
```

## Secrets et configuration

- **Jamais** de secrets dans Git : `.env` ignoré, **variables d'environnement**, gestionnaires de secrets (Vault, AWS/GCP Secret Manager, SOPS).
- Une **`SECRET_KEY` différente** par environnement ; **rotation** avec `SECRET_KEY_FALLBACKS` (les anciennes clés restent valides en lecture le temps de la transition).
- Comptes de base de données aux **privilèges minimaux** (principe du moindre privilège) ; **TLS** vers la base.
- Un secret **déjà commité** est **compromis** : il faut le **renouveler**, pas seulement le supprimer du dépôt (l'historique Git le conserve).

## Dépendances et mises à jour

```bash
uv run pip-audit                           # vulnérabilités connues dans les dépendances
uv add --dev bandit && bandit -r apps      # analyse statique de sécurité (ou règles « S » de ruff)
```

- **Appliquez les correctifs de sécurité** Django rapidement : ils sont annoncés sur **django-announce** (et `security@djangoproject.com` pour signaler une faille). Suivez uniquement les versions **supportées** (5.2 LTS, 6.0, 6.1).
- **Dependabot / Renovate** pour les mises à jour automatiques ; verrouillez les versions ; relisez les nouveaux paquets avant installation (risque de paquets malveillants).

## Limitation de débit et protection des comptes

```python
INSTALLED_APPS += ["axes"]
AUTHENTICATION_BACKENDS = ["axes.backends.AxesStandaloneBackend", "django.contrib.auth.backends.ModelBackend"]
MIDDLEWARE += ["axes.middleware.AxesMiddleware"]
AXES_FAILURE_LIMIT = 5
AXES_COOLOFF_TIME = 1                    # 5 échecs → blocage 1 heure
```

```python
from django.http import HttpResponse
from django_ratelimit.decorators import ratelimit

@ratelimit(key="ip", rate="5/m", block=True)
def connexion(request):
    return HttpResponse("Connexion")
```

Le **blocage par IP** est contournable (adresses multiples) et peut pénaliser des réseaux partagés : combinez-le avec un blocage **par compte**, la **2FA** et la détection d'anomalies.

## Sécurité de l'infrastructure

- **HTTPS** (Let's Encrypt, Caddy), **HSTS**, TLS ≥ 1.2.
- Conteneurs : **utilisateur non root**, images minimales, pas de secrets dans les images.
- **Pare-feu**, base **non exposée**, sauvegardes **chiffrées et testées** (une sauvegarde jamais restaurée n'est pas une sauvegarde).
- **Journaux** d'audit, alertes (Sentry), surveillance.
- Références : **OWASP Top 10**, guide « Security in Django » de la documentation officielle.

## À retenir

- Django protège par défaut : **ne contournez pas** l'échappement, le CSRF, l'ORM paramétré.
- `check --deploy` + HTTPS/HSTS/cookies sécurisés + **CSP** (commencer en mode rapport).
- Les failles réelles sont surtout **logiques** (IDOR, mass assignment) : filtrez par propriétaire, listez les champs.

- Approfondissements : **CSRF** (jeton masqué + contrôle `Origin`/`Referer`, réglages `CSRF_*`), **XSS** (échappement selon le contexte, `json_script`, `format_html`), **cookies** (`Secure`, `HttpOnly`, `SameSite`, préfixe `__Host-`), **proxys** (`SECURE_PROXY_SSL_HEADER` seulement si l'application n'est joignable que par le proxy), **en-têtes HTTP** et **fichiers téléversés**.

---

# Performances

## Objectifs d'apprentissage

Adopter une démarche **mesurer → corriger → re-mesurer** ; utiliser les bons outils de profilage (développement et production) ; appliquer par ordre d'impact les optimisations (base, cache, tâches, statiques, connexions, serveur) ; gérer pagination et gros volumes ; régler Gunicorn/ASGI ; optimiser côté réseau et navigateur.

## Mesurer d'abord

> **Règle d'or.** *« L'optimisation prématurée est la racine de tous les maux »* (Knuth). On n'optimise **jamais sans mesure** : l'intuition se trompe presque toujours sur l'endroit où le temps est perdu. Un **profil** montre où va le temps ; une **mesure avant/après** prouve le gain.

| Outil | Usage |
| --- | --- |
| **`django-debug-toolbar`** | Requêtes SQL, doublons, temps, templates (développement) |
| **`django-silk`**, **`django-querycount`** | Profilage de requêtes / SQL |
| **Sentry Performance**, **OpenTelemetry**, **Datadog**, **New Relic** | Production (APM : *Application Performance Monitoring*) |
| `EXPLAIN ANALYZE` (`.explain()`), `pg_stat_statements` | Base de données |
| **`py-spy`**, `cProfile`, **Scalene** | Profilage Python |
| **`locust`**, **`k6`**, `wrk` | Tests de charge |

Indicateurs à suivre : **latence** (médiane et surtout **p95 / p99**, car la moyenne cache les requêtes lentes), **débit** (requêtes par seconde), **taux d'erreur**, **nombre de requêtes SQL par page**, **utilisation mémoire / CPU**.

## Les gains les plus importants (par ordre d'impact)

1. **Base de données** : supprimer le **N+1**, ajouter les **index** utiles, `only()` / `values()`, paginer, agréger en SQL (section « ORM : requêtes et optimisation »). C'est presque toujours **là** que se trouve le goulot.
2. **Cache** : fragments, vues, objets coûteux, Redis (section « Messages, sessions et cache »).
3. **Tâches lentes en arrière-plan** (section « Tâches en arrière-plan »).
4. **Statiques via CDN / serveur web**, compression, cache HTTP.
5. **Connexions** : pool psycopg (`"pool": True`) ou **PgBouncer** ; `CONN_MAX_AGE`.
6. **Serveur d'application** : nombre de workers adapté, `gthread` / async si E/S.

**Pourquoi les connexions comptent.** Établir une connexion PostgreSQL coûte plusieurs millisecondes (négociation, authentification). Sans réutilisation, chaque requête la paie. Un **pool** garde des connexions ouvertes et les prête ; **PgBouncer** joue ce rôle au niveau de l'infrastructure quand de nombreux processus se connectent à la même base (PostgreSQL gère mal des milliers de connexions simultanées).

## Pagination et gros volumes

```python
# python manage.py shell
from django.core.paginator import Paginator

qs = Article.objects.publies()
paginator = Paginator(qs, 25)                                   # ou CursorPagination (DRF) : pagination par « curseur » stable et rapide
print(paginator.num_pages, len(paginator.page(1).object_list))

for article in qs.iterator(chunk_size=2000):                    # mémoire constante
    print(article.titre)

auteur = Utilisateur.objects.first()
objets = [Article(titre=f"Lot {i}", slug=f"lot-{i}", contenu="x", auteur=auteur) for i in range(5000)]
Article.objects.bulk_create(objets, batch_size=1000)
```

- `Paginator` compte le total (une requête `COUNT(*)`, coûteuse sur de grandes tables) puis découpe avec `LIMIT/OFFSET`.
- **`iterator(chunk_size=…)`** lit par paquets via un curseur serveur : la mémoire reste constante même sur des millions de lignes, mais le cache du QuerySet est désactivé (on ne peut parcourir qu'une fois).
- **`bulk_create`** regroupe les insertions : 5 000 insertions en quelques requêtes au lieu de 5 000.

> **`OFFSET` élevé est lent** sur de très grandes tables (la base doit lire puis jeter toutes les lignes précédentes). Préférez la **pagination par curseur** (« donne-moi les 20 lignes après la clé d'ordre X ») : coût constant, résultats stables si des données arrivent pendant la navigation.

## Modèles et templates

- `{% cache %}` pour les blocs coûteux ; le chargeur de templates **mis en cache** est activé automatiquement hors `DEBUG` (les fichiers ne sont pas relus à chaque requête).
- Évitez les **requêtes dans les templates** (boucles sur des relations non préchargées) ; préparez les données dans la vue.
- `django.contrib.humanize` et filtres lourds : à utiliser avec mesure.
- Index de base : un index **composite** (`Meta.indexes`) qui correspond à vos filtres+tris les plus fréquents vaut mieux que plusieurs index isolés ; vérifiez avec `explain()` qu'il est utilisé.

## Serveur d'application

```bash
gunicorn config.wsgi:application --workers 5 --threads 2 --worker-class gthread --timeout 30 --max-requests 1000 --max-requests-jitter 100 --bind 0.0.0.0:8000
```

| Réglage | Conseil |
| --- | --- |
| `--workers` | Environ **(2 × cœurs) + 1** pour des charges mixtes (à ajuster selon la mémoire disponible) |
| `--threads` | Quelques threads (`gthread`) pour les E/S |
| `--max-requests` (+ `jitter`) | Recycle les processus (limite les fuites mémoire) ; le *jitter* évite que tous redémarrent ensemble |
| `--timeout` | Bas : un worker bloqué est tué et remplacé |
| ASGI | `uvicorn` / `granian` pour l'asynchrone |

Un **worker** est un processus Python indépendant : il consomme de la mémoire (donc `workers × mémoire par worker` doit tenir dans la machine) et utilise un cœur à la fois (à cause du GIL). Les **threads** permettent d'avancer sur d'autres requêtes pendant qu'une attend la base ou le réseau. Chaque worker ouvre ses connexions à la base : **dimensionnez le total des connexions** (`workers × threads`) par rapport aux limites de PostgreSQL.

## Performances côté réseau et navigateur

- **GZip / Brotli** (au niveau Nginx / CDN), `ConditionalGetMiddleware`, en-têtes `Cache-Control` sur les statiques hachés.
- Images optimisées (**WebP/AVIF**, tailles multiples avec `sorl-thumbnail` / `easy-thumbnails` / `django-imagekit`), chargement paresseux (`loading="lazy"`).
- HTTP/2 ou 3, CDN pour statiques et médias.
- Côté navigateur, souvent plus déterminant que le serveur : poids des images, JavaScript bloquant, polices. Mesurez avec Lighthouse / les **Core Web Vitals**.

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| Optimiser sans mesurer | Profil avant/après, p95 |
| Cache qui masque un N+1 | Corriger la requête d'abord, cacher ensuite |
| Trop de workers (mémoire / connexions SQL saturées) | Dimensionner selon RAM et limites de la base |
| `OFFSET` immense | Pagination par curseur |
| Tests de charge sur une base vide | Jeu de données réaliste |

## À retenir

- **Mesurer d'abord** ; le gain principal vient presque toujours de la **base de données** (N+1, index, agrégats).
- Puis cache, tâches déportées, statiques/CDN, pool de connexions et dimensionnement des workers.
- Suivez la **latence p95**, pas seulement la moyenne.

---

# Déploiement

## Objectifs d'apprentissage

Schematiser une architecture de production ; appliquer la liste de contrôle de mise en ligne ; conteneuriser avec Docker (multi-étapes, `uv`) et orchestrer avec Compose ; configurer un proxy inverse (Nginx/Caddy) ; mettre en place santé et supervision ; réaliser des migrations **sans interruption** ; choisir une plateforme ; construire un pipeline CI/CD.

## Vue d'ensemble

```text
Internet ─> Proxy / CDN (Nginx, Caddy, Cloudflare)
              ├─> Statiques (WhiteNoise / Nginx / CDN)
              └─> Gunicorn / Uvicorn (Django) ──> PostgreSQL · Redis
                                                  └─> Workers (Celery / Tasks) · Beat
```

| Élément | Rôle |
| --- | --- |
| **Proxy inverse** | Termine HTTPS, sert les statiques, protège, relaie vers l'application |
| **Serveur d'application** | Exécute Django (Gunicorn en WSGI ; Uvicorn/Daphne/Granian en ASGI) |
| **Base de données** | PostgreSQL (jamais exposée publiquement) |
| **Redis** | Cache, sessions, courtier de tâches, couche Channels |
| **Workers + planificateur** | Tâches en arrière-plan (une seule instance de `beat`) |

## Liste de contrôle

- [ ] `DEBUG = False`, `SECRET_KEY` et secrets en **variables d'environnement**
- [ ] `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, HTTPS, HSTS (voir section « Sécurité »)
- [ ] **PostgreSQL** (pas SQLite), sauvegardes automatiques **testées**
- [ ] `collectstatic` exécuté, statiques servis efficacement
- [ ] **Migrations** appliquées (étape de déploiement dédiée)
- [ ] Journaux vers la sortie standard, **Sentry** pour les erreurs
- [ ] Serveur d'application (Gunicorn / Uvicorn), **proxy inverse**, **workers** et planificateur
- [ ] **Surveillance** (santé, métriques, alertes), `check --deploy` au vert

## Docker et Compose

> **Définition — conteneur.** Processus isolé embarquant l'application **et** ses dépendances : le même **image** tourne à l'identique sur votre poste, en CI et en production. Un **Dockerfile** décrit comment construire l'image ; **Docker Compose** orchestre plusieurs conteneurs (web, base, Redis, workers).

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3.13-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /app

FROM base AS deps
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev --no-install-project

FROM base AS final
RUN useradd --create-home --uid 1000 app
COPY --from=deps /app/.venv /app/.venv
COPY . .
ENV PATH="/app/.venv/bin:$PATH" DJANGO_SETTINGS_MODULE=config.settings.prod
RUN SECRET_KEY=build-only python manage.py collectstatic --noinput
USER app
EXPOSE 8000
HEALTHCHECK --interval=30s CMD python -c "import urllib.request as u; u.urlopen('http://localhost:8000/sante/')"
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "4", "--access-logfile", "-"]
```

**Pourquoi ce Dockerfile ?**

- **Multi-étapes** (`AS base`, `AS deps`, `AS final`) : l'étape des dépendances est **mise en cache** tant que `pyproject.toml` / `uv.lock` ne changent pas → constructions rapides ; l'image finale ne contient que le nécessaire.
- `uv sync --frozen --no-dev` : installe **exactement** les versions verrouillées, sans outils de développement.
- **Utilisateur non root** (`USER app`) : si l'application est compromise, l'attaquant n'a pas les pleins pouvoirs dans le conteneur.
- `collectstatic` à la **construction** avec une `SECRET_KEY` factice (Django exige un réglage valide pour démarrer, mais cette valeur n'est pas conservée dans l'image déployée).
- `HEALTHCHECK` : l'orchestrateur sait quand le conteneur est réellement opérationnel (vue `/sante/`, 28.5).

```yaml
# compose.yaml (développement / petite production)
services:
  web:
    build: .
    env_file: .env
    ports: ["8000:8000"]
    depends_on: { db: { condition: service_healthy }, redis: { condition: service_started } }
  worker:
    build: .
    command: celery -A config worker -l info
    env_file: .env
    depends_on: [db, redis]
  beat:
    build: .
    command: celery -A config beat -l info
    env_file: .env
    depends_on: [db, redis]
  db:
    image: postgres:17
    environment: { POSTGRES_DB: monsite, POSTGRES_USER: monsite, POSTGRES_PASSWORD: "${DB_PASSWORD}" }
    volumes: [pgdata:/var/lib/postgresql/data]
    healthcheck: { test: ["CMD-SHELL", "pg_isready -U monsite"], interval: 5s, retries: 10 }
  redis:
    image: redis:7-alpine
volumes:
  pgdata:
```

> Exécutez les **migrations** dans une **étape de déploiement** (`python manage.py migrate --noinput` en *release command* / *init container*), **pas** dans chaque instance au démarrage : sinon plusieurs instances lancent la même migration simultanément.

## Nginx (proxy inverse)

```nginx
server {
    listen 443 ssl http2;
    server_name exemple.fr;
    ssl_certificate     /etc/letsencrypt/live/exemple.fr/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/exemple.fr/privkey.pem;

    client_max_body_size 10m;

    location /static/ { alias /app/staticfiles/; expires 1y; add_header Cache-Control "public, immutable"; }
    location /media/  { alias /app/media/; }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-Proto $scheme;          # utilisé par SECURE_PROXY_SSL_HEADER
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Upgrade $http_upgrade;               # WebSockets (ASGI)
        proxy_set_header Connection "upgrade";
    }
}
```

- `X-Forwarded-Proto` informe Django que la requête d'origine était en **HTTPS** (sans cela, `SECURE_SSL_REDIRECT` provoquerait une boucle de redirections) ; ce mécanisme n'est sûr que si **seul** le proxy peut joindre l'application.
- `client_max_body_size` doit être cohérent avec vos limites de téléversement ; `expires 1y` + `immutable` conviennent aux statiques **hachés**.
- **Caddy** (HTTPS automatique, configuration minimale) : `exemple.fr { reverse_proxy 127.0.0.1:8000 }`.

## Vue de santé et supervision

```python
# apps/accueil/views.py
from django.db import connection
from django.http import JsonResponse

def sante(request):
    try:
        with connection.cursor() as c:
            c.execute("SELECT 1")
        return JsonResponse({"statut": "ok"})
    except Exception:
        return JsonResponse({"statut": "erreur"}, status=503)

# apps/accueil/urls.py : urlpatterns += [path("sante/", sante, name="sante")]
```

Outils : **`django-health-check`**, **Sentry** (`sentry-sdk[django]`), Prometheus (`django-prometheus`), OpenTelemetry, journaux JSON (`python-json-logger`, `structlog`).

```python
import sentry_sdk

sentry_sdk.init(dsn=env("SENTRY_DSN"), send_default_pii=False, traces_sample_rate=0.1, environment="production")
```

`send_default_pii=False` évite d'envoyer des données personnelles à Sentry ; `traces_sample_rate=0.1` n'échantillonne que 10 % des requêtes pour limiter le coût. Les **trois piliers de l'observabilité** : **journaux** (ce qui s'est passé), **métriques** (chiffres agrégés dans le temps), **traces** (le parcours d'une requête).

## Déploiements sans interruption

Appliquez le motif **expand / contract** (« étendre puis contracter ») : (1) **ajouter** colonnes/tables de façon **rétrocompatible** ; (2) déployer le code qui gère les **deux** schémas ; (3) **nettoyer** ensuite (supprimer l'ancien). Pendant un déploiement progressif, l'**ancienne** et la **nouvelle** version du code tournent **en même temps** sur la **même base** : le schéma doit convenir aux deux.

```python
# Exemple : ajouter un index sans verrouiller la table (PostgreSQL)
from django.contrib.postgres.operations import AddIndexConcurrently
from django.db import migrations, models

class Migration(migrations.Migration):
    atomic = False                                   # obligatoire pour les opérations « CONCURRENTLY »
    dependencies = [("blog", "0005_article_note")]
    operations = [AddIndexConcurrently("article", models.Index(fields=["statut"], name="article_statut_idx"))]
```

- **Ajouter une colonne `NOT NULL`** : (1) la créer `null=True` (ou avec `db_default`), (2) remplir par lots, (3) poser la contrainte ensuite.
- **Renommer / supprimer une colonne** : ne jamais dans le même déploiement que le code qui cesse de l'utiliser ; supprimez **après** le déploiement du code qui l'ignore.
- Évitez les migrations qui **réécrivent** ou **verrouillent** de grosses tables ; ajoutez les index avec `AddIndexConcurrently` ; utilisez des **déploiements progressifs** (*rolling*) et des **sondes de santé**.

## Plateformes d'hébergement

| Type | Exemples |
| --- | --- |
| **PaaS** (le plus simple) | Render, Railway, **Fly.io**, Heroku, Scalingo, PythonAnywhere, Platform.sh |
| **Cloud** | AWS (ECS / App Runner / Elastic Beanstalk), Google Cloud Run, Azure App Service |
| **Serveur (VPS)** | Debian + Nginx/Caddy + **systemd** (Gunicorn) ou **Docker Compose** ; **Kamal**, Coolify, Dokku (déploiement auto-hébergé) |
| **Kubernetes** | Grands déploiements : Deployment (web), Deployment (workers), CronJob, Job de migration, Ingress |

```ini
# /etc/systemd/system/monsite.service  (VPS sans Docker)
[Unit]
Description=Gunicorn - Mon site
After=network.target

[Service]
User=app
WorkingDirectory=/srv/monsite
EnvironmentFile=/srv/monsite/.env
ExecStart=/srv/monsite/.venv/bin/gunicorn config.wsgi:application --workers 4 --bind unix:/run/monsite.sock
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

**Comment choisir ?** Une équipe petite ou un MVP : un **PaaS** (zéro administration système, mise à l'échelle simple, coût plus élevé à grande échelle). Un contrôle fin et un coût maîtrisé : un **VPS** + Docker Compose / Kamal (vous gérez mises à jour système, sauvegardes, sécurité). De fortes exigences de disponibilité et d'échelle : **cloud managé** ou **Kubernetes** (puissant, mais lourd à opérer).

## Intégration et livraison continues

Pipeline typique : **lint + types + tests** → **construction de l'image** → **analyse** (`pip-audit`, Trivy) → **déploiement** (migrations, `collectstatic`, redémarrage) → **vérification de santé** → **retour arrière** automatique en cas d'échec.

- **CI** (*Continuous Integration*) : chaque modification est construite et testée automatiquement. **CD** (*Continuous Delivery / Deployment*) : la livraison en production est automatisée (ou déclenchée en un clic).
- Une image **immuable** (identifiée par le hachage du commit) est promue telle quelle de test à production : on ne reconstruit pas « pour la prod ».
- Prévoyez le **retour arrière** (redéployer l'image précédente) — et pour la base, des migrations **rétrocompatibles** (section « Déploiements sans interruption »).

## Pièges fréquents

| Piège | Remède |
| --- | --- |
| `migrate` lancé par chaque instance au démarrage | Étape de déploiement unique |
| Boucle de redirections HTTPS derrière un proxy | `SECURE_PROXY_SSL_HEADER` + `X-Forwarded-Proto` |
| Statiques manquants en production | `collectstatic` + proxy/WhiteNoise configurés |
| Sauvegardes jamais restaurées | Tester régulièrement la restauration |
| Secrets dans l'image Docker | Variables d'environnement / gestionnaire de secrets |
| Migration qui verrouille une grosse table | `AddIndexConcurrently`, découpage en étapes |

## À retenir

- Architecture : **proxy → application → PostgreSQL/Redis + workers** ; **migrations en étape dédiée**.
- **Docker multi-étapes**, utilisateur non root, secrets hors de l'image ; santé + Sentry + métriques.
- Migrations **rétrocompatibles** (expand / contract) pour déployer sans interruption.

---

# Référence : les modules Django essentiels *(ajout)*

## Objectifs d'apprentissage

Savoir **où se trouve** chaque outil de Django, ce qu'il fait et à quel moment l'utiliser. Cette section est une **carte** : chaque ligne renvoie à la section du cours qui détaille la notion. Les noms et signatures correspondent à Django 6.x (vérifiez la documentation officielle de votre version pour les détails fins).

## `django.http` *(ajout)*

| Élément | Rôle |
| --- | --- |
| `HttpRequest`, `QueryDict` | Requête et dictionnaire à valeurs multiples (`GET`, `POST`) |
| `HttpResponse`, `JsonResponse`, `StreamingHttpResponse`, `FileResponse` | Réponses |
| `HttpResponseRedirect` (302), `HttpResponsePermanentRedirect` (301), `HttpResponseNotModified` (304) | Redirections et 304 |
| `HttpResponseBadRequest` (400), `HttpResponseForbidden` (403), `HttpResponseNotFound` (404), `HttpResponseNotAllowed` (405), `HttpResponseGone` (410), `HttpResponseServerError` (500) | Réponses d'erreur |
| `Http404` | Exception → page 404 |
| `BadHeaderError` | En-tête invalide (retour à la ligne) |
| `UnreadablePostError` | Corps de requête illisible |
| `http.parse_cookie`, `http.multipartparser` | Utilitaires bas niveau |

## `django.shortcuts` *(ajout)*

`render`, `redirect`, `get_object_or_404`, `get_list_or_404`, `aget_object_or_404`, `aget_list_or_404`, `resolve_url` — voir la section « Le module `django.shortcuts` ».

## `django.urls` *(ajout)*

`path`, `re_path`, `include`, `register_converter`, `reverse`, `reverse_lazy`, `resolve`, `ResolverMatch`, `get_resolver`, `get_script_prefix`, `is_valid_path`, `translate_url`, `NoReverseMatch`, `Resolver404`, `URLPattern`, `URLResolver`.

## `django.views` *(ajout)*

| Élément | Rôle |
| --- | --- |
| `django.views.generic` : `View`, `TemplateView`, `RedirectView`, `ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`, `FormView`, vues d'archives par date | Vues génériques |
| `django.views.decorators.http/cache/csrf/vary/clickjacking/debug/gzip/common` | Décorateurs de vue |
| `django.views.defaults` | `page_not_found`, `server_error`, `permission_denied`, `bad_request` |
| `django.views.static.serve` | Fichiers (développement) |
| `django.views.i18n` | `set_language`, `JavaScriptCatalog` |
| `django.views.csrf.csrf_failure` | Page d'échec CSRF |

## `django.contrib.auth` *(ajout)*

| Élément | Rôle |
| --- | --- |
| `authenticate`, `login`, `logout`, `get_user`, `get_user_model`, `update_session_auth_hash`, `aauthenticate`, `alogin`, `alogout`, `aget_user` | Fonctions de base |
| `models` : `User`, `AbstractUser`, `AbstractBaseUser`, `PermissionsMixin`, `Group`, `Permission`, `AnonymousUser`, `UserManager` | Modèles |
| `base_user.BaseUserManager` | Gestionnaire de base pour un utilisateur sur mesure |
| `views` : `LoginView`, `LogoutView`, `PasswordChangeView`, `PasswordChangeDoneView`, `PasswordResetView`, `PasswordResetDoneView`, `PasswordResetConfirmView`, `PasswordResetCompleteView`, `redirect_to_login` | Vues prêtes à l'emploi |
| `forms` : `AuthenticationForm`, `UserCreationForm`, `UserChangeForm`, `PasswordChangeForm`, `SetPasswordForm`, `PasswordResetForm`, `AdminPasswordChangeForm` | Formulaires |
| `decorators` : `login_required`, `login_not_required`, `permission_required`, `user_passes_test` | Décorateurs |
| `mixins` : `AccessMixin`, `LoginRequiredMixin`, `PermissionRequiredMixin`, `UserPassesTestMixin` | Mixins de CBV |
| `backends` : `BaseBackend`, `ModelBackend`, `AllowAllUsersModelBackend`, `RemoteUserBackend` | Backends |
| `middleware` : `AuthenticationMiddleware`, `LoginRequiredMiddleware`, `RemoteUserMiddleware`, `PersistentRemoteUserMiddleware` | Middlewares |
| `hashers` : `make_password`, `check_password`, `is_password_usable`, `identify_hasher`, classes de hacheurs | Mots de passe |
| `password_validation` : `validate_password`, `password_validators_help_texts`, validateurs | Qualité des mots de passe |
| `tokens` : `PasswordResetTokenGenerator`, `default_token_generator` | Jetons à durée limitée |
| `signals` : `user_logged_in`, `user_logged_out`, `user_login_failed` | Signaux |
| `context_processors.auth` | Variables `user` et `perms` dans les templates |

## `django.forms` *(ajout)*

`Form`, `ModelForm`, `BaseForm`, `formset_factory`, `modelformset_factory`, `inlineformset_factory`, `BaseFormSet`, `BaseModelFormSet`, `BaseInlineFormSet` ; champs (`CharField`, `IntegerField`, `DecimalField`, `BooleanField`, `ChoiceField`, `ModelChoiceField`, `DateField`, `EmailField`, `FileField`, `ImageField`, `JSONField`…) ; widgets (`TextInput`, `Textarea`, `PasswordInput`, `HiddenInput`, `CheckboxInput`, `Select`, `SelectMultiple`, `RadioSelect`, `CheckboxSelectMultiple`, `DateInput`, `DateTimeInput`, `FileInput`, `ClearableFileInput`, `MultiWidget`, `SplitDateTimeWidget`) ; `ValidationError` (réexporté depuis `django.core.exceptions`) ; `BoundField`, `renderers`.

## `django.db` et `django.db.models` *(ajout)*

| Élément | Rôle |
| --- | --- |
| `models.Model`, champs, `ForeignKey`, `OneToOneField`, `ManyToManyField`, `GenericForeignKey` (`contenttypes`) | Définition des modèles |
| `models.Manager`, `QuerySet`, `Q`, `F`, `Value`, `Case`/`When`, `Subquery`, `OuterRef`, `Exists`, `Window` | Requêtes |
| `models.Count`, `Sum`, `Avg`, `Min`, `Max`, `StdDev`, `Variance` | Agrégations |
| `models.functions` : `Lower`, `Upper`, `Coalesce`, `Concat`, `Length`, `Now`, `TruncDate`, `ExtractYear`… | Fonctions SQL |
| `models.Index`, `UniqueConstraint`, `CheckConstraint`, `Deferrable` | Index et contraintes |
| `models.signals` : `pre_save`, `post_save`, `pre_delete`, `post_delete`, `m2m_changed`, `class_prepared` | Signaux de modèle |
| `models.deletion` : `CASCADE`, `PROTECT`, `RESTRICT`, `SET_NULL`, `SET_DEFAULT`, `SET(...)`, `DO_NOTHING` | Comportements de suppression |
| `db.transaction` : `atomic`, `on_commit`, `set_autocommit`, `savepoint` | Transactions |
| `db.connection`, `db.connections`, `connection.cursor()` | Connexion et SQL brut |
| `db.migrations` : `Migration`, `operations.RunPython`, `RunSQL`, `AddField`, `AlterField`, `AddIndex`… | Migrations |
| `db.utils` : `IntegrityError`, `OperationalError`, `DatabaseError`, `ProgrammingError` | Erreurs de base |

## `django.template` et `django.template.loader` *(ajout)*

`Template`, `Context`, `RequestContext`, `Engine`, `engines`, `Library` (balises/filtres personnalisés : `@register.simple_tag`, `@register.inclusion_tag`, `@register.filter`), `TemplateDoesNotExist`, `TemplateSyntaxError`, `loader.get_template`, `select_template`, `render_to_string`, `response.TemplateResponse`, `SimpleTemplateResponse`, `defaultfilters`, `defaulttags`, `context_processors`.

## `django.core` *(ajout)*

| Sous-module | Contenu |
| --- | --- |
| `core.exceptions` | `ImproperlyConfigured`, `ObjectDoesNotExist`, `MultipleObjectsReturned`, `ValidationError`, `PermissionDenied`, `SuspiciousOperation` (+ sous-classes), `BadRequest`, `FieldError`, `MiddlewareNotUsed`, `DisallowedHost`, `RequestDataTooBig` |
| `core.mail` | `send_mail`, `send_mass_mail`, `mail_admins`, `mail_managers`, `EmailMessage`, `EmailMultiAlternatives`, `get_connection` |
| `core.paginator` | `Paginator`, `Page`, `EmptyPage`, `PageNotAnInteger` |
| `core.signing` | `dumps`, `loads`, `Signer`, `TimestampSigner`, `BadSignature`, `SignatureExpired` |
| `core.validators` | `RegexValidator`, `EmailValidator`, `URLValidator`, `MinValueValidator`, `MaxValueValidator`, `MinLengthValidator`, `MaxLengthValidator`, `FileExtensionValidator`, `validate_slug`, `validate_email`, `validate_ipv4_address`, `ProhibitNullCharactersValidator` |
| `core.cache` | `cache`, `caches`, méthodes `get`, `set`, `add`, `get_or_set`, `delete`, `incr`, `get_many`, `set_many`, `touch`, `clear` |
| `core.files` | `File`, `ContentFile`, `storage` (`default_storage`, `FileSystemStorage`, `Storage`), `uploadedfile.UploadedFile`, `uploadhandler` |
| `core.management` | `BaseCommand`, `call_command`, `CommandError` (commandes personnalisées) |
| `core.serializers` | `serialize`, `deserialize` (JSON, XML, YAML) |
| `core.checks` | Cadre de vérification (`register`, `Error`, `Warning`) |
| `core.handlers` | `wsgi.WSGIHandler`, `asgi.ASGIHandler` ; `core.wsgi.get_wsgi_application`, `core.asgi.get_asgi_application` |
| `core.management.utils` | `get_random_secret_key` |

## `django.utils` *(ajout)*

| Module | Éléments utiles |
| --- | --- |
| `utils.html` | `escape`, `conditional_escape`, `format_html`, `format_html_join`, `strip_tags`, `json_script` |
| `utils.safestring` | `mark_safe`, `SafeString` |
| `utils.http` | `urlencode`, `url_has_allowed_host_and_scheme`, `urlsafe_base64_encode`, `urlsafe_base64_decode` |
| `utils.encoding` | `force_bytes`, `force_str`, `smart_str` |
| `utils.text` | `slugify`, `capfirst`, `get_valid_filename`, `Truncator`, `normalize_newlines` |
| `utils.timezone` | `now`, `localtime`, `make_aware`, `is_aware`, `activate`, `override` |
| `utils.translation` | `gettext`, `gettext_lazy`, `ngettext`, `pgettext`, `activate`, `override`, `get_language` |
| `utils.functional` | `cached_property`, `lazy`, `SimpleLazyObject` |
| `utils.crypto` | `get_random_string`, `constant_time_compare`, `salted_hmac` |
| `utils.deprecation` | `MiddlewareMixin` |
| `utils.decorators` | `method_decorator`, `decorator_from_middleware` |
| `utils.cache` | `patch_vary_headers`, `patch_cache_control`, `add_never_cache_headers` |
| `utils.dateparse` | `parse_date`, `parse_datetime`, `parse_duration` |

## `django.conf`, `django.middleware`, `django.test`, `django.contrib` *(ajout)*

| Module | Contenu |
| --- | --- |
| `django.conf.settings` | Accès aux réglages (`from django.conf import settings`) ; `django.conf.global_settings` (valeurs par défaut) ; `django.conf.urls.static.static` |
| `django.middleware` | `security`, `common`, `csrf`, `clickjacking`, `gzip`, `http`, `locale`, `cache`, `csp` |
| `django.test` | `TestCase`, `SimpleTestCase`, `TransactionTestCase`, `LiveServerTestCase`, `Client`, `AsyncClient`, `RequestFactory`, `override_settings`, `modify_settings`, `tag`, `skipUnlessDBFeature`, `TestCase.captureOnCommitCallbacks` |
| `django.contrib.admin` | `ModelAdmin`, `site`, `register`, `TabularInline`, `StackedInline`, `ListFilter`, `action` |
| `django.contrib.contenttypes` | `ContentType`, `GenericForeignKey`, `GenericRelation` |
| `django.contrib.sessions` | `models.Session`, `backends.*`, `middleware.SessionMiddleware` |
| `django.contrib.messages` | `add_message`, `success`, `info`, `warning`, `error`, `get_messages` |
| `django.contrib.staticfiles` | `finders`, `storage.StaticFilesStorage`, `ManifestStaticFilesStorage`, commande `collectstatic` |
| `django.contrib.sites`, `sitemaps`, `syndication`, `humanize`, `postgres`, `gis`, `flatpages`, `redirects` | Modules contrib facultatifs |

## À retenir

- Les imports se rangent par **domaine** : requête/réponse (`django.http`), routage (`django.urls`), vues (`django.views`, `django.shortcuts`), accès (`django.contrib.auth`), données (`django.db`), présentation (`django.template`, `django.forms`), services transverses (`django.core`, `django.utils`).
- En cas de doute sur une signature ou une nouveauté, la **documentation officielle de la version installée** (`docs.djangoproject.com/en/<version>/`) fait foi ; ne présentez pas comme « native » une fonction qui vient d'un paquet tiers (`django-ratelimit`, `django-axes`, `django-htmx`, `django-guardian`…).

---

# Écosystème : paquets essentiels

*(Section ajoutée : les paquets utiles avec Django, y compris ceux qui manquaient au guide d'origine.)*

## Objectifs d'apprentissage

Savoir **quel paquet** répond à quel besoin ; composer un `pyproject.toml` de départ cohérent ; **évaluer** la qualité et le risque d'une dépendance avant de l'adopter ; reconnaître les cas où **ne pas** ajouter de paquet.

## Pourquoi un écosystème ?

Django est « tout inclus » mais volontairement **extensible** : des milliers de paquets tiers (*apps réutilisables*) ajoutent des fonctions prêtes à l'emploi. Ils s'installent avec `uv add` / `pip install`, s'enregistrent dans `INSTALLED_APPS` (et parfois `MIDDLEWARE`, `urls.py`), et s'intègrent grâce à l'architecture MTV et aux signaux. Le répertoire de référence est **Django Packages** (djangopackages.org).

## Carte des paquets par besoin

| Besoin | Paquets recommandés |
| --- | --- |
| **API REST** | `djangorestframework`, `django-filter`, `drf-spectacular`, `django-cors-headers`, **Django Ninja** |
| **JWT / jetons** | **`djangorestframework-simplejwt`**, `dj-rest-auth`, `django-rest-knox`, `django-ninja-jwt`, `PyJWT` |
| **Authentification avancée** | **`django-allauth`**, `django-oauth-toolkit`, `social-auth-app-django`, `django-otp`, `django-two-factor-auth` |
| **Permissions** | `django-guardian` (objets), `django-rules` |
| **Sécurité** | `django-axes`, `django-ratelimit`, `django-csp` (avant 6.0), `django-defender`, `pip-audit`, `bandit` |
| **GraphQL** | `strawberry-graphql-django`, `graphene-django`, `ariadne` |
| **Tâches asynchrones** | **Celery** (+ `django-celery-beat`, `django-celery-results`, Flower), Django Tasks (6.0), `huey`, `dramatiq`, `django-rq`, `procrastinate` |
| **Temps réel** | `channels`, `channels-redis`, `daphne` |
| **Serveurs** | `gunicorn`, `uvicorn`, `granian`, `hypercorn` |
| **Cache / files** | `redis`, `django-redis`, `django-cacheops` |
| **Configuration** | `django-environ`, `python-decouple`, `dj-database-url`, `pydantic-settings` |
| **Statiques / médias** | `whitenoise`, `django-storages` + `boto3`, `django-compressor`, `django-vite`, `sorl-thumbnail` / `django-imagekit` |
| **Admin** | `django-unfold`, `django-jazzmin`, `django-import-export`, `django-simple-history`, `django-reversion`, `django-admin-sortable2` |
| **Éditeur riche** | `django-ckeditor-5`, `django-tinymce`, `django-prose` |
| **Formulaires** | `django-crispy-forms`, `django-widget-tweaks`, `django-formtools`, `django-select2`, `django-autocomplete-light` |
| **Frontend** | `django-htmx`, `django-cotton`, `django-components`, `django-tailwind-cli`, `inertia-django`, `django-template-partials` (avant 6.0) |
| **Modèles utiles** | `django-model-utils`, `django-extensions`, `django-taggit`, `django-mptt` / `django-treebeard` (arbres), `django-polymorphic`, `django-money`, `django-phonenumber-field`, `django-countries`, `django-fsm` (machines d'états), `django-softdelete` |
| **Recherche** | `django-haystack`, `django-elasticsearch-dsl`, clients Meilisearch / Typesense, `pgvector` (`pgvector-python`) pour les embeddings |
| **E-mail** | `django-anymail` (Mailgun, SES, Brevo…), `django-mailer` |
| **Internationalisation** | `django-modeltranslation`, `django-parler`, `django-rosetta` |
| **CMS / e-commerce** | **Wagtail** (CMS), `django-cms`, **Saleor**, `django-oscar`, `Mezzanine` |
| **Géospatial** | `django.contrib.gis` + PostGIS, `django-leaflet` |
| **SEO / sitemaps** | `django.contrib.sitemaps`, `django-meta` |
| **Surveillance** | `sentry-sdk`, `django-prometheus`, `django-health-check`, `opentelemetry-instrumentation-django` |
| **Débogage / profilage** | `django-debug-toolbar`, `django-silk`, `django-querycount`, `django-extensions` |
| **Tests** | `pytest-django`, `factory-boy`, `model-bakery`, `faker`, `freezegun`, `respx`, `pytest-xdist`, `pytest-playwright`, `coverage` |
| **Qualité / outillage** | `ruff`, `mypy` + **`django-stubs`**, `djangorestframework-stubs`, `djlint`, `django-upgrade`, `pre-commit` |
| **Gabarits de projet** | `cookiecutter-django` |

**Quelques notions à retenir sur ces familles :**

- **`django.contrib`** : Django embarque lui-même des apps optionnelles (`admin`, `auth`, `sessions`, `messages`, `staticfiles`, `sitemaps`, `postgres`, `gis`, `humanize`…) qui s'activent dans `INSTALLED_APPS`.
- **Machines d'états** (`django-fsm`) : modéliser un cycle de vie (commande : `brouillon → payée → expédiée`) avec des transitions explicites et validées plutôt qu'un champ texte modifié à volonté.
- **Suppression logique** (*soft delete*) : marquer une ligne comme supprimée au lieu de l'effacer (audit, restauration) ; attention aux requêtes qui doivent toutes filtrer les lignes « supprimées ».
- **Embeddings / `pgvector`** : stocker des vecteurs (recherche sémantique, IA) directement dans PostgreSQL.
- **CMS** : **Wagtail** est le CMS Django de référence (pages structurées, éditeur, workflows) ; à considérer avant de réinventer un système de contenu.

## Exemple de `pyproject.toml` de départ

```toml
[project]
name = "monsite"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "django>=6.1,<6.2",
    "psycopg[binary,pool]>=3.2",
    "django-environ",
    "whitenoise",
    "gunicorn",
    "djangorestframework",
    "djangorestframework-simplejwt",
    "drf-spectacular",
    "django-filter",
    "django-cors-headers",
    "django-htmx",
    "django-allauth",
    "celery[redis]",
    "django-celery-beat",
    "django-storages[s3]",
    "sentry-sdk[django]",
    "argon2-cffi",
    "pillow",
]

[dependency-groups]
dev = [
    "django-stubs[compatible-mypy]", "djangorestframework-stubs", "mypy",
    "ruff", "djlint", "pre-commit", "django-upgrade",
    "pytest", "pytest-django", "pytest-cov", "pytest-xdist", "factory-boy", "pytest-factoryboy", "freezegun", "respx",
    "django-debug-toolbar", "django-extensions", "ipython", "pip-audit",
]
```

- `dependencies` : nécessaires **en production** ; `dev` : outils de développement et de test (non installés dans l'image de production avec `--no-dev`).
- `"django>=6.1,<6.2"` : accepte les correctifs `6.1.x` mais **pas** la version suivante (montée de version volontaire, section « Mettre à jour Django »).
- Ne gardez que ce dont **vous avez besoin** : chaque paquet ajoute de la maintenance, de la surface d'attaque et des incompatibilités futures.

## Choisir un paquet tiers

| Critère | À vérifier |
| --- | --- |
| **Compatibilité** | Versions de **Django** et **Python** supportées (classifiers PyPI, notes de version) |
| **Maintenance** | Dernière publication, issues ouvertes, nombre de mainteneurs |
| **Popularité** | Étoiles, téléchargements, **Django Packages** (djangopackages.org) |
| **Sécurité** | Historique de vulnérabilités, `pip-audit` |
| **Besoin réel** | Parfois quelques lignes de Django suffisent |

> Un paquet **abandonné** (ex. `django-ckeditor` v4, anciennes versions de `django-grappelli`…) est une **dette** : vérifiez avant d'adopter, et prévoyez une sortie si le projet s'arrête.

**Hygiène de la chaîne d'approvisionnement** (*supply chain*) : vérifiez l'orthographe du nom (attaques par *typosquatting* : un paquet au nom proche d'un paquet connu), verrouillez les versions (`uv.lock`), relisez les nouvelles dépendances et les mises à jour majeures, auditez régulièrement (`pip-audit`, Dependabot/Renovate).

## À retenir

- Un paquet répond à presque chaque besoin courant ; consultez **Django Packages** avant de coder.
- Évaluez : compatibilité, maintenance, sécurité, besoin réel. Évitez les paquets abandonnés.
- Verrouillez et auditez vos dépendances.

---

# Nouveautés par version, bonnes pratiques et ressources

## Objectifs d'apprentissage

Situer les apports de chaque version de Django (4.2 → 6.1) ; **mettre à jour** un projet méthodiquement ; synthétiser les bonnes pratiques et les erreurs classiques ; savoir où continuer à apprendre.

## Nouveautés notables (4.2 → 6.1)

| Version | Points marquants |
| --- | --- |
| **4.2 LTS** | Réglage `STORAGES`, `psycopg` 3, commentaires de colonnes, backend de cache Redis intégré (4.0) |
| **5.0** | **`db_default`**, **`GeneratedField`**, rendu des formulaires en `div` et `as_field_group`, **facettes** de l'admin, choix par mapping, `USE_TZ = True` par défaut, `ZoneInfo` |
| **5.1** | **`LoginRequiredMiddleware`**, balise **`{% querystring %}`**, **pool de connexions** PostgreSQL, `CheckConstraint(condition=…)`, suppression de `DEFAULT_FILE_STORAGE` / `index_together` |
| **5.2 LTS** | **Clés primaires composites** (`CompositePrimaryKey`), `shell` qui importe automatiquement les modèles, améliorations de l'admin et de l'ORM |
| **6.0** | **Framework de tâches** (`django.tasks`), **CSP intégrée**, **partiels de template** (`{% partialdef %}`), `BigAutoField` par défaut, Python 3.12+ |
| **6.1** | **Modes de chargement** (`fetch_mode`), `on_delete` **au niveau base** (`DB_CASCADE`…), réglage **`MAILERS`**, fonctions `UUID4` / `UUID7`, `JSONNull`, agrégats de bits |
| **6.2 LTS** *(prévue avril 2027)* | Prochaine version à support long terme |

**Lecture pédagogique :** ces apports se rattachent aux sections du cours.

| Thème | Où le retrouver |
| --- | --- |
| Stockage (`STORAGES`), `db_default`, `GeneratedField`, clés composites, `on_delete` en base | Sections « Templates, fichiers statiques, médias, stockage », « Modèles » |
| `LoginRequiredMiddleware`, `fetch_mode` | Sections « Contrôle d'accès », « Relations et jointures : éviter le problème N+1 » |
| `{% querystring %}`, `partialdef`, rendu `div` / `as_field_group` | Sections « Templates », « Formulaires » |
| Pool de connexions, UUID7 | Sections « Base de données », « Clés primaires », « Performances » |
| Framework de tâches, CSP | Sections « Framework de tâches intégré », « Content Security Policy » |
| `MAILERS` | Section « Cache, e-mail, journalisation » |

> Pour le détail exact (et les suppressions de fonctionnalités dépréciées), lisez les **notes de version** : [docs.djangoproject.com/en/6.1/releases/](https://docs.djangoproject.com/en/6.1/releases/). Les fonctionnalités les plus récentes (6.0, 6.1) sont à vérifier particulièrement avant un usage en production.

## Mettre à jour Django *(ajout)*

1. **Passez de LTS en LTS** ou version par version (ne sautez pas plusieurs versions d'un coup).
2. Lisez les **notes de version** et la section « *Features deprecated* ».
3. Lancez les tests avec les avertissements visibles ou transformés en erreurs :

   ```bash
   python -Wa manage.py test           # affiche les DeprecationWarning
   pytest -W error::DeprecationWarning
   ```
4. **`django-upgrade`** réécrit automatiquement le code : `django-upgrade --target-version 6.1 $(git ls-files '*.py')`.
5. Vérifiez la **compatibilité des paquets tiers** et la **version de Python**.
6. Testez, déployez en **préproduction**, surveillez.

**Pourquoi cette méthode ?** Grâce à la politique de dépréciation (section « Versions, cycle de publication et support »), un projet **sans avertissement** sur la version N passe sur N+1 : traiter les avertissements **au fil de l'eau** transforme les montées de version en opérations de routine. Le pire scénario est le projet figé sur une version en fin de support, qui doit sauter plusieurs versions d'un coup sous la pression d'une faille de sécurité.

Exemples de suppressions courantes lors des migrations récentes : `DEFAULT_FILE_STORAGE` / `STATICFILES_STORAGE` → `STORAGES` ; `USE_L10N` et **pytz** → `zoneinfo` ; `CheckConstraint(check=…)` → `condition=` ; `index_together` → `indexes` ; `EMAIL_*` → `MAILERS` (avant Django 7.0).

## Bonnes pratiques générales

| Domaine | Pratique |
| --- | --- |
| **Structure** | Apps petites et cohérentes, réglages séparés (`base`/`dev`/`prod`/`test`), **modèle utilisateur personnalisé dès le départ** |
| **Modèles** | Contraintes en base, index adaptés, `select_related`/`prefetch_related`, **logique métier** dans des services / QuerySets |
| **Vues** | Minces ; CBV génériques pour le CRUD, FBV pour le particulier |
| **Sécurité** | `check --deploy`, HTTPS/HSTS, CSP, secrets hors du dépôt, mises à jour de sécurité immédiates |
| **API** | DRF ou Ninja, versionnement, pagination, limitation de débit, **JWT court + rafraîchissement** ou sessions |
| **Asynchrone** | Tâches lentes en arrière-plan, `transaction.on_commit`, tâches **idempotentes** |
| **Tests** | `pytest-django` + factories, `assertNumQueries`, CI avec `makemigrations --check` |
| **Qualité** | `ruff`, `mypy` + `django-stubs`, `djlint`, `pre-commit` |
| **Déploiement** | Docker, Gunicorn/Uvicorn, PostgreSQL, Redis, WhiteNoise/CDN, Sentry, sauvegardes testées |
| **Mises à jour** | Rester sur une version **supportée** ; migrer de LTS en LTS |

## Les erreurs classiques

- `DEBUG = True` en production · secrets dans Git · `ALLOWED_HOSTS = ["*"]`.
- **N+1** non détecté · absence d'index · `len(qs)` au lieu de `qs.count()`.
- `fields = "__all__"` · pas de contrôle de propriété (**IDOR**) · logique dans les templates.
- Modèle utilisateur par défaut puis changement tardif · migrations modifiées après déploiement.
- Tâche Celery lancée **avant** la validation de la transaction · objets passés aux tâches au lieu d'identifiants.
- Bloquer la boucle asynchrone avec du code synchrone · CORS ouvert à tous.

## Ressources

- **Documentation officielle** : <https://docs.djangoproject.com/fr/>
- **Tutoriel officiel** (sondages) : <https://docs.djangoproject.com/fr/6.1/intro/tutorial01/>
- **Notes de version** : <https://docs.djangoproject.com/en/6.1/releases/>
- **Django Packages** : <https://djangopackages.org> · **PyPI** : <https://pypi.org>
- **Classy Class-Based Views** : <https://ccbv.co.uk> · **Classy DRF** : <https://www.cdrf.co>
- **DRF** : <https://www.django-rest-framework.org> · **Django Ninja** : <https://django-ninja.dev> · **Celery** : <https://docs.celeryq.dev>
- **Sécurité Django** : <https://docs.djangoproject.com/fr/6.1/topics/security/> · **OWASP** : <https://owasp.org>
- *Two Scoops of Django* (Greenfeld & Roy), *Django for Professionals / APIs* (William S. Vincent), blog d'**Adam Johnson**, blog de **Simon Willison**, **Django News** (newsletter).

## Parcours d'apprentissage suggéré

| Étape | Sections | Objectif |
| --- | --- | --- |
| **1. Bases** | 1 à 7 | Créer un site de pages dynamiques (URLs, vues, templates) |
| **2. Données** | 8 à 11 | Modèles, ORM, admin, formulaires : un blog complet avec CRUD |
| **3. Comptes et services** | 12 à 18 | Authentification, cache, fichiers, middleware, signaux, i18n, commandes |
| **4. API et temps réel** | 19 à 24 | API sécurisée, tâches, asynchrone, interface moderne |
| **5. Production** | 25 à 30 | Tests, sécurité, performances, déploiement, maintenance |

**Projet de synthèse proposé.** Construisez une mini-boutique : catalogue (modèles + admin), panier (sessions), commande atomique (transactions + `select_for_update`), paiement simulé (webhook signé), e-mails de confirmation (tâche), API de consultation (DRF + JWT), interface avec HTMX, tests et CI, conteneurisation et déploiement. C'est l'ensemble du cours mis en pratique.

## Glossaire récapitulatif

| Terme | Définition courte |
| --- | --- |
| **ASGI / WSGI** | Interfaces serveur–framework (asynchrone / synchrone) |
| **Application (app)** | Module Django à responsabilité unique, enregistré dans `INSTALLED_APPS` |
| **CBV / FBV** | Vue basée sur une classe / sur une fonction |
| **Context processor** | Fonction qui ajoute des variables à tous les templates |
| **CORS** | Mécanisme du navigateur contrôlant les requêtes inter-origines |
| **CSP** | Politique limitant les sources de contenu autorisées (anti-XSS) |
| **CSRF** | Requête modifiante forgée depuis un autre site ; parade : jeton |
| **DRY** | Ne pas se répéter : une seule source de vérité |
| **Fixture / factory** | Données de test sérialisées / fabriquées par code |
| **Idempotence** | Rejouer une opération ne change pas le résultat final |
| **IDOR** | Accès à l'objet d'un autre par simple changement d'identifiant |
| **JWT** | Jeton signé, autoporteur, encodé (non chiffré) |
| **Manager / QuerySet** | Interface de requête d'un modèle / requête paresseuse et chaînable |
| **Middleware** | Couche qui enveloppe le traitement de chaque requête |
| **Migration** | Fichier versionné décrivant une évolution du schéma |
| **MTV** | Modèle–Template–Vue : le motif architectural de Django |
| **N+1** | 1 requête + N requêtes pour charger des relations |
| **ORM** | Correspondance classes ↔ tables, objets ↔ lignes |
| **PRG** | Post/Redirect/Get : rediriger après un POST réussi |
| **Signal** | Notification découplée entre composants (motif observateur) |
| **SSRF** | Faire appeler une adresse interne par le serveur |
| **Transaction** | Groupe d'opérations atomique (tout ou rien) |
| **URLconf** | Table d'association URL → vue |
| **Worker** | Processus qui exécute des tâches en arrière-plan (ou des requêtes) |
| **XSS** | Injection de script exécuté dans le navigateur de la victime |

## À retenir

- Restez sur une version **supportée** ; traitez les dépréciations **au fil de l'eau** ; passez de LTS en LTS.
- Les bonnes pratiques se résument en : **structure claire, base optimisée, sécurité par défaut, tests et CI, déploiement reproductible**.
- La documentation officielle et les notes de version restent votre référence finale.

---

*Fin du cours. Bon développement avec Django !*
