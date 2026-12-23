# Code Learning

> Des cours de programmation **en français**, des blocs de code **exécutables dans le navigateur** et des **éditeurs en ligne HTML / CSS / JS, Python et HTML / CSS / TypeScript**, dans une seule application Django.

[![CI](https://github.com/styjii/code-learning/actions/workflows/ci.yml/badge.svg)](https://github.com/styjii/code-learning/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12%2B-3776ab?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.1%2B-092e20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20framework-3.15%2B-a30000)
![Monaco](https://img.shields.io/badge/Monaco%20Editor-0.47-0078d4)
![Pyodide](https://img.shields.io/badge/Pyodide-Python%203.14-ffd43b)
![Licence](https://img.shields.io/badge/licence-propri%C3%A9taire-lightgrey)

![Aperçu de l'éditeur de code](static/images/editor.png)

## Sommaire

- [Fonctionnalités](#fonctionnalités)
- [Cours disponibles](#cours-disponibles)
- [Stack technique](#stack-technique)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Les éditeurs en ligne](#les-éditeurs-en-ligne)
- [Raccourcis clavier](#raccourcis-clavier)
- [Architecture](#architecture)
- [Ajouter ou modifier un cours](#ajouter-ou-modifier-un-cours)
- [Code exécutable dans les cours](#code-exécutable-dans-les-cours)
- [Configuration (`.env`)](#configuration-env)
- [Sécurité](#sécurité)
- [Déploiement en production](#déploiement-en-production)
- [Tests](#tests)
- [Intégration continue](#intégration-continue)
- [Contribuer](#contribuer)
- [Dépannage](#dépannage)
- [Licence et auteur](#licence-et-auteur)

## Fonctionnalités

**Cours**
- 22 pages de cours écrites en Markdown, converties en pages web à onglets (une section = un onglet).
- Accueil avec catalogue filtrable par catégorie et par texte.
- Dans chaque cours : barre latérale des sections, plan « Sur cette page » avec suivi du défilement, boutons précédent / suivant, recherche plein texte, barre de progression de lecture, bouton « retour en haut ».
- Coloration syntaxique (Pygments), bouton **Copier** sur chaque bloc de code, ancres sur les titres.
- Thème clair / sombre, mémorisé dans le navigateur.

**Code exécutable**
- Les blocs JavaScript, TypeScript et Python ont un bouton **Exécuter** : ils deviennent un éditeur modifiable avec sa zone de résultat.
- Tout s'exécute **dans le navigateur** (Web Worker isolé pour JS, Pyodide pour Python) : aucun code utilisateur n'est exécuté sur le serveur.

**Éditeurs en ligne** (commutateur *Web | Python | TypeScript* en haut de chaque éditeur)
- **Web** (`codelab-js`, `/editor/codelab-js/`) : onglets HTML / CSS / JS propulsés par Monaco Editor (le moteur de VS Code), avec Emmet et des snippets JavaScript. Aperçu dans une iframe isolée, console intégrée, aperçu automatique avec délai réglable, option Bootstrap en un clic.
- **TypeScript** (`codelab-ts`, `/editor/codelab-ts/`) : mêmes projets, aperçu et import / export, avec onglets HTML / CSS / **TS**. Le code est vérifié et compilé dans le navigateur (compilateur de Monaco) ; les erreurs de type sont soulignées et listées dans la console. **Options du compilateur** par projet (`target`, `strict`, `noUnusedLocals`...), écrites dans le `tsconfig.json` de l'export.
- **Python** (`codelab-py`, `/editor/codelab-py/`) : plusieurs fichiers (`main.py` + modules importables), exécution dans Pyodide, `input()` interactif dans la console, bouton **Arrêter**, **détection d'erreurs, autocomplétion, infobulles et aide aux appels** comme dans l'éditeur TypeScript. Les fichiers sont enregistrés **par utilisateur**, dans des projets (menu **Fichier › Projets**).
- **Projets** `codelab-js`, `codelab-ts` et `codelab-py` enregistrés par utilisateur dans un seul modèle (`Project` : utilisateur + éditeur + nom, unique ensemble), **import / export .zip**. L'import crée un **nouveau projet** nommé d'après le fichier ; si ce nom existe déjà, la fenêtre propose d'**écraser** le projet existant, de l'**importer sous un autre nom** ou d'**annuler**.
- Préférences d'éditeur (retour à la ligne, taille de tabulation, minimap...) propres à chaque compte.

**Comptes et sécurité**
- Toute page exige une connexion (sauf connexion, inscription et mot de passe oublié). Inscription publique, fermable avec `DJANGO_REGISTRATION_OPEN=0`, et réinitialisation du mot de passe par e-mail.
- Chaque compte ne consulte, ne modifie et ne supprime que ses propres projets ; ils sont conservés d'une connexion à l'autre.
- Blocage temporaire après plusieurs échecs de connexion, protection CSRF, aperçu en bac à sable, import zip plafonné. Détails : [Sécurité](#sécurité).

## Cours disponibles

| Catégorie | Contenu |
|---|---|
| **Langages & outils** | CSS, JavaScript, TypeScript, Python, PHP, Langage C, Git, Algorithmique |
| **Frameworks** | Angular, Django, Vue.js |
| **Modules** | Modules Python (bibliothèque standard), BeautifulSoup |
| **Exercices** | JavaScript, TypeScript, C, Algorithmique |
| **Corrigés** | JavaScript, TypeScript, C, Algorithmique |
| **Projets** | JavaScript (Node.js), C |

## Stack technique

| Couche | Technologies |
|---|---|
| Backend | Python, Django 5.1+, Django REST framework |
| Contenu | Markdown, Pygments, BeautifulSoup 4, cache en base (modèle `PageContent`) |
| Données | SQLite (`db.sqlite3`) : utilisateurs, projets, préférences, contenu des cours |
| Frontend | JavaScript natif (modules ES), CSS maison avec thème clair / sombre |
| Éditeur | Monaco Editor 0.47, Emmet |
| Exécution navigateur | Web Workers, TypeScript (compilateur de Monaco), Pyodide (CPython 3.14 en WebAssembly) |
| Option de l'éditeur | Bootstrap 5.3, activable dans l'aperçu |
| Intégration continue | GitHub Actions, GitHub CLI (`gh`) |

Monaco, Pyodide et Bootstrap sont **embarqués** dans le dépôt (`static/`) : l'application ne dépend d'aucun CDN externe.

## Installation

### Prérequis

- Python 3.12 ou plus récent (testé en CI avec Python 3.12 et 3.13, Django 6.1)
- `git` et `pip`

### Étapes

```bash
# 1. Récupérer le code
git clone https://github.com/styjii/code-learning.git
cd code-learning

# 2. Environnement virtuel
python -m venv .venv
source .venv/bin/activate          # Windows (PowerShell) : .venv\Scripts\Activate.ps1

# 3. Dépendances
pip install -r requirements.txt

# 4. Configuration
cp .env.example .env               # Windows : copy .env.example .env
```

Éditez ensuite `.env` :

```ini
DJANGO_SECRET_KEY=<une clé générée, voir ci-dessous>
DJANGO_DEBUG=1                     # développement local
# DJANGO_ADMIN_URL=<valeur aléatoire>   # optionnel en développement (défaut : espace-cl-dev) ; obligatoire en production
```

Pour générer une clé secrète :

```bash
python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
```

```bash
# 5. Base de données et premier compte
python manage.py migrate
python manage.py createsuperuser

# 6. Lancer
python manage.py runserver
```

Ouvrez <http://127.0.0.1:8000/> et connectez-vous.

> **Important en local :** gardez `DJANGO_DEBUG=1`. Avec `DJANGO_DEBUG=0` (valeur du `.env.example`), la redirection HTTPS est active et `runserver` ne sert plus les fichiers statiques.

### HTTPS en développement

Les navigateurs n'appliquent certaines protections que sur une origine « fiable » : HTTPS, ou `http://localhost` / `http://127.0.0.1`. Ouvrir l'éditeur en HTTP sur une adresse du réseau local (ex. `http://192.168.x.x:8000`) affiche dans la console :

> The Cross-Origin-Opener-Policy header has been ignored, because the URL's origin was untrustworthy.

L'en-tête `Cross-Origin-Opener-Policy: same-origin` est bien envoyé par l'application, mais le navigateur l'ignore. Deux façons de l'obtenir :

**1. Rester sur `localhost`** (le plus simple) : ouvrez `http://127.0.0.1:8000/` ou `http://localhost:8000/`, jamais l'adresse IP de la machine.

**2. Servir en HTTPS** (nécessaire pour ouvrir l'éditeur depuis un autre appareil du réseau) :

```bash
# Une seule fois : certificat de développement reconnu par votre navigateur (https://github.com/FiloSottile/mkcert)
mkcert -install
mkdir -p certs
mkcert -cert-file certs/dev.pem -key-file certs/dev-key.pem localhost 127.0.0.1 ::1 <IP-DU-RÉSEAU-LOCAL>

# Dans .env : DJANGO_DEBUG=1, DJANGO_HTTPS=1 et, pour un accès distant, DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,<IP-DU-RÉSEAU-LOCAL>
python manage.py runserver_https 0.0.0.0:8443
```

Ouvrez ensuite `https://localhost:8443/`. Sur un autre appareil, installez d'abord l'autorité de `mkcert` (fichier `rootCA.pem`, dossier donné par `mkcert -CAROOT`), sinon le navigateur affichera une alerte de certificat. Le dossier `certs/` est ignoré par git : ne publiez jamais la clé privée.

`runserver_https` est réservé au développement ; en production, le TLS est géré par le proxy inverse (voir ci-dessous).

## Utilisation

1. **Comptes** :
   - `/accounts/register/` : inscription (nom d'utilisateur, e-mail, mot de passe), suivie de la connexion.
   - `/accounts/login/` : connexion. La déconnexion se fait par le bouton de l'en-tête.
   - `/accounts/password-reset/` : lien envoyé par e-mail, à usage unique, valable 60 minutes. En développement sans `DJANGO_EMAIL_HOST`, l'e-mail s'affiche dans la console. **En production, renseignez `DJANGO_EMAIL_*`**, sinon rien n'arrive. Un compte sans adresse e-mail ne peut pas l'utiliser : ajoutez-la dans l'administration.
   - Les inscriptions et les demandes de réinitialisation sont plafonnées par IP (et par adresse e-mail pour ces dernières).

   L'administration permet aussi de créer des comptes. Elle n'est **pas** sous `/admin/` : son adresse est `/<DJANGO_ADMIN_URL>/` (en développement, sans réglage : `/espace-cl-dev/`), voir [Configuration](#configuration-env).
2. **Premier lancement** : l'accueil convertit les cours un par un et affiche une barre de progression (annulable). Les pages sont ensuite servies depuis le cache.
3. **Cours** : choisissez une carte sur l'accueil, naviguez par sections, recherchez avec `/` ou `Ctrl + K`.
4. **Éditeurs** : bouton `</>` en haut d'un cours, ou directement <http://127.0.0.1:8000/editor/codelab-js/> (les anciennes adresses `/editor/`, `/editor/python/` et `/editor/typescript/` redirigent vers les nouvelles). Le commutateur **Web | Python | TypeScript** passe de l'un à l'autre (détails : [Les éditeurs en ligne](#les-éditeurs-en-ligne)).
   - **Web et TypeScript** : onglets de code, bouton **Exécuter**, bouton **Console**. Menu `⋯` : **Projets** (créer, changer, supprimer), **Import / export .zip**, **Aperçu automatique**, **Bibliothèques (CDN)** (active Bootstrap dans l'aperçu, servi depuis le projet) et, en TypeScript, **Options TypeScript**.
   - **Python** : onglets de fichiers, bouton **Exécuter** / **Arrêter**, menu `⋯` : **Projets**, **Nouveau fichier**, **Import / export .zip**, **Télécharger le fichier actif**, **Remplacer par l'exemple**.

## Les éditeurs en ligne

Les trois éditeurs partagent la même interface (Monaco, console, thème clair / sombre) mais pas le même format de projet :

| Éditeur | Langage exécuté | Où sont les fichiers ? | Export |
|---|---|---|---|
| Web (`codelab-js`) | HTML, CSS, JavaScript (aperçu en iframe isolée) | base de données, par utilisateur | `index.html`, `style.css`, `script.js` |
| TypeScript (`codelab-ts`) | HTML, CSS, TypeScript compilé en JavaScript | base de données, par utilisateur | `index.html`, `style.css`, `script.ts`, `tsconfig.json` |
| Python (`codelab-py`) | Python 3.14 (Pyodide, Web Worker) | base de données, par utilisateur (liste de fichiers par projet) | `<nom du projet>.zip` : les fichiers du projet, `main.py` en tête ; fichier par fichier |

### Éditeur Python

- `main.py` est le point d'entrée : il ne peut être ni renommé ni supprimé. Les autres fichiers `.py` sont importables (`import utils`) ; les fichiers `.txt`, `.json`, `.csv` et `.md` importés sont disponibles à côté du programme.
- `input()` est interactif : tapez directement dans la console. La zone repliable « Entrée standard » permet de préremplir une ligne par `input()`.
- **Aide à l'écriture** (comme pour JavaScript/TypeScript, que Monaco gère en natif) : erreurs soulignées pendant la frappe (syntaxe, noms non définis, imports et variables inutilisés, messages en français), **autocomplétion** (bibliothèque standard, vos propres fichiers, arguments nommés), **infobulle** au survol (signature, type, documentation) et **aide aux arguments** à l'ouverture d'une parenthèse. Elle s'appuie sur `jedi` et `pyflakes`, exécutés dans un second Pyodide (Web Worker) qui n'interfère pas avec l'exécution du programme ; l'indicateur « Analyse du code : chargement… » disparaît une fois prêt. Si elle ne démarre pas, l'éditeur et l'exécution restent utilisables.
- **Projets** : **Fichier › Projets** ouvre la même fenêtre que dans les éditeurs Web et TypeScript. Elle liste les projets, affiche le projet en cours (aussi dans la pastille de l'en-tête) et permet d'en **créer**, d'en **renommer** (crayon à côté du nom) et de **supprimer** le projet en cours (le dernier projet est conservé). Chaque projet a ses propres fichiers.
- **Enregistrement** : automatique, sur le serveur, dans le projet en cours (indicateur « Enregistré », `Ctrl + S` pour forcer). Les fichiers suivent le compte. À la première ouverture, les fichiers que l'éditeur gardait auparavant dans le navigateur deviennent le projet « Mon projet ».
- Le bouton **Arrêter** interrompt le programme ; un délai maximal de 5 minutes s'applique. Pyodide (~13 Mo) est chargé au premier lancement.
- Les préférences Monaco sont lues sur le serveur, comme pour les autres éditeurs.

### Éditeur TypeScript

- Le TypeScript est compilé **dans le navigateur** ; le JavaScript produit est envoyé à `POST /editor/preview/` avec `module=1` et s'exécute comme **module ES** (`await` au premier niveau permis, variables non globales : pour un `onclick`, écrire `window.maFonction = maFonction`).
- Menu « Options TypeScript » : `target` (ES5 à ESNext), `strict`, `noEmitOnError` (vrai : une erreur de type bloque l'exécution), `noUnusedLocals`, `noUnusedParameters`, `noImplicitReturns`, `noFallthroughCasesInSwitch`, `noUncheckedIndexedAccess`. `module: ESNext` est imposé. Le résumé des options actives s'affiche à côté du bouton **Console**.
- Les options sont enregistrées **par projet** (`Project.data["compiler_options"]` pour `codelab-ts`) et validées par liste blanche dans `editor/typescript_config.py` (clé inconnue ou valeur invalide : refus en `400`).
- Avec `target: ESNext`, les décorateurs ne sont pas transformés : utiliser `ES2022`.
- L'export ne contient pas de JavaScript : `npx tsc` produit `script.js`, que `index.html` charge en `type="module"` (à servir en HTTP, pas par `file://`). L'import relit `tsconfig.json` et ignore les clés non autorisées.

## Raccourcis clavier

| Contexte | Raccourci | Action |
|---|---|---|
| Cours | `/` ou `Ctrl/Cmd + K` | Ouvrir la recherche |
| Cours | `Échap` | Fermer la recherche |
| Bloc de code exécutable | `Ctrl + Entrée` | Relancer le code |
| Éditeurs | `Ctrl + Entrée` | Exécuter |
| Éditeur Web / TypeScript | `Ctrl + 1` / `2` / `3` | Onglet HTML / CSS / JS (ou TS) |
| Éditeur Web / TypeScript | `Maj + Alt + F` | Formater le document |
| Éditeur Web / TypeScript | `Ctrl + Maj + P` | Palette de commandes |
| Éditeur Web / TypeScript | `Ctrl + Alt + W` | Activer / désactiver le retour à la ligne |
| Éditeur Web / TypeScript | `Ctrl + Alt + L` | Activer / désactiver le défilement après la dernière ligne |
| Éditeur Python | `Ctrl + S` | Enregistrer le projet |
| Éditeur Python | `F2` / `Suppr` (onglet sélectionné) | Renommer / supprimer le fichier |

## Architecture

```text
code-learning/
├── config/        réglages Django (settings.py), routes, WSGI / ASGI
├── accounts/      connexion avec limitation des tentatives, tests d'accès
├── webapp/        accueil : catalogue des cours, préparation du contenu
├── language/      pages de cours (config.py = catalogue, topics/ = Markdown)
├── core/          conversion Markdown -> HTML à onglets
├── editor/        éditeurs Monaco (Web, Python, TypeScript), projets, aperçu, import/export zip, préférences
├── seo/           référencement : métadonnées, JSON-LD, robots.txt, sitemap.xml, en-tête noindex
├── deploy/        exemples de production : gunicorn.conf.py, nginx.conf.example
├── templates/     base.html, page d'erreur 404.html et partials partagés (thème, logo, déconnexion)
├── static/        CSS/JS communs, polices, icônes, Bootstrap, Pyodide
├── manage.py
├── requirements.txt
├── requirements-prod.txt   (+ gunicorn)
└── .env.example
```

### Arborescence des cours (`language/topics/`)

```text
language/topics/
├── css.md, javascript.md, typescript.md, python.md, php.md, git.md, algorithm.md,
│   language-c.md, language-cpp.md                     catégorie « topics »
├── frameworks/    angular, django, express, laravel, nextjs, react, vuejs
├── modules/       python, bs4, c-module, cpp-module, flask, pandas, numpy
├── database/      sqlite3, mysql, postgresql
├── system/        linux-commands, windows-commands, reseaux-informatiques, bash-scripts, zsh-scripts
├── exercises/     énoncés par langage
├── solutions/     corrigés commentés
└── projects/      projets guidés
```

Chaque dossier correspond à une catégorie de `CATEGORIES` dans `language/config.py` ; les icônes SVG associées sont dans `static/icons/`.

### Comment un cours devient une page

1. `language/config.py` est la **source unique de vérité** : il alimente les routes, l'accueil, le sélecteur de cours et la conversion.
2. À la première visite, `core/markdown_to_tabbed_html.py` convertit le `.md` en HTML structuré (un onglet par section).
3. Le résultat est stocké dans `db.sqlite3` (modèle `language.models.PageContent`), avec une **signature** (version du convertisseur + date et taille du fichier).
4. Quand un `.md` change, ou que `CONVERTER_VERSION` est incrémenté, la page est **régénérée automatiquement** à la visite suivante. Pour tout régénérer d'un coup : `python manage.py build_pages`.

### Éditeur : points d'API

| Route | Rôle |
|---|---|
| `GET/POST /editor/api/<editor>/projects/`, `GET/PUT/PATCH/DELETE /editor/api/<editor>/projects/<id>/` | projets de l'utilisateur pour l'éditeur `codelab-js` (html, css, js), `codelab-ts` (html, css, ts, `compiler_options`) ou `codelab-py` (`files` : liste de `{name, content}`) : **une seule vue**, les champs et leur validation dépendent de l'éditeur (`editor/editors.py`) |
| `GET /editor/api/<editor>/projects/<id>/export-zip/` | `.zip` du projet, construit à partir de la base : `index.html`, `style.css`, `script.js` (`codelab-js`) ; `index.html`, `style.css`, `script.ts`, `tsconfig.json` (`codelab-ts`) ; les fichiers du projet, `main.py` en tête (`codelab-py`) |
| `POST /editor/api/<editor>/projects/import-zip/` | lit un `.zip` (plafonné) et **crée un nouveau projet en base**, nommé d'après le fichier (sans `.zip`) ; le projet ouvert n'est pas touché. Doublon (même utilisateur, éditeur et nom) : **409** sans rien écrire, puis le champ `on_conflict=overwrite` écrase le projet existant ou `name` impose un autre nom. Nom invalide ou plus long que la base (100) : `projet-import-{id}`. Renvoie le projet, `created`, `renamed` et `skipped` |
| `GET /editor/api/load-monaco-config/` | options Monaco de l'utilisateur connecté |
| `POST /editor/api/save-monaco-config/` | enregistre ses préférences (clés autorisées uniquement) |
| `POST /editor/preview/` puis `GET /editor/preview/<id>/` | génère puis affiche l'aperçu (cinq derniers conservés) |

L'API répond `401` (JSON) aux utilisateurs non connectés.

## Ajouter ou modifier un cours

**Modifier** : éditez le fichier dans `language/topics/`. La page est régénérée à la prochaine visite.

**Ajouter** :

1. Créez le fichier Markdown dans `language/topics/` (ou un sous-dossier).
2. Si besoin, ajoutez une icône SVG dans `static/icons/`.
3. Déclarez la page dans `language/config.py` :

   ```python
   Page("rust", "rust.md", "Rust", "topics", "icons/rust.svg", "#dea584",
        "Un langage système sûr et performant."),
   ```

   Les arguments sont : clé d'URL, fichier, titre, catégorie, icône, couleur d'accent, phrase d'accroche.
4. Rechargez l'accueil : la route `/language/rust/` et la carte du catalogue existent.

**En-tête type d'une nouvelle page** (le convertisseur ne lit pas de frontmatter YAML : un bloc `---` en tête serait rendu comme du contenu) :

```markdown
# Titre — Guide complet

**Phrase d'accroche de la page**

*Page en cours de rédaction : le contenu détaillé sera complété ultérieurement.*

## Introduction

*À compléter.*
```

**Format Markdown attendu**

- Titre du document : un `<h1>` dans un bloc `<div align="center">`, ou un `# Titre` unique.
- Chaque `# Section` devient un onglet (à défaut, chaque `## Section`).
- Le contenu placé avant la première section devient l'onglet « Présentation ».
- Les titres reçoivent des identifiants façon GitHub : un sommaire `[Intro](#1-introduction)` fonctionne tel quel.

## Code exécutable dans les cours

Les blocs ` ```js `, ` ```ts ` et ` ```python ` ont un bouton **Exécuter** : le bloc devient un éditeur Monaco modifiable (`Ctrl + Entrée` pour relancer) avec sa zone de résultat.

| Langage | Moteur |
|---|---|
| JavaScript | Web Worker isolé (pas d'accès au DOM), arrêt automatique après 8 s |
| TypeScript | compilateur de Monaco (erreurs de type affichées), puis exécution comme JavaScript |
| Python | [Pyodide](https://pyodide.org) (CPython 3.14 en WebAssembly, ~13 Mo, chargé au premier clic), `input()` via la zone « Entrée standard », arrêt après 10 s |

- Seules les pages **Python, JavaScript et TypeScript** (niveau `topics`) ont des blocs exécutables. Pour en activer une autre, passez `runnable=True` sur sa `Page` dans `language/config.py`.
- Pour garder un bloc en lecture seule dans une page exécutable : ` ```python norun `.
- Les extraits JS/TS qui utilisent `import`, `export` ou `require()` ne sont pas exécutables et n'ont pas de bouton.
- Le C / C++ n'est pas encore pris en charge.
- Pyodide est embarqué dans `static/vendor/pyodide/` (licence MPL-2.0).
- Les outils d'analyse de l'éditeur Python (`jedi`, `parso`, `pyflakes`, licence MIT) sont embarqués dans `static/vendor/python-tools/` ; leur `README.md` explique comment les mettre à jour.

## Configuration (`.env`)

Toutes les valeurs sensibles sont lues dans `.env` (jamais versionné, voir `.gitignore`) ou dans l'environnement. Modèle commenté : `.env.example`. Le démarrage échoue avec un message explicite si `DJANGO_SECRET_KEY` manque.

| Variable | Rôle | Défaut |
|---|---|---|
| `DJANGO_SECRET_KEY` | clé secrète (**obligatoire**) | — |
| `DJANGO_DEBUG` | `1` développement, `0` production | `0` |
| `DJANGO_ALLOWED_HOSTS` | hôtes autorisés, séparés par des virgules (obligatoire si `DEBUG=0`) | — |
| `DJANGO_ADMIN_URL` | chemin de l'administration, sans nom prévisible (`admin`, `dashboard`, `gestion`…), 8 caractères minimum, lettres/chiffres/`-`/`_` (**obligatoire si `DEBUG=0`**). Générer : `python -c "import secrets; print(secrets.token_urlsafe(9))"` | `espace-cl-dev` (si `DEBUG=1`) |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | origines HTTPS de confiance | — |
| `DJANGO_PUBLIC_COURSES` | `1` = accueil et cours lisibles sans connexion et indexables (voir [Référencement](#référencement-seo)) ; `0` = tout est privé | `0` |
| `DJANGO_SITE_URL` | adresse publique canonique sans chemin (`https://cours.example.com`) : liens canoniques, aperçus de liens, sitemap | déduite de la requête |
| `DJANGO_DB_PATH` | fichier SQLite (dossier existant) ; en production, hors du dossier du code | `db.sqlite3` à la racine |
| `DJANGO_LOG_LEVEL` | niveau des journaux : `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL` | `INFO` |
| `DJANGO_HTTPS` | cookies `Secure` + redirection HTTPS | actif si `DEBUG=0` |
| `DJANGO_HSTS_SECONDS` | durée HSTS en secondes (0 = désactivé) | `0` |
| `DJANGO_BEHIND_PROXY` | `1` derrière un proxy inverse : lit `X-Forwarded-Proto` et l'IP réelle du client | `0` |
| `DJANGO_TRUSTED_PROXIES` | proxys de confiance (IP ou CIDR, séparés par des virgules) dont l'en-tête d'IP est cru | loopback + réseaux privés |
| `DJANGO_PROXY_IP_HEADER` | en-tête portant l'IP du client (`X-Forwarded-For`, `X-Real-IP`, `CF-Connecting-IP`) | `X-Forwarded-For` |
| `DJANGO_CACHE_URL` | cache partagé : `redis://…` ou `memcached://…` (vide = mémoire locale, un seul processus) | — |
| `DJANGO_SESSION_HOURS` | durée d'une session | `168` |
| `DJANGO_LOGIN_MAX_ATTEMPTS` | échecs tolérés par couple (IP, identifiant) avant blocage | `5` |
| `DJANGO_LOGIN_MAX_ATTEMPTS_PER_IP` | échecs tolérés par IP, tous identifiants confondus | `20` |
| `DJANGO_LOGIN_MAX_ATTEMPTS_PER_USERNAME` | échecs tolérés par identifiant, toutes IP confondues | `20` |
| `DJANGO_LOGIN_TRUSTED_DEVICE_DAYS` | validité du cookie « appareil de confiance » | `30` |
| `DJANGO_LOGIN_LOCKOUT_SECONDS` | durée du blocage, en secondes | `300` (5 min) |
| `EDITOR_ZIP_MAX_UPLOAD_KB` | taille maximale du `.zip` envoyé | `5120` |
| `EDITOR_ZIP_MAX_FILE_KB` | taille décompressée maximale d'un fichier | `1024` |
| `EDITOR_ZIP_MAX_TOTAL_KB` | total décompressé maximal de l'archive | `5120` |
| `EDITOR_ZIP_MAX_ENTRIES` | nombre maximal de fichiers dans l'archive | `100` |

## Sécurité

- **Authentification** : `StrictLoginRequiredMiddleware` (`accounts/middleware.py`) refuse par défaut toute route sans connexion : redirection vers la page de connexion pour les pages, `401` JSON pour l'API REST et les appels `fetch()`, y compris pour une vue DRF déclarée par erreur avec `AllowAny`. Seules la page de connexion et celle de l'admin sont publiques (`accounts/test_auth_coverage.py` le vérifie sur toutes les routes). Déconnexion par `POST` uniquement.
- **URL de l'administration** : l'admin Django n'est pas servi sous `/admin/` (qui répond `404`) mais sous `DJANGO_ADMIN_URL`, réglage unique lu dans `ADMIN_URL` (`config/settings.py`) et utilisé par `config/urls.py` ; liens, redirections et `reverse("admin:…")` en découlent. Les noms prévisibles et les valeurs trop courtes sont refusés au démarrage. **Ce n'est qu'une réduction de visibilité** (*security through obscurity*) : elle ne remplace ni l'authentification, ni les permissions, ni la protection CSRF, ni la limitation des tentatives, qui s'appliquent à l'identique sur la nouvelle adresse. Avec `DJANGO_DEBUG=1`, la page 404 de Django liste toutes les routes, donc ce chemin : n'exposez jamais un serveur en mode debug. Pour changer l'adresse, modifiez `DJANGO_ADMIN_URL` et redémarrez (aucun autre fichier à toucher) ; mettez à jour vos favoris et les éventuelles règles du serveur web ou du proxy qui visaient `/admin/` (liste d'IP autorisées, authentification HTTP…).
- **Force brute** : blocage temporaire (`DJANGO_LOGIN_LOCKOUT_SECONDS`) après plusieurs échecs, avec trois compteurs complémentaires (`accounts/throttle.py`) :
  - **(IP, identifiant)**, seuil strict : un attaquant ne peut bloquer que sa propre IP ;
  - **IP seule** : un poste qui essaie de nombreux identifiants ;
  - **identifiant seul** : une attaque répartie sur de nombreuses IP. Comme il permettrait de bloquer le compte d'autrui, son seuil est plus haut et un **appareil de confiance** (cookie signé posé après une connexion réussie) n'y est pas soumis. Le seuil (IP, identifiant) reste toujours appliqué.

  Chaque tentative est comptée **avant** l'authentification, avec des opérations atomiques du cache : des requêtes simultanées ne peuvent pas dépasser la limite. Un champ vide ou un compte déjà bloqué n'incrémente rien, donc marteler un compte ne prolonge pas son blocage.
- **IP du client derrière un proxy** : avec `DJANGO_BEHIND_PROXY=1`, l'IP est lue dans `X-Forwarded-For` **uniquement** si la connexion vient d'un proxy de confiance (`DJANGO_TRUSTED_PROXIES`) ; on remonte la chaîne depuis la droite, car les entrées de gauche sont forgeables. Les clients IPv6 sont regroupés par préfixe /64.
- **Cache partagé** : les compteurs vivent dans le cache Django. En production avec plusieurs processus, définissez `DJANGO_CACHE_URL` (Redis ou Memcached) : en mémoire locale, chaque processus aurait son compteur. `python manage.py check --deploy` signale une configuration inadaptée.
- **CSRF** : protection active sur tous les appels de l'éditeur.
- **Isolation des projets** : chaque utilisateur ne voit et ne modifie que les siens. Projets créés avant l'authentification (sans propriétaire) : rattachez-les avec

  ```bash
  python manage.py shell -c "from editor.models import Project as P; from django.contrib.auth import get_user_model as g; P.objects.filter(owner=None).update(owner=g().objects.get(username='VOTRE_NOM'))"
  ```

- **Préférences Monaco** : enregistrées **par utilisateur** en base (`EditorPreferences`), jamais dans un fichier du code source. Seules les clés de la liste blanche de `editor/monaco_config.py` sont acceptées, avec type et plage vérifiés ; `readOnly`, `value`, `theme`... sont refusés. Le thème suit celui du site (navigateur).
- **Import .zip** : taille du fichier, nombre d'entrées, taille de chaque fichier et total décompressé sont plafonnés (`EDITOR_ZIP_*`), contrôlés **avant** toute décompression ; refus en `413`. En production, ajoutez aussi une limite côté serveur web (ex. nginx `client_max_body_size 6m;`).
- **Options TypeScript** : liste blanche dans `editor/typescript_config.py` (type et valeur vérifiés, clés inconnues refusées), à l'écriture comme à la lecture ; `module` est imposé et non modifiable.
- **Aperçu** : servi avec `Content-Security-Policy: sandbox` et dans une iframe `sandbox` : le code de l'utilisateur ne peut pas utiliser sa session.
- **Clickjacking** : `X-Frame-Options: DENY` sur le site (sauf l'aperçu, volontairement intégrable).
- **Erreurs** : les pages 400, 403 (dont l'échec CSRF), 404 et 500 sont personnalisées et **sans détail technique** ; la cause et la trace vont dans les journaux. `populate-step` ne renvoie plus le message de l'exception hors `DEBUG`, et l'aperçu répond `400` (et non `500`) à des listes CDN invalides.
- **Indexation** : refus par défaut (`X-Robots-Tag: noindex`, `<meta robots>`, `robots.txt` en liste blanche qui ne révèle aucun chemin privé). Voir [Référencement](#référencement-seo).
- **Contrôle continu** : la CI exécute `check --deploy` en configuration de production (tout avertissement de sécurité Django fait échouer le build) et vérifie que la collecte des fichiers statiques réussit.
- **Limite connue : pas de `Content-Security-Policy` globale.** L'éditeur exécute du code utilisateur (Monaco, Pyodide) et exige `blob:` et `wasm-unsafe-eval` ; seul l'aperçu a sa CSP `sandbox`. Une politique globale se prépare en mode « rapport seul » (`SECURE_CSP_REPORT_ONLY`, Django ≥ 6) sur un serveur de test avant d'être appliquée.

## Déploiement en production

La chaîne recommandée est **nginx (HTTPS) → gunicorn → Django**, avec des exemples prêts à adapter dans `deploy/` (testés : redirection HTTPS, en-têtes de sécurité, compression, statiques, limite d'envoi, journalisation des erreurs 500).

1. **Dépendances** : `pip install -r requirements-prod.txt` (ajoute gunicorn à `requirements.txt`).
2. **`.env`** (modèle : `.env.example`) : `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY` unique, `DJANGO_ALLOWED_HOSTS=votre-domaine.fr`, `DJANGO_CSRF_TRUSTED_ORIGINS=https://votre-domaine.fr`, `DJANGO_SITE_URL=https://votre-domaine.fr` et `DJANGO_ADMIN_URL=<valeur aléatoire>` (obligatoire : l'application refuse de démarrer sans ; voir la table de configuration pour la générer).
3. **Derrière nginx** : `DJANGO_BEHIND_PROXY=1` (et `DJANGO_TRUSTED_PROXIES` si le proxy n'est pas sur la machine ou un réseau privé). Le proxy doit **ajouter** l'IP du client à `X-Forwarded-For` : c'est déjà le cas dans `deploy/nginx.conf.example`. Une fois HTTPS validé, activez HSTS (ex. `DJANGO_HSTS_SECONDS=31536000`).
4. **Cache partagé** (obligatoire avec plusieurs processus, sinon la limitation des tentatives de connexion est multipliée par leur nombre) : `DJANGO_CACHE_URL=redis://127.0.0.1:6379/1`.
5. **Base de données** : SQLite en mode WAL (déjà réglé), placée **hors du dossier du code** avec `DJANGO_DB_PATH=/var/lib/code-learning/db.sqlite3` (dossier existant, inscriptible par l'utilisateur de l'application). Le dossier du code, lui, n'a pas besoin d'être inscriptible.
6. **Mise en place, à chaque déploiement** :

   ```bash
   python manage.py migrate
   python manage.py collectstatic --noinput
   python manage.py warm_courses        # prépare les pages de cours (sinon, 1,5 s et plus à la première visite de chacune)
   python manage.py check --deploy      # doit répondre « no issues » une fois le cache partagé et HSTS réglés
   ```

7. **Lancement** : `gunicorn -c deploy/gunicorn.conf.py config.wsgi` (service systemd ou conteneur), derrière nginx (`deploy/nginx.conf.example`). nginx sert `staticfiles/` (volumineux : Monaco, Pyodide ; compression et un jour de cache déjà réglés) et limite les envois à 6 Mo. Les pages HTML sont compressées par Django (une page de cours pèse jusqu'à 4 Mo, ≈ 650 Ko en gzip).
8. **Supervision** : `GET /healthz/` répond `200 {"status": "ok"}` si la base répond (`503` sinon), sans connexion ni redirection HTTPS : à brancher sur votre équilibreur ou votre supervision.
9. **Journaux** : tout sort sur la sortie d'erreur (gunicorn, `journalctl -u …`, Docker), au niveau `DJANGO_LOG_LEVEL`. Les erreurs 500 y figurent avec leur trace ; le visiteur, lui, voit une page sans détail technique.
10. **Entretien** : planifiez `python manage.py clearsessions` (une fois par jour, cron ou timer systemd) pour purger les sessions expirées, et sauvegardez la base avec `sqlite3 db.sqlite3 ".backup '/chemin/sauvegarde.sqlite3'"` (ne copiez pas le fichier à chaud : le mode WAL utilise aussi `-wal` et `-shm`). Seuls les comptes, projets et préférences comptent : le contenu des cours (`PageContent`) n'est qu'un cache, régénéré par `warm_courses`.

### Référencement (SEO)

Par défaut **le site est entièrement privé** : toutes les pages exigent une connexion, `robots.txt` interdit tout, chaque réponse porte `X-Robots-Tag: noindex` et `sitemap.xml` répond 404. Rien n'est donc indexé.

Avec `DJANGO_PUBLIC_COURSES=1`, l'accueil et les pages de cours deviennent lisibles sans connexion et **indexables** :

- balises par page : `title`, description, lien canonique, Open Graph, Twitter Cards (image `static/images/og-cover.png`, 1200 × 630) ;
- données structurées JSON-LD : `WebSite` (accueil), `Course` et `BreadcrumbList` (cours) ;
- `sitemap.xml` (accueil + cours, avec `lastmod`) et `robots.txt` en liste blanche, qui ne cite ni l'administration, ni les éditeurs, ni la connexion ;
- toujours privés ou `noindex` : éditeurs, API, aperçus, administration, connexion, pages d'erreur, sonde de santé.

C'est un **choix de produit** : n'activez ce réglage que si le contenu des cours peut être public. Renseignez `DJANGO_SITE_URL` pour que les adresses canoniques soient les mêmes quel que soit le nom par lequel le site est atteint. Après l'activation, déclarez `https://votre-domaine.fr/sitemap.xml` dans la Google Search Console.

## Tests

Les tests ont besoin d'une clé secrète : avec un `.env` en place, rien à faire ; sinon `export DJANGO_SECRET_KEY=test DJANGO_DEBUG=1` (PowerShell : `$env:DJANGO_SECRET_KEY="test"; $env:DJANGO_DEBUG="1"`).

```bash
python manage.py test accounts editor language seo webapp   # connexion, éditeurs, cours, accueil, référencement, erreurs
python manage.py makemigrations --check --dry-run  # un modèle modifié sans migration fait échouer la commande
```

La syntaxe des modules JavaScript du site est vérifiée en CI (voir ci-dessous) ; en local : `node --check fichier.mjs` (copiez le fichier en `.mjs` pour que `import` / `export` soient acceptés).

## Intégration continue

Le workflow [`.github/workflows/ci.yml`](.github/workflows/ci.yml) se lance à chaque **push** (toutes les branches) et à chaque **Pull Request**. Un push sur une branche qui a déjà une PR ouverte est ignoré (la CI de la PR le couvre) : c'est le job `Contexte (gh)` qui le détecte.

| Job | Quand | Rôle |
|---|---|---|
| `Contexte (gh)` | toujours | vérifie le dépôt visé (`styjii/code-learning`) et évite les doublons push / PR |
| `Tests (Python 3.12 / 3.13)` | push, PR | `manage.py check`, migrations manquantes, tests Django |
| `Syntaxe JavaScript` | push, PR | `node --check` sur tous les modules du site |
| `Vérifications de la PR (gh)` | PR | `.github/scripts/pr-checks.sh` : fichiers interdits (`.env`, `db.sqlite3`, caches), titre et description, taille, code sans test, étiquettes automatiques |
| `Commentaire de synthèse` | PR du dépôt | un seul commentaire mis à jour à chaque push |
| `Vérifications du push (gh)` | push | aucun fichier sensible versionné, Pull Requests liées au commit |

- Les fichiers sensibles font **échouer** la CI ; titre court, description vide, PR volumineuse (plus de 50 fichiers ou 1500 lignes) ou code sans test ne sont que des **avertissements**.
- Étiquettes posées selon les dossiers touchés : `editor`, `cours`, `site`, `docs`, `tests`, `ci`.
- Aucun secret à configurer : le workflow utilise le jeton automatique et une clé Django de test.
- Les PR venant d'un fork lancent les tests mais ne reçoivent ni étiquettes ni commentaire (jeton en lecture seule).
- Si les étiquettes ou le commentaire échouent avec « Resource not accessible by integration » : *Settings > Actions > General > Workflow permissions > Read and write permissions*.
- Pour **bloquer le merge** sans CI verte : *Settings > Branches > Branch protection rules* puis cochez les jobs `Tests`, `Syntaxe JavaScript` et `Commentaire de synthèse` comme obligatoires.

## Contribuer

1. Créez une branche : `git switch -c feat/ma-modification`.
2. Faites des commits courts au format `type(portée): description` (par exemple `feat(editor): ...`, `docs(topics): ...`, `fix(accounts): ...`).
3. Lancez les [tests](#tests) en local.
4. Ouvrez une Pull Request vers `main` : la [CI](#intégration-continue) s'exécute et commente le résultat. Corrigez, poussez : le commentaire est mis à jour.

## Dépannage

| Symptôme | Cause et solution |
|---|---|
| `DJANGO_SECRET_KEY est absent` | `.env` manquant ou clé vide : `cp .env.example .env` puis renseignez la clé. |
| `DJANGO_ADMIN_URL est obligatoire` | Vous êtes en `DJANGO_DEBUG=0` : définissez `DJANGO_ADMIN_URL` (valeur aléatoire, voir la table de configuration). |
| `DJANGO_ADMIN_URL : « … » est un nom trop prévisible` ou `… au moins 8 caractères` | Choisissez une valeur aléatoire plus longue : `python -c "import secrets; print(secrets.token_urlsafe(9))"`. |
| La page 404 personnalisée n'apparaît pas en local | Avec `DJANGO_DEBUG=1`, Django affiche sa page technique (qui liste les routes), toujours avec le statut `404` ; `templates/404.html` n'est utilisé que si `DEBUG=0`. Pour la voir : `DJANGO_DEBUG=0 DJANGO_HTTPS=0 DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost DJANGO_ADMIN_URL=<valeur> python manage.py runserver --insecure` (`--insecure` sert les fichiers statiques sans `DEBUG`), puis ouvrez une adresse inexistante. |
| Les pages de cours sont lentes à la première visite | La conversion Markdown → HTML se fait à la première demande. Lancez `python manage.py warm_courses` à chaque déploiement. |
| `/healthz/` répond 503 | La base est injoignable : cherchez « Sonde de santé » dans les journaux et vérifiez `DJANGO_DB_PATH` (dossier existant, inscriptible). |
| Aucune erreur 500 dans les journaux | Vérifiez `DJANGO_LOG_LEVEL` (≤ `ERROR`) et que la sortie d'erreur du processus est collectée (journalctl, Docker). |
| Les aperçus de liens (Open Graph) restent vides | Le site doit être public (`DJANGO_PUBLIC_COURSES=1`) et joignable depuis Internet ; renseignez `DJANGO_SITE_URL`. |
| `/admin/` renvoie 404 | Normal : l'administration est sous `/<DJANGO_ADMIN_URL>/` (en développement sans réglage : `/espace-cl-dev/`). |
| `DJANGO_ALLOWED_HOSTS est obligatoire` | Vous êtes en `DJANGO_DEBUG=0` : renseignez les hôtes, ou passez à `1` en local. |
| La page redirige vers `https://` en local | `DJANGO_DEBUG=0` active la redirection HTTPS. Mettez `DJANGO_DEBUG=1` (ou `DJANGO_HTTPS=0`). |
| Console : « Cross-Origin-Opener-Policy header has been ignored… untrustworthy » | Page ouverte en HTTP sur une adresse IP du réseau. Utilisez `http://localhost:8000` ou `runserver_https` (voir « HTTPS en développement »). |
| CSS / JS / éditeur non chargés | Fichiers statiques non servis : `DJANGO_DEBUG=1` en local, `collectstatic` + serveur web en production. |
| `no such table: editor_editorpreferences` | Migrations non appliquées : `python manage.py migrate`. |
| Le premier affichage des cours est lent | Normal : conversion des pages et mise en cache au premier passage (barre de progression à l'accueil). |
| Le premier clic sur « Exécuter » en Python est lent | Normal : Pyodide (~13 Mo) est chargé une seule fois. |
| Éditeur Python : « Analyse du code indisponible » | Le second Pyodide (erreurs, autocomplétion) n'a pas démarré ; survolez le message pour la cause. Vérifiez que `static/vendor/python-tools/` est bien servi (`collectstatic` en production). L'éditeur et l'exécution fonctionnent sans elle. |
| Import zip refusé (erreur 413) | L'archive dépasse une limite : voir les variables `EDITOR_ZIP_*`. |
| Compte bloqué après des échecs | Attendez `DJANGO_LOGIN_LOCKOUT_SECONDS` (5 min par défaut ; un compte à rebours s'affiche sur la page de connexion). Derrière un proxy, si des utilisateurs distincts se bloquent entre eux, vérifiez `DJANGO_BEHIND_PROXY=1` et que le proxy envoie `X-Forwarded-For` : sinon tous partagent l'IP du proxy. |
| Éditeur TypeScript : le code ne s'exécute pas, la console liste des `TS…` | `noEmitOnError` est actif : corrigez les erreurs de type, ou désactivez-le dans « Options TypeScript ». |
| Éditeur TypeScript : `ReferenceError: maFonction is not defined` (attribut `onclick`) | Le script est un module : écrivez `window.maFonction = maFonction` ou utilisez `addEventListener`. |
| Éditeur Python : fichiers disparus | Ils sont stockés dans le navigateur : vider les données du site ou changer de navigateur les efface. Téléchargez-les pour les sauvegarder. |
| Les tests échouent avec `DJANGO_SECRET_KEY est absent` | Créez `.env`, ou `export DJANGO_SECRET_KEY=test DJANGO_DEBUG=1` avant de lancer les tests. |
| CI : `Resource not accessible by integration` | Droits du jeton insuffisants : voir [Intégration continue](#intégration-continue). |

## Licence et auteur

Projet privé, © 2025 **styjii**. Tous droits réservés : aucune partie du projet ne peut être copiée, distribuée, modifiée ni utilisée sans l'autorisation écrite de l'auteur (voir [`LICENSE`](LICENSE)).

Dépôt : <https://github.com/styjii/code-learning>
