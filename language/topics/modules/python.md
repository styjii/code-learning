<div align="center">

# Python System, Network, Web, Database & Automation

**Encyclopédie complète**

*Système, fichiers, archives, formats de données, réseau et programmation asynchrone avec Python — cours détaillé organisé par grandes catégories*

</div>

---

# Avant de commencer : comment utiliser ce cours

> **Organisation du cours.** Ce document rassemble en **un seul fichier Markdown** l'ensemble des notions, regroupées en **grandes catégories** (titres de niveau 1), chacune contenant ses **modules** (niveau 2) découpés en rubriques détaillées (niveaux 3 et suivants). Seul le contenu d'apprentissage est conservé : présentation, architecture, référence détaillée des API, exemples commentés, spécificités par système, sécurité, performance et alternatives.

## Objectif du document

Cette encyclopédie est une **référence technique durable** (pas un simple tutoriel) pour maîtriser Python dans les domaines suivants : réseau, administration Windows/Linux, fichiers, Web/API, scraping, bases de données, cryptographie défensive, logs/monitoring, CLI/TUI, analyse de données, GUI, tests, puis un projet final : **Python System & Network Toolkit**.

### Ce que vous saurez faire à la fin

- Comprendre le système d'import, les environnements et le packaging de Python.
- Administrer des systèmes Windows et Linux avec des scripts portables et sûrs.
- Écrire des clients/serveurs réseau, des outils de diagnostic, des API.
- Stocker, interroger et sécuriser des données (SQLite, PostgreSQL, Redis, MongoDB…).
- Livrer des outils professionnels : CLI, TUI, API, tests, logs, monitoring.

> **Périmètre de cette édition.** Ce cours couvre les six grandes catégories de ce document. Les domaines annoncés ci-dessus mais non rédigés à ce jour (administration Windows/Linux, Web/API, scraping, bases de données, cryptographie appliquée, logs, CLI/TUI, analyse de données, GUI, tests, projet final) n'y figurent pas : les mentions « (à venir) » dans le texte y renvoient.

### Principes de rigueur (engagements)

| Règle | Application dans ce document |
|---|---|
| **Pas d'API inventée** | Seules les API documentées sont présentées ; les API privées/internes sont signalées comme telles. Des entrées erronées du cahier des charges ont été **corrigées et signalées** (ex. `os.gethostname()` et `ipaddress.is_mapped` n'existent pas). |
| **Versions explicites** | Toute différence de version importante est indiquée (« ajouté en 3.x », « déprécié en 3.y »). |
| **Spécificités OS** | Chaque API dépendante d'un OS est marquée Windows / Linux / macOS. |
| **Sécurité défensive** | Les exemples réseau/sécurité sont destinés à des **laboratoires et systèmes dont vous avez l'autorisation**. |
| **Honnêteté sur la couverture** | Les mentions **« à vérifier »** signalent des points non confirmés. |

> **Note de vérification générale.** Ce document a été rédigé à partir de la documentation officielle **telle que je la connais, sans relecture en ligne pendant la rédaction**, et **les exemples de code n'ont pas été exécutés** (ils ont été relus). Les numéros de version, les dates de fin de support, les API de bibliothèques tierces (`filetype`, `python-magic`) et les nouveautés récentes (3.12–3.14) sont à **confirmer** sur la documentation officielle (https://docs.python.org/3/ et https://devguide.python.org/versions/) et par **exécution sur votre version**. Chaque module indique les pages officielles à consulter.

## Prérequis

- Savoir ouvrir un terminal (PowerShell/CMD sous Windows, bash/zsh sous Linux/macOS).
- Notions de base de programmation (variables, boucles, fonctions). La catégorie [Fondamentaux de Python](#fondamentaux-de-python--modules-environnements-et-packaging) reprend les mécanismes d'import et d'environnement *en profondeur*, mais ne réapprend pas `if/for/def`.
- Python **3.11 minimum recommandé** (3.12+ préférable). Les exemples visent Python moderne ; les écarts sont signalés.
- Un éditeur (VS Code, PyCharm, Neovim…).
- Pour les laboratoires réseau/système : une VM ou un réseau de test dont vous êtes propriétaire.

## Méthodologie d'apprentissage

1. **Lire** la présentation et l'architecture de chaque module (comprendre *pourquoi*).
2. **Exécuter** chaque exemple dans un environnement virtuel dédié (jamais en `pip install` global).
3. **Casser volontairement** : provoquer les erreurs listées dans « Erreurs fréquentes » pour reconnaître les messages.
4. **Suivre l'ordre des catégories** : les notions fondamentales précèdent les notions avancées, et chaque module s'appuie sur ceux qui le précèdent.
5. **Toujours consulter la doc officielle** liée dans les « Références officielles » de chaque module : elle fait foi.

### Plan type d'un module

Chaque module suit le même plan, pour que vous retrouviez toujours l'information au même endroit :

- Présentation
- Objectif
- Installation
- Importation
- Architecture et fonctionnement
- API complète et inventaire
- Explication individuelle de chaque API
- Exemples pratiques
- Cas d'utilisation réels
- Spécificités Windows
- Spécificités Linux
- Sécurité
- Performance
- Alternatives
- Comparaisons
- Références officielles

> **Modules traités ensemble.** Certains modules partagent les mêmes rubriques (compression `zlib`/`gzip`/`bz2`/`lzma` ; `mimetypes`/`filetype`/`python-magic` ; XML). Le module `asyncio`, très vaste, scinde sa rubrique « Explication individuelle de chaque API » en deux parties (API de base ; synchronisation, files, flux, protocoles et sous-processus).

---

# Fondamentaux de Python : modules, environnements et packaging

Cette catégorie pose les bases communes à tout le reste du cours : comment Python trouve et charge le code (modules, packages, système d'import), comment isoler les projets (environnements virtuels, `pip`) et comment distribuer son code (packaging). Les autres catégories supposent ces notions acquises.

## Imports, environnements virtuels et packaging

### Présentation

**Python** est un langage de programmation généraliste, interprété, à typage dynamique fort, avec ramasse-miettes. On distingue :

- **Le langage** : sa syntaxe et sa sémantique, définies par la *Language Reference*.
- **Les implémentations** : **CPython** (référence, écrite en C), PyPy (JIT), MicroPython, Jython, IronPython, GraalPy, etc.
- **La bibliothèque standard** (*stdlib*) : modules livrés avec l'interpréteur (`os`, `socket`, `sqlite3`…).
- **L'écosystème** : paquets tiers distribués sur **PyPI** (Python Package Index).

#### Versions de Python

Python suit un cycle annuel : une version mineure (3.x) paraît chaque année en octobre, supportée environ cinq ans (correctifs de bugs puis correctifs de sécurité). Repères utiles (à confirmer sur https://devguide.python.org/versions/) :

| Version | Repères notables |
|---|---|
| 3.8 / 3.9 | Fin de vie atteinte (ne plus utiliser pour de nouveaux projets). |
| 3.10 | `match/case` (PEP 634), unions `X \| Y`. Arrivée en fin de support en 2026. |
| 3.11 | Interpréteur nettement plus rapide, `tomllib`, `ExceptionGroup`, `-P`/`PYTHONSAFEPATH`. |
| 3.12 | Nouvelle syntaxe de génériques (PEP 695), f-strings assouplies, `distutils` retiré. |
| 3.13 | Nouvel interpréteur interactif, build *free-threaded* et JIT **expérimentaux**. |
| 3.14 | Free-threading officiellement supporté (PEP 779), *template strings* (PEP 750), annotations évaluées paresseusement (PEP 649/749). |

> Les modules retirés de la stdlib (ex. `distutils` en 3.12 ; plusieurs « modules morts » en 3.13 selon PEP 594 : `cgi`, `telnetlib`, `crypt`, etc.) changent ce qui est disponible selon la version. Chaque module le signalera.

#### Le modèle d'exécution (vue d'ensemble)

```mermaid
flowchart LR
    A[Code source .py] --> B[Compilation en bytecode]
    B --> C[__pycache__/*.pyc]
    B --> D[Machine virtuelle CPython]
    D --> E[Exécution]
    F[Modules importés] --> D
```

Le bytecode mis en cache (`__pycache__/module.cpython-312.pyc`) accélère les imports ultérieurs ; il n'accélère **pas** l'exécution du script principal lui-même.

### Objectif

À la fin de ce module, vous saurez :

- Choisir et vérifier la version de Python utilisée.
- Créer et utiliser des **environnements virtuels** (`venv`).
- Maîtriser **pip** (toutes les sous-commandes citées au cahier des charges).
- Expliquer précisément **comment `import` trouve un module** (`sys.path`, `sys.modules`, finders/loaders).
- Structurer un **package** (`__init__.py`, `__main__.py`, namespace packages).
- Écrire un `pyproject.toml` et construire un paquet installable.

### Installation

#### Installer Python

| OS | Méthodes courantes |
|---|---|
| Windows | Installeur python.org (cocher *Add python.exe to PATH*), Microsoft Store, `winget install Python.Python.3.12`, lanceur **`py`** (`py -3.12`). |
| Linux | Gestionnaire de paquets (`apt install python3 python3-venv python3-pip`, `dnf install python3`), `pyenv`, `uv python install`. |
| macOS | python.org, Homebrew (`brew install python`), `pyenv`, `uv`. |

Vérification :

```bash
python --version          # ou python3 --version  (Linux/macOS)
py -0                      # Windows liste les versions installées via le lanceur py
python -c "import sys; print(sys.executable); print(sys.version)"
```

> Linux : Sur Debian/Ubuntu, le module `venv` est parfois dans un paquet séparé (`python3-venv`).

#### Installer pip si absent

```bash
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

> **Bonne pratique** : invoquer **`python -m pip`** plutôt que `pip`. Cela garantit que pip correspond à l'interpréteur `python` que vous croyez utiliser.

### Importation

Ce module manipule principalement des modules de base : `sys`, `site`, `sysconfig`, `importlib`, `importlib.metadata`, `venv`, `runpy`, `pkgutil`.

```python
import sys
import site
import sysconfig
import importlib
import importlib.util
import importlib.metadata as md
import pkgutil
import venv
```

### Architecture et fonctionnement

#### Qu'est-ce qu'un module, un package ?

- **Module** : un fichier `.py` (ou une extension compilée `.so`/`.pyd`, ou un module intégré) importable. Son nom est celui du fichier sans extension.
- **Package** : un module qui peut contenir d'autres modules. Classiquement un **dossier avec `__init__.py`** (*regular package*).
- **Namespace package** (PEP 420) : un dossier **sans** `__init__.py`, dont le contenu peut être réparti sur plusieurs emplacements de `sys.path`.

#### Le système d'import

Quand Python exécute `import a.b.c` :

```mermaid
flowchart TD
    S[import a.b.c] --> M{a.b.c dans sys.modules ?}
    M -- oui --> R[Retourner le module en cache]
    M -- non --> P[Importer d'abord a, puis a.b]
    P --> F[Parcourir sys.meta_path : finders]
    F --> SP[PathFinder utilise sys.path / __path__ du parent]
    SP --> L[Spec trouvé : loader]
    L --> C[Créer le module, l'insérer dans sys.modules]
    C --> E[Exécuter le code du module]
    E --> R
```

Points clés :

1. **`sys.modules`** : dictionnaire de cache. Un module n'est exécuté qu'**une seule fois** par processus (sauf `importlib.reload`).
2. **`sys.meta_path`** : liste de *finders*. Les finders par défaut gèrent modules intégrés, modules figés, et le chemin de fichiers (`PathFinder`).
3. **`sys.path`** : liste de répertoires (et archives zip) parcourus par `PathFinder`.
4. **Spec** (`importlib.machinery.ModuleSpec`) : décrit comment charger (`name`, `loader`, `origin`, `submodule_search_locations`).
5. Le module est inséré dans `sys.modules` **avant** l'exécution de son code (d'où les problèmes d'imports circulaires).

#### Composition de `sys.path`

Dans l'ordre, au démarrage :

1. Le répertoire du **script** exécuté (ou `''` / le répertoire courant pour `-c`, `-m` et le REPL ; cette entrée peut être supprimée avec `-P` / `PYTHONSAFEPATH`, apparu en 3.11).
2. Les répertoires de la variable d'environnement **`PYTHONPATH`**.
3. La **bibliothèque standard** (et ses sous-répertoires, ex. `lib-dynload`).
4. **`site-packages`** (et les chemins ajoutés par les fichiers `.pth`), géré par le module `site`.

 Sécurité : l'entrée « répertoire du script / courant » permet à un fichier local nommé comme un module standard (ex. `json.py`, `random.py`) de **masquer** le vrai module (*shadowing*) — erreur fréquente et vecteur d'attaque (*import hijacking*).

#### Environnements virtuels

Un environnement virtuel est un **répertoire** contenant :

- un lien/une copie de l'interpréteur,
- un `pyvenv.cfg` (indique l'interpréteur de base),
- son propre `site-packages`.

Dans un venv : `sys.prefix` ≠ `sys.base_prefix`. C'est la méthode fiable pour détecter un venv.

```
.venv/
├── pyvenv.cfg
├── bin/            # Linux/macOS  (python, pip, activate…)
│   └── python
├── Scripts/        # Windows    (python.exe, pip.exe, activate.bat, Activate.ps1)
├── include/
└── lib/python3.12/site-packages/   # Windows : Lib\site-packages
```

#### Distributions, wheels et sdist

- **Distribution** : ce que pip installe (nom PyPI), qui fournit un ou plusieurs *import packages* (le nom importé peut différer : `pip install beautifulsoup4` → `import bs4`).
- **Wheel (`.whl`)** : archive binaire prête à installer (rapide, pas de compilation).
- **sdist (`.tar.gz`)** : sources, nécessitent un *build backend*.
- **PEP 517/518** : le `pyproject.toml` déclare comment construire (`[build-system]`).

### API complète et inventaire

#### Inventaire — éléments de langage liés à l'import

| Élément | Type | Rôle |
|---|---|---|
| `import x` | instruction | Importe le module `x`, lie le nom `x`. |
| `import x.y` | instruction | Importe `x` et `x.y`, lie `x`. |
| `import x as z` | instruction | Importe `x`, lie le nom `z`. |
| `from x import y` | instruction | Importe `x`, lie `y` (attribut ou sous-module). |
| `from x import y as z` | instruction | Idem, lie `z`. |
| `from x import *` | instruction | Importe les noms publics (selon `__all__`). **À éviter** hors REPL. |
| `from . import y` / `from .x import y` | import relatif | Relatif au package courant (uniquement dans un package). |
| `__import__()` | fonction intégrée | Appelée par l'instruction `import`. |

#### Inventaire — `sys` (partie import/environnement)

| Nom | Description |
|---|---|
| `sys.path` | Liste des chemins de recherche. |
| `sys.modules` | Cache des modules importés. |
| `sys.meta_path`, `sys.path_hooks`, `sys.path_importer_cache` | Machinerie de l'import. |
| `sys.executable` | Chemin de l'interpréteur courant. |
| `sys.prefix`, `sys.base_prefix`, `sys.exec_prefix` | Préfixes d'installation (venv vs base). |
| `sys.version`, `sys.version_info`, `sys.implementation` | Informations de version/implémentation. |
| `sys.platform` | Plateforme (`'win32'`, `'linux'`, `'darwin'`). |
| `sys.argv` | Arguments de la ligne de commande. |
| `sys.flags` | Options de l'interpréteur. |
| `sys.stdlib_module_names` | Ensemble des noms de modules de la stdlib (3.10+). |
| `sys.dont_write_bytecode` | Désactive l'écriture des `.pyc`. |

#### Inventaire — `importlib` (documenté)

| Nom | Description |
|---|---|
| `importlib.import_module(name, package=None)` | Importe dynamiquement un module par son nom. |
| `importlib.reload(module)` | Réexécute le code d'un module déjà importé. |
| `importlib.invalidate_caches()` | Invalide les caches des finders (après création de fichiers à la volée). |
| `importlib.util.find_spec(name, package=None)` | Retourne le *spec* sans importer (ou `None`). |
| `importlib.util.spec_from_file_location(name, location)` | Construit un spec depuis un fichier. |
| `importlib.util.module_from_spec(spec)` | Crée un module depuis un spec. |
| `importlib.metadata.version(dist)` | Version installée d'une distribution. |
| `importlib.metadata.metadata(dist)` | Métadonnées (nom, résumé, licence…). |
| `importlib.metadata.requires(dist)` | Dépendances déclarées. |
| `importlib.metadata.distributions()` / `distribution(name)` | Parcourt/obtient des distributions. |
| `importlib.metadata.entry_points()` | Points d'entrée déclarés. |
| `importlib.metadata.packages_distributions()` | Associe packages importables → distributions. |
| `importlib.metadata.PackageNotFoundError` | Exception : distribution introuvable. |
| `importlib.resources` | Accès à des fichiers de données embarqués dans un package. |

#### Inventaire — module `venv`

| Nom | Description |
|---|---|
| `venv.create(env_dir, system_site_packages=False, clear=False, symlinks=False, with_pip=False, prompt=None, upgrade_deps=False, *, scm_ignore_files=frozenset())` | Crée un environnement (le paramètre `scm_ignore_files` existe depuis 3.13). |
| `venv.EnvBuilder` | Classe personnalisable pour créer des environnements. |

Options en ligne de commande de `python -m venv` : `--system-site-packages`, `--symlinks`, `--copies`, `--clear`, `--upgrade`, `--without-pip`, `--prompt`, `--upgrade-deps`, et (3.13) `--without-scm-ignore-files`.

#### Inventaire — sous-commandes pip couvertes

`install`, `uninstall`, `list`, `show`, `freeze`, `check`, `download`, `wheel` (+ complémentaires : `cache`, `config`, `inspect`, `index`, `debug`, `hash`, `help`).

### Explication individuelle de chaque API

#### `import` / `from … import … as …`

**Description.** Charge un module (une fois) et lie un nom dans l'espace de noms courant.

**Syntaxe.**

```python
import module
import module as alias
from module import nom
from module import nom as alias
```

**Paramètres / types.** Nom de module : identifiant (ou chemin pointé). Pas de chaîne (utiliser `importlib.import_module` pour cela).

**Valeur de retour.** Aucune (c'est une instruction) ; elle lie un nom.

**Exceptions.** `ModuleNotFoundError` (sous-classe de `ImportError`) si le module est introuvable ; `ImportError` si le nom importé n'existe pas dans le module (« cannot import name »).

**Exemple débutant.**

```python
import math
print(math.sqrt(16))            # 4.0
```

**Exemple intermédiaire.**

```python
from pathlib import Path as P
print(P.cwd())
```

**Exemple avancé : import conditionnel et dépendance optionnelle.**

```python
try:
    import tomllib               # stdlib depuis 3.11
except ModuleNotFoundError:      # Python < 3.11
    import tomli as tomllib      # paquet tiers à installer
```

**Erreurs fréquentes.**

- Nommer son fichier comme un module (`json.py`, `socket.py`) → *shadowing*.
- `from x import *` pollue l'espace de noms et masque des noms existants.
- Imports circulaires (`a` importe `b` qui importe `a`) → `ImportError: cannot import name … (most likely due to a circular import)`.
- Confondre nom de distribution et nom d'import (`pip install Pillow` → `import PIL`).

**Cas d'usage.** Toujours placer les imports en tête de fichier (PEP 8), regroupés : stdlib, tiers, local.

---

#### `__import__()`

**Description.** Fonction intégrée appelée par l'instruction `import`. Son usage direct est **déconseillé** : préférer `importlib.import_module`.

**Syntaxe.**

```python
__import__(name, globals=None, locals=None, fromlist=(), level=0)
```

| Paramètre | Type | Défaut | Rôle |
|---|---|---|---|
| `name` | `str` | — | Nom du module (éventuellement pointé). |
| `globals` | `dict \| None` | `None` | Utilisé pour résoudre un import relatif. |
| `locals` | `dict \| None` | `None` | Ignoré par l'implémentation standard. |
| `fromlist` | séquence de `str` | `()` | Noms à importer « depuis » le module. |
| `level` | `int` | `0` | `0` = absolu ; `>0` = relatif (nombre de points). |

**Valeur de retour.** Avec `fromlist` vide : le module **de plus haut niveau** (`__import__('os.path')` renvoie `os`). Avec `fromlist` non vide : le module le plus profond nommé.

**Exceptions.** `ModuleNotFoundError`, `ImportError`, `ValueError` (nom vide / niveau négatif).

**Exemples.**

```python
os_mod = __import__("os.path")
print(os_mod.__name__)                     # 'os'  (module de tête !)

import importlib
posix_path = importlib.import_module("os.path")
print(posix_path.__name__)                 # 'posixpath' (Linux) ou 'ntpath' (Windows)
```

**Erreur fréquente.** S'attendre à ce que `__import__('a.b')` renvoie `a.b`.

**Cas d'usage.** Quasi uniquement pour *surcharger* le comportement de l'import (déconseillé ; préférer les *import hooks* de `importlib`).

---

#### `importlib.import_module()`

**Syntaxe.** `importlib.import_module(name, package=None)`

- `name` (`str`) : nom absolu, ou relatif (commence par `.`).
- `package` (`str | None`) : requis pour un nom relatif.
- **Retour** : le module nommé (même pour un nom pointé).
- **Exceptions** : `ModuleNotFoundError`, `TypeError` si nom relatif sans `package`.

**Exemple avancé : système de plugins.**

```python
import importlib
import pkgutil

def load_plugins(package_name: str) -> dict[str, object]:
    """Charge tous les sous-modules d'un package et retourne {nom: module}."""
    package = importlib.import_module(package_name)
    plugins = {}
    # package.__path__ n'existe que pour un package (pas un simple module)
    for module_info in pkgutil.iter_modules(package.__path__):
        full_name = f"{package_name}.{module_info.name}"
        plugins[module_info.name] = importlib.import_module(full_name)
    return plugins
```

 **Ne jamais** passer à `import_module` un nom provenant d'une entrée non fiable : cela exécute du code arbitraire.

---

#### `importlib.util.find_spec()`

Détecte la présence d'un module **sans l'importer** (utile pour les dépendances optionnelles).

```python
import importlib.util

def is_available(name: str) -> bool:
    return importlib.util.find_spec(name) is not None

print(is_available("sqlite3"))   # True en général
print(is_available("scapy"))     # False si non installé
```

Erreur : pour un nom pointé (`a.b`), `find_spec` importe le parent `a` ; une exception peut survenir si `a` n'existe pas.

---

#### `sys.path`

**Description.** Liste modifiable de chaînes ; ordre = priorité.

```python
import sys
for index, entry in enumerate(sys.path):
    print(index, entry)
```

**Modifier (déconseillé en production)** :

```python
import sys
sys.path.insert(0, "/chemin/vers/mes_modules")   # priorité maximale
sys.path.append("/autre/chemin")                  # priorité minimale
```

**Alternative recommandée** : installer le projet en mode éditable (`pip install -e .`) plutôt que bricoler `sys.path`.

**Différences OS.** Windows les séparateurs de `PYTHONPATH` sont `;` ; Linux/macOS `:`.

---

#### `PYTHONPATH`

Variable d'environnement qui ajoute des répertoires à `sys.path` (après le répertoire du script).

```bash
# Linux/macOS
export PYTHONPATH="$HOME/libs:$PYTHONPATH"
python -c "import sys; print(sys.path[:3])"
```

```powershell
# Windows PowerShell
$env:PYTHONPATH = "C:\libs;$env:PYTHONPATH"
python -c "import sys; print(sys.path[:3])"
```

 Un `PYTHONPATH` contrôlé par un attaquant permet d'injecter du code ; avec `python -I` (mode isolé), `PYTHONPATH` et le répertoire utilisateur sont ignorés.

---

#### `site-packages` et le module `site`

`site` configure `sys.path` au démarrage (ajoute `site-packages`, traite les `.pth`).

```python
import site, sysconfig
print(sysconfig.get_paths()["purelib"])   # site-packages (pur Python)
print(site.getusersitepackages())         # site-packages utilisateur (pip install --user)
print(site.ENABLE_USER_SITE)              # True/False/None
```

- `site.getsitepackages()` : liste des `site-packages` globaux (peut ne pas exister dans certains environnements virtualenv anciens ; préférer `sysconfig.get_paths()`).
- Fichiers **`.pth`** : chaque ligne = un chemin ajouté ; une ligne commençant par `import` est **exécutée** (mécanisme puissant et sensible).

---

#### `__init__.py`

**Rôle.** Marque un dossier comme *regular package* ; son code s'exécute à l'import du package. Peut définir `__all__`, réexporter des noms, initialiser l'état.

```python
# monpkg/__init__.py
from .core import run          # réexport : permet `from monpkg import run`

__all__ = ["run"]              # contrôle `from monpkg import *`
__version__ = "0.1.0"
```

**Erreur fréquente.** Y mettre trop de logique ou des imports lourds (ralentit tout import du package) ; créer des cycles.

---

#### `__main__.py`

**Rôle.** Rend un package exécutable avec `python -m monpkg`.

```python
# monpkg/__main__.py
from .core import run

if __name__ == "__main__":
    raise SystemExit(run())
```

```bash
python -m monpkg
```

`python -m` ajoute le **répertoire courant** (et non celui du fichier) à `sys.path` et définit correctement `__package__`, ce qui permet les imports relatifs.

---

#### `if __name__ == "__main__":`

`__name__` vaut `"__main__"` quand le fichier est exécuté directement ; sinon, le nom du module importé.

```python
def main() -> int:
    print("Exécuté comme programme")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())     # code de sortie propagé au shell
```

**Pourquoi.** Permet de réutiliser le fichier comme module (tests, import) sans lancer le programme.

---

#### Namespace packages (PEP 420)

Dossier **sans** `__init__.py`. Plusieurs répertoires de même nom, dans des emplacements différents de `sys.path`, forment un seul package logique.

```
site_a/acme/tools/alpha.py
site_b/acme/tools/beta.py        # pas de __init__.py dans acme/ ni tools/
```

```python
import sys
sys.path[:0] = ["site_a", "site_b"]
import acme.tools.alpha, acme.tools.beta
print(acme.tools.__path__)       # _NamespacePath([...deux dossiers...])
```

**Limites.** Pas de code d'initialisation ; `__file__` absent (`None`) ; erreurs plus discrètes si l'on oublie `__init__.py` par mégarde. Pour un projet classique, **conservez `__init__.py`**.

---

#### Imports relatifs

```python
# dans monpkg/utils/io.py
from . import helpers          # monpkg/utils/helpers.py
from .. import config          # monpkg/config.py
from ..core import run         # monpkg/core.py
```

**Erreur classique.** Lancer le fichier directement (`python monpkg/utils/io.py`) :
`ImportError: attempted relative import with no known parent package`. Solution : `python -m monpkg.utils.io`.

---

#### `venv` / `python -m venv`

**Création.**

```bash
python -m venv .venv                          # création
python -m venv --upgrade-deps .venv           # met à jour pip (et setuptools selon version)
python -m venv --system-site-packages .venv   # voit les paquets globaux
python -m venv --clear .venv                  # vide puis recrée
```

**Activation.**

| Shell | Commande |
|---|---|
| Linux/macOS bash/zsh | `source .venv/bin/activate` |
| Windows CMD | `.venv\Scripts\activate.bat` |
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Linux/macOS fish | `source .venv/bin/activate.fish` |
| Tous | `deactivate` pour quitter |

> Windows : Si PowerShell refuse le script : `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` (comprendre l'implication avant d'exécuter).

> **Activer n'est pas obligatoire** : `.venv/bin/python script.py` (Linux/macOS) ou `.venv\Scripts\python.exe script.py` (Windows) suffit.

**API programmatique.**

```python
import venv
from pathlib import Path

target = Path("demo_env")
venv.create(target, with_pip=True, clear=True)   # with_pip défaut False !
print("Créé :", target.resolve())
```

**Erreurs fréquentes.**

- Déplacer/copier un venv vers un autre chemin → les scripts internes contiennent des chemins absolus ; **recréer** l'environnement.
- Committer `.venv/` dans Git (ajouter à `.gitignore`).
- Linux : `ensurepip is not available` → installer `python3-venv`.
- Mélanger `pip` global et venv (utiliser `python -m pip`).

---

#### `pip` — vue d'ensemble

```bash
python -m pip --version
python -m pip --help
python -m pip install --upgrade pip
```

Linux : Sur de nombreuses distributions récentes, installer hors venv déclenche `error: externally-managed-environment` (**PEP 668**) : c'est volontaire, utilisez un venv (ou `pipx` pour les applications).

##### `pip install`

**Syntaxe.** `python -m pip install [options] <requirement | -r fichier | chemin | URL>`

| Forme / option | Effet |
|---|---|
| `pip install requests` | Dernière version compatible. |
| `pip install "requests==2.32.3"` | Version exacte. |
| `pip install "requests>=2.31,<3"` | Intervalle. |
| `pip install "requests~=2.31"` | Version compatible (`>=2.31, ==2.*`). |
| `pip install "pkg[extra1,extra2]"` | Avec extras. |
| `-r requirements.txt` | Depuis un fichier. |
| `-c constraints.txt` | Contraintes de versions (n'installe pas). |
| `-U` / `--upgrade` | Met à jour. |
| `-e .` / `--editable` | Mode éditable (développement). |
| `--no-deps` | Ignore les dépendances. |
| `--user` | Installation utilisateur (hors venv). |
| `--pre` | Autorise les préversions. |
| `--only-binary :all:` / `--no-binary` | Contrôle wheels vs sources. |
| `--index-url` / `--extra-index-url` | Dépôts alternatifs. |
| `--require-hashes` | Vérifie les empreintes (hash) des fichiers. |
| `--dry-run` | Simule (pip ≥ 22.2). |
| `--target DIR` | Installe dans un dossier précis. |
| `--force-reinstall`, `--no-cache-dir` | Réinstallation / sans cache. |

 **Sécurité.** `--extra-index-url` expose à la *dependency confusion* ; préférez `--index-url` unique ou des dépôts privés maîtrisés. Utilisez `--require-hashes` pour des déploiements reproductibles. Installer un paquet exécute potentiellement du code (build de sdist) : vérifiez l'orthographe du nom (*typosquatting*).

**Exemple.**

```bash
python -m pip install "requests>=2.31" "rich~=13.0"
python -m pip install -e ".[dev]"
```

**Erreurs fréquentes.** `ERROR: Could not find a version that satisfies the requirement…` (nom erroné, Python trop ancien, pas de wheel) ; conflit de dépendances (« ResolutionImpossible ») ; échec de compilation faute d'outils C (Windows Build Tools, Linux `python3-dev` + compilateur).

##### `pip uninstall`

```bash
python -m pip uninstall requests          # demande confirmation
python -m pip uninstall -y requests       # sans confirmation
python -m pip uninstall -r requirements.txt -y
```

Ne désinstalle **pas** les dépendances devenues inutiles (pas de « autoremove »). Outil tiers possible : `pip-autoremove`, ou recréer le venv.

##### `pip list`

```bash
python -m pip list
python -m pip list --outdated
python -m pip list --format=json          # freeze | columns | json
python -m pip list --not-required         # paquets de premier niveau
python -m pip list --local                # ignore les paquets globaux visibles
```

##### `pip show`

```bash
python -m pip show requests
python -m pip show -f requests            # liste des fichiers installés
```

Affiche nom, version, résumé, page d'accueil, licence, **Requires** / **Required-by**.

##### `pip freeze`

```bash
python -m pip freeze > requirements.txt
python -m pip freeze --exclude-editable
```

Écrit `nom==version` pour tous les paquets installés (dépendances transitives comprises). **Différence avec `pip list`** : format directement réutilisable par `pip install -r`.

> Bonne pratique : distinguer **dépendances directes** (déclarées dans `pyproject.toml`) et **verrouillage complet** (`requirements.lock`/`uv.lock`/`pip-tools`).

##### `pip check`

```bash
python -m pip check
```

Vérifie que les dépendances installées sont **compatibles**. Code de sortie `0` si OK, `1` sinon. Utile en CI.

##### `pip download`

```bash
python -m pip download requests -d ./wheelhouse
python -m pip download -r requirements.txt -d ./wheelhouse
python -m pip download --only-binary=:all: --platform win_amd64 --python-version 3.12 \
    --implementation cp --abi cp312 -d ./wheelhouse requests
```

Télécharge (avec dépendances) sans installer : installations hors ligne, miroirs internes.

##### `pip wheel`

```bash
python -m pip wheel . -w dist/              # construit la wheel du projet courant
python -m pip wheel -r requirements.txt -w wheelhouse/
```

Construit des wheels pour le projet et ses dépendances (utile pour pré-compiler).

##### Commandes complémentaires utiles

| Commande | Usage |
|---|---|
| `pip cache dir / list / purge` | Gérer le cache de pip. |
| `pip config list / set / get` | Lire/écrire la configuration (`pip.conf`, `pip.ini`). |
| `pip inspect` | Rapport JSON détaillé de l'environnement (pip ≥ 22.2). |
| `pip index versions <pkg>` | Versions disponibles (commande expérimentale). |
| `pip hash <fichier>` | Calcule l'empreinte pour `--require-hashes`. |
| `pip debug` | Informations de compatibilité (tags de plateforme). |

---

#### `requirements.txt`, contraintes et spécificateurs

```text
# requirements.txt
requests>=2.31,<3
rich~=13.7
pywin32>=306; sys_platform == "win32"     # marqueur d'environnement (PEP 508)
uvloop; sys_platform != "win32"
-c constraints.txt
```

| Opérateur | Sens |
|---|---|
| `==` | Égal (autorise `==1.*`). |
| `!=` | Différent. |
| `>=`, `<=`, `>`, `<` | Comparaisons. |
| `~=` | Version compatible (`~=2.31` ⇒ `>=2.31, ==2.*`). |
| `===` | Égalité stricte (chaîne). |

---

#### Packaging : `pyproject.toml`

Fichier standard (PEP 517/518/621) décrivant build et métadonnées.

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "monpkg"
version = "0.1.0"
description = "Exemple de paquet"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "requests>=2.31",
]

[project.optional-dependencies]
dev = ["pytest>=8", "ruff"]

[project.scripts]
monpkg = "monpkg.__main__:main"        # crée la commande `monpkg`

[tool.setuptools.packages.find]
where = ["src"]                        # layout « src/ »

[tool.ruff]
line-length = 100
```

Notes :

- **Backends** : `setuptools`, `hatchling`, `flit-core`, `poetry-core`, `pdm-backend`… (au choix ; interface commune via PEP 517).
- **Champ `license`** : les conventions ont évolué (PEP 639, expressions SPDX) — vérifiez la doc de votre backend.
- **Groupes de dépendances** (PEP 735, table `[dependency-groups]`) : standard récent pour dépendances de développement ; la prise en charge dépend de la version de votre outil (pip, uv…).
- **Layout `src/`** : évite d'importer par erreur le code non installé.

**Construire et publier.**

```bash
python -m pip install build twine
python -m build                  # produit dist/*.whl et dist/*.tar.gz
python -m twine check dist/*
# python -m twine upload dist/*  # jeton API PyPI, jamais mot de passe dans le code
```

**Installer en mode éditable.**

```bash
python -m pip install -e .
```

---

#### Gestion des dépendances : méthodes comparées

| Outil | Points forts | Limites |
|---|---|---|
| `pip` + `venv` + `requirements.txt` | Standard, universel, simple. | Pas de verrouillage natif des transitives (sauf `pip freeze`/pip-tools). |
| `pip-tools` | `pip-compile` → verrouillage reproductible. | Outil additionnel. |
| `uv` | Très rapide, gère Python, venv, lockfile. | Écosystème plus récent. |
| `poetry` / `pdm` / `hatch` | Gestion de projet intégrée. | Conventions propres à chaque outil. |
| `pipx` | Installer des **applications** CLI isolées. | Pas pour les bibliothèques. |
| `conda` | Paquets binaires non-Python (science de données). | Écosystème séparé de PyPI. |

### Exemples pratiques

#### Diagnostic complet de l'interpréteur

```python
"""diag_interpreter.py — affiche des informations clés sur l'environnement."""
import platform
import sys
import sysconfig

print("Version          :", platform.python_version())
print("Implémentation   :", platform.python_implementation())
print("Exécutable       :", sys.executable)
print("Plateforme       :", sys.platform, "/", platform.platform())
print("Dans un venv     :", sys.prefix != sys.base_prefix)
print("site-packages    :", sysconfig.get_paths()["purelib"])
print("Mode isolé (-I)  :", bool(sys.flags.isolated))
```

Lancement : `python diag_interpreter.py`. Résultat : une ligne par information ; `Dans un venv : True` seulement si le venv est actif ou si vous lancez son interpréteur.

#### Localiser l'origine d'un module

```python
import importlib.util

def where_is(name: str) -> str:
    spec = importlib.util.find_spec(name)
    if spec is None:
        return "introuvable"
    return spec.origin or "namespace package / intégré"

for mod in ("json", "sys", "requests", "nonexistent_module_xyz"):
    print(f"{mod:<25} -> {where_is(mod)}")
```

#### Charger un fichier `.py` arbitraire comme module

```python
import importlib.util
from pathlib import Path
from types import ModuleType

def load_from_path(path: Path, name: str = "dynamic_module") -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Impossible de charger {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)     # exécute le code : fichier de confiance uniquement
    return module
```

### Cas d'utilisation réels

- **Déploiement reproductible** : `pip download` → *wheelhouse* → installation hors ligne sur serveurs isolés.
- **Outil d'administration** distribué via `pipx install monoutil` grâce à `[project.scripts]`.
- **Architecture à plugins** (`pkgutil.iter_modules` / *entry points*) pour des modules de supervision.
- **CI** : `pip check` + `pip install --require-hashes` pour détecter conflits et altérations.

### Spécificités Windows

- Lanceur **`py`** : `py -3.12 -m venv .venv`, `py -m pip …`.
- Alias du Microsoft Store pouvant masquer un vrai Python : vérifier `where python`.
- Chemins longs (> 260 caractères) : activer le support des chemins longs si nécessaire.
- Scripts du venv dans `Scripts\` ; PowerShell nécessite une politique d'exécution adaptée.
- Compilation d'extensions C : *Microsoft C++ Build Tools*.
- `PYTHONPATH` : séparateur `;`.

### Spécificités Linux

- Python système utilisé par l'OS : **ne pas le modifier** ; utiliser des venv.
- Paquets : `python3-venv`, `python3-pip`, `python3-dev` (en-têtes pour compiler).
- PEP 668 : `externally-managed-environment` → venv ou `pipx`.
- `which -a python3` et `ls -l $(which python3)` pour comprendre les liens symboliques.
- `PYTHONPATH` : séparateur `:`.

### Sécurité

1. **Typosquatting** et *dependency confusion* : vérifier le nom exact, privilégier un index unique.
2. **Verrouillage + hashes** : `--require-hashes` pour des installations vérifiables.
3. **Exécution à l'installation** : les sdists peuvent exécuter du code ; préférer `--only-binary :all:` lorsque possible.
4. **Shadowing** de modules standard par des fichiers locaux.
5. **`PYTHONPATH` / `.pth` / `sitecustomize`** : surfaces d'injection ; mode isolé `-I` pour les scripts privilégiés.
6. **Jamais de `sudo pip install`** global ; jamais de secrets dans `requirements.txt` (URL avec jeton).
7. Auditer avec des outils comme `pip-audit` (tiers) et surveiller les CVE.

### Performance

- **Cache `.pyc`** : accélère l'import ; `PYTHONDONTWRITEBYTECODE=1` le désactive (utile en conteneur).
- **Imports paresseux** : importer à l'intérieur de fonctions rarement appelées pour réduire le temps de démarrage ; mesurer avec `python -X importtime script.py`.
- Éviter les imports massifs dans `__init__.py`.
- **Wheels** > sdist : installation beaucoup plus rapide.
- `uv` accélère nettement résolution et installation.

### Alternatives

| Besoin | Standard | Alternatives |
|---|---|---|
| Environnements | `venv` | `virtualenv`, `conda`, `uv venv`, `pyenv-virtualenv` |
| Installation | `pip` | `uv pip`, `poetry`, `pdm` |
| Build | `build` + backend | `hatch`, `flit`, `poetry build` |
| Applications CLI | `pipx` | `uv tool`, conteneurs |

### Comparaisons

| Critère | `venv` | `virtualenv` | `conda` |
|---|---|---|---|
| Inclus dans Python | Oui | Non | Non |
| Gère d'autres versions de Python | Non | Oui (avec les interpréteurs installés) | Oui |
| Paquets non-Python | Non | Non | Oui |
| Vitesse de création | Bonne | Très bonne | Plus lente |

| Critère | `pip freeze` | `pip list` | `pip show` |
|---|---|---|---|
| Format réinstallable | Oui | Option `--format=freeze` | Non |
| Détail par paquet | Non | Non | Oui |
| Dépendances (Requires) | Non | Non | Oui |

### Références officielles

- Tutoriel — Modules : https://docs.python.org/3/tutorial/modules.html
- Référence — Système d'import : https://docs.python.org/3/reference/import.html
- `importlib` : https://docs.python.org/3/library/importlib.html
- `importlib.metadata` : https://docs.python.org/3/library/importlib.metadata.html
- `sys` : https://docs.python.org/3/library/sys.html
- `site` : https://docs.python.org/3/library/site.html
- `venv` : https://docs.python.org/3/library/venv.html
- Ligne de commande et environnement : https://docs.python.org/3/using/cmdline.html
- pip : https://pip.pypa.io/
- Guide de packaging : https://packaging.python.org/
- Spécification `pyproject.toml` : https://packaging.python.org/en/latest/specifications/pyproject-toml/
- Versions de Python : https://devguide.python.org/versions/

---

# Système d'exploitation, chemins et fichiers

Cette catégorie couvre l'interaction avec le système d'exploitation et le système de fichiers. On part des briques de base — `os` (interface bas niveau), `pathlib` (chemins orientés objet), `stat` (métadonnées et permissions) et les motifs de noms (`glob`, `fnmatch`) — avant d'aborder les opérations composées : copie et déplacement (`shutil`), comparaison (`filecmp`) et fichiers temporaires (`tempfile`).

## Module `os` : interagir avec le système d'exploitation

> **Note de vérification.** Ce module est rédigé à partir de la documentation officielle telle que je la connais, sans relecture en ligne pendant la rédaction. Les mentions « ajouté en 3.x » sont à confirmer sur https://docs.python.org/3/library/os.html (les pages « Changed in version » font foi). Les points dont je suis moins sûr sont marqués *(à vérifier)*.

> **Correction d'une entrée du cahier des charges.** Le cahier des charges cite `os.gethostname()`. **Cette fonction n'existe pas dans `os`.** Les équivalents réels sont `socket.gethostname()`, `platform.node()` et, sous Unix, `os.uname().nodename`. Ils sont traités dans [Informations sur le processus, l'utilisateur et la machine](#informations-sur-le-processus-lutilisateur-et-la-machine).

### Présentation

Le module `os` offre une interface **portable** vers les fonctionnalités du système d'exploitation : système de fichiers, processus, variables d'environnement, descripteurs de fichiers, informations système. Il est livré avec la stdlib (aucune installation).

Principe de conception : `os` expose d'abord un **noyau commun** (portable) puis des fonctions **spécifiques à un OS**, disponibles seulement quand l'OS les fournit. Pour savoir si une fonction existe : `hasattr(os, "fork")`.

```mermaid
flowchart TD
    OS[os] --> FS[Système de fichiers<br/>mkdir, stat, scandir, walk...]
    OS --> PATH[os.path<br/>posixpath / ntpath]
    OS --> ENV[Environnement<br/>environ, getenv, putenv]
    OS --> PROC[Processus<br/>system, popen, exec*, spawn*, fork, kill]
    OS --> FD[Descripteurs bas niveau<br/>open, read, write, pipe, dup]
    OS --> INFO[Informations<br/>name, cpu_count, getpid, uname...]
    OS --> CONF[Config Unix<br/>pathconf, sysconf, confstr]
```

> **Conseil d'architecture.** Pour du code moderne : `pathlib` pour les chemins, `subprocess` pour lancer des commandes, `shutil` pour copier/déplacer/supprimer des arborescences. `os` reste indispensable pour : `scandir`, `walk`, `environ`, `stat`, descripteurs bas niveau, `fork`/`pipe`/`dup2`, `kill`, `urandom`, informations système.

### Objectif

Savoir : manipuler fichiers et répertoires de façon fiable ; lire et modifier l'environnement ; comprendre les processus Unix (`fork`, `exec`, `pipe`, `dup2`) et leurs équivalents Windows ; écrire du code qui **détecte** et **gère** les différences d'OS.

### Installation

Aucune : module de la bibliothèque standard.

### Importation

```python
import os
import os.path                 # redondant : os.path est déjà chargé par os
from os import path, getcwd    # possible, mais préférer `os.getcwd()` pour la lisibilité
import stat                    # constantes de modes (S_IRUSR, filemode...) : utile avec os.stat/chmod
```

### Architecture et fonctionnement

#### `os.name` et sélection de l'implémentation

Au chargement, `os` importe le module natif de la plateforme (`posix` ou `nt`) et réexporte son contenu. `os.path` est `posixpath` (Linux/macOS) ou `ntpath` (Windows).

| `os.name` | Plateformes |
|---|---|
| `'posix'` | Linux, macOS, BSD… |
| `'nt'` | Windows |
| `'java'` | Jython (ancien) |

Pour distinguer Linux et macOS : `sys.platform` (`'linux'`, `'darwin'`, `'win32'`).

#### Types de chemins acceptés

La plupart des fonctions acceptent `str`, `bytes` ou tout objet implémentant `os.PathLike` (ex. `pathlib.Path`). Le type du résultat suit le type de l'argument (`str` → noms `str`, `bytes` → noms `bytes`). `os.fspath(p)` normalise en `str`/`bytes` ; `os.fsencode`/`os.fsdecode` convertissent selon l'encodage du système de fichiers (`sys.getfilesystemencoding()`).

#### Paramètres communs « avancés »

| Paramètre | Signification | Disponibilité |
|---|---|---|
| `dir_fd` | Chemin relatif à un descripteur de répertoire ouvert (évite les courses sur les chemins) | Unix ; test : `os.stat in os.supports_dir_fd` |
| `follow_symlinks` | Suivre ou non les liens symboliques | Dépend de la fonction ; test : `os.chmod in os.supports_follow_symlinks` |
| `effective_ids` | Utiliser les UID/GID effectifs (`os.access`) | Unix ; `os.access in os.supports_effective_ids` |
| chemin = descripteur (fd) | Certaines fonctions acceptent un fd à la place d'un chemin | Unix ; `os.stat in os.supports_fd` |

Les ensembles `os.supports_dir_fd`, `os.supports_fd`, `os.supports_follow_symlinks`, `os.supports_effective_ids` listent les fonctions concernées sur la plateforme courante.

#### Exceptions

Toutes les erreurs système lèvent `OSError` (alias historique : `os.error`, `IOError`, `EnvironmentError`). Python mappe `errno` vers des **sous-classes** :

| Exception | `errno` typique | Cas |
|---|---|---|
| `FileNotFoundError` | `ENOENT` | Fichier/dossier inexistant |
| `FileExistsError` | `EEXIST` | Existe déjà (`mkdir`, `O_EXCL`) |
| `PermissionError` | `EACCES`, `EPERM` | Droits insuffisants ; Windows fichier verrouillé |
| `IsADirectoryError` | `EISDIR` | Opération fichier sur un dossier |
| `NotADirectoryError` | `ENOTDIR` | Opération dossier sur un fichier |
| `InterruptedError` | `EINTR` | Appel interrompu par un signal (rare depuis 3.5, PEP 475) |
| `BlockingIOError` | `EAGAIN` | Opération non bloquante impossible |
| `ChildProcessError` | `ECHILD` | `wait` sans enfant |
| `ProcessLookupError` | `ESRCH` | `kill` d'un pid inexistant |

Attributs de l'exception : `errno`, `strerror`, `filename`, `filename2` ; Windows aussi `winerror`. Autres erreurs sans sous-classe dédiée : `OSError` avec `errno.ENOTEMPTY` (dossier non vide), `errno.EXDEV` (déplacement entre systèmes de fichiers), `errno.ENOSPC` (disque plein).

```python
import errno, os
try:
    os.rmdir("dossier_non_vide")
except OSError as exc:
    if exc.errno == errno.ENOTEMPTY:
        print("Le dossier n'est pas vide")
    else:
        raise
```

### API complète et inventaire

> Inventaire des API **publiques documentées** (Linux = Unix seulement, Windows = Windows seulement, sinon portable). Les entrées en **gras** sont traitées individuellement dans la rubrique [Explication individuelle de chaque API](#explication-individuelle-de-chaque-api-os).

#### Répertoires et fichiers

| API | Résumé |
|---|---|
| **`getcwd()`**, `getcwdb()` | Répertoire courant (`str`/`bytes`) |
| **`chdir()`**, `fchdir()` Linux | Changer de répertoire |
| **`listdir()`** | Noms du contenu d'un répertoire |
| **`scandir()`**, `DirEntry` | Itérateur d'entrées avec métadonnées en cache |
| **`mkdir()`**, **`makedirs()`** | Créer un répertoire / une arborescence |
| **`rmdir()`**, **`removedirs()`** | Supprimer un répertoire vide / élaguer |
| **`remove()`**, **`unlink()`** | Supprimer un fichier |
| **`rename()`**, `renames()`, **`replace()`** | Renommer / déplacer |
| **`stat()`**, **`lstat()`**, `fstat()`, `stat_result` | Métadonnées |
| **`chmod()`**, `fchmod()` Linux, `lchmod()` | Droits |
| **`chown()`** Linux, `fchown()` Linux, `lchown()` Linux | Propriétaire |
| **`umask()`** | Masque de création |
| **`access()`** | Test de droits (avec limites) |
| **`walk()`**, **`fwalk()`** Linux | Parcours récursif |
| `link()`, `symlink()`, `readlink()` | Liens durs / symboliques |
| `truncate()`, `utime()`, `mkfifo()` Linux, `mknod()` Linux, `statvfs()` Linux | Divers |
| `startfile()` Windows | Ouvrir avec l'application associée |
| `add_dll_directory()` Windows (3.8) | Chemins de recherche de DLL |
| `listdrives()`, `listmounts()`, `listvolumes()` Windows (3.12) | Énumérer lecteurs/volumes |

#### Environnement

`environ`, `environb` Linux, **`getenv()`**, `getenvb()` Linux, **`putenv()`**, **`unsetenv()`**, `get_exec_path()`.

#### Processus

**`system()`**, **`popen()`**, **`execl/execle/execlp/execlpe/execv/execve/execvp/execvpe`**, **`spawnl/spawnle/spawnlp/spawnlpe/spawnv/spawnve/spawnvp/spawnvpe`** (+ constantes `P_WAIT`, `P_NOWAIT`, `P_NOWAITO`, `P_DETACH` Windows, `P_OVERLAY` Windows), `posix_spawn()`/`posix_spawnp()` Linux (3.8), **`fork()`** Linux, `forkpty()` Linux, **`kill()`**, `killpg()` Linux, `wait()`, `waitpid()`, `waitstatus_to_exitcode()` (3.9), `_exit()`, `abort()`, `times()`, `nice()` Linux, `pidfd_open()` Linux (3.9, Linux), **`getpid()`**, **`getppid()`**.

#### Descripteurs de fichiers

**`open()`**, **`close()`**, **`read()`**, **`write()`**, **`pipe()`**, `pipe2()` Linux, **`dup()`**, **`dup2()`**, `fdopen()`, `closerange()`, `lseek()` (+ `SEEK_SET/CUR/END`), `fsync()`, `fdatasync()` Linux, `ftruncate()`, `isatty()`, `get_inheritable()`, `set_inheritable()`, `get_blocking()`, `set_blocking()`, `sendfile()` Linux, `copy_file_range()` Linux (3.8, Linux), `memfd_create()` Linux (3.8, Linux), `eventfd()` Linux (3.10, Linux).

Drapeaux de `os.open` : `O_RDONLY`, `O_WRONLY`, `O_RDWR`, `O_APPEND`, `O_CREAT`, `O_EXCL`, `O_TRUNC` (portables) ; Windows `O_BINARY`, `O_TEXT`, `O_NOINHERIT`, `O_TEMPORARY`, `O_RANDOM`, `O_SEQUENTIAL`, `O_SHORT_LIVED` ; Linux `O_NONBLOCK`, `O_SYNC`, `O_DSYNC`, `O_NOFOLLOW`, `O_DIRECTORY`, `O_CLOEXEC`, `O_NOCTTY`, `O_DIRECT`, etc.

#### Constantes et informations

`name`, `sep`, `altsep`, `extsep`, `pathsep`, `linesep`, `curdir`, `pardir`, `defpath`, `devnull`, `cpu_count()`, `process_cpu_count()` (3.13), `sched_getaffinity()` Linux (Linux), `uname()` Linux, `getloadavg()` Linux, `urandom()`, `strerror()`, `sync()` Linux, `terminal_size`, `get_terminal_size()`, `ctermid()` Linux, `ttyname()` Linux, `login_tty()` Linux (3.11).

#### Identité (Linux)

`getuid()`, `geteuid()`, `getgid()`, `getegid()`, `getgroups()`, `setuid()`, `setgid()`, `setgroups()`, `getpgid()`, `setsid()`… ; portable : **`getlogin()`**.

#### Configuration (Linux)

**`pathconf()`**, `fpathconf()`, `pathconf_names`, **`sysconf()`**, `sysconf_names`, **`confstr()`**, `confstr_names`.

#### Utilitaires de chemin et de types

`fspath()`, `fsencode()`, `fsdecode()`, `PathLike`, `get_exec_path()`, `DirEntry`, `stat_result`, `terminal_size`.

#### `os.path` (module imbriqué)

| Groupe | Fonctions |
|---|---|
| Décomposition | `basename`, `dirname`, `split`, `splitext`, `splitdrive`, `splitroot` (3.12) |
| Composition | `join`, `expanduser`, `expandvars`, `normpath`, `normcase` |
| Absolu/relatif | `abspath`, `realpath` (`strict` 3.10), `relpath`, `isabs`, `commonpath`, `commonprefix` |
| Tests | `exists`, `lexists`, `isfile`, `isdir`, `islink`, `ismount`, `isjunction` (3.12), `samefile`, `sameopenfile`, `samestat`, `isreserved` Windows (3.13, à vérifier), `isdevdrive` (3.12 Windows ; 3.13 toutes plateformes) |
| Métadonnées | `getsize`, `getatime`, `getmtime`, `getctime` |
| Constantes | `sep`, `altsep`, `extsep`, `pathsep`, `curdir`, `pardir`, `defpath`, `devnull`, `supports_unicode_filenames` |

### Explication individuelle de chaque API {#explication-individuelle-de-chaque-api-os}

> Format : **Description · Syntaxe · Paramètres · Retour · Exceptions · Windows vs Linux · Exemples · Erreurs fréquentes · Quand l'utiliser.**

#### Répertoire courant

##### `os.getcwd()`

- **Description.** Retourne le répertoire de travail courant du **processus**.
- **Syntaxe.** `os.getcwd() -> str` (variante `os.getcwdb() -> bytes`)
- **Paramètres.** Aucun.
- **Exceptions.** `FileNotFoundError` si le répertoire courant a été supprimé (Linux) ; `OSError`.
- **Windows vs Linux.** Windows chemin avec lettre de lecteur et `\` ; Linux chemin POSIX.

```python
import os
print(os.getcwd())            # débutant
```

**Erreurs fréquentes.** Croire que `getcwd()` est le dossier **du script** : c'est le dossier d'où il est *lancé*. Pour le dossier du script : `os.path.dirname(os.path.abspath(__file__))` (ou `Path(__file__).resolve().parent`).

**Quand l'utiliser.** Journaliser/diagnostiquer ; résoudre des chemins relatifs ; à éviter comme dépendance implicite dans une bibliothèque.

##### `os.chdir(path)`

- **Description.** Change le répertoire courant **de tout le processus** (tous les threads !).
- **Paramètres.** `path` : `str | bytes | PathLike` (Linux aussi un fd ouvert sur un répertoire, 3.3+).
- **Retour.** `None`.
- **Exceptions.** `FileNotFoundError`, `NotADirectoryError`, `PermissionError`.
- **Windows vs Linux.** Windows chaque lecteur a un répertoire courant « mémorisé » via variables spéciales `=C:` ; changer de lecteur via `chdir("D:\\")` fonctionne, pas besoin de commande `D:`.

```python
import os
from contextlib import contextmanager

@contextmanager
def pushd(new_dir):
    """Change temporairement de répertoire, puis restaure (même en cas d'erreur)."""
    previous = os.getcwd()
    os.chdir(new_dir)
    try:
        yield
    finally:
        os.chdir(previous)

with pushd("/tmp" if os.name == "posix" else "C:\\Windows"):
    print(os.getcwd())
```

> Depuis Python 3.11, `contextlib.chdir(path)` fait exactement cela.

**Erreurs fréquentes.** `chdir` dans du code multi-threadé (état global partagé) ; oublier de restaurer. **Préférer** passer des chemins absolus ou `cwd=` à `subprocess`.

#### Lister un répertoire

##### `os.listdir(path='.')`

- **Retour.** `list[str]` (ou `list[bytes]` si `path` est `bytes`), **ordre arbitraire**, sans `.` ni `..`. Les entrées sont des **noms**, pas des chemins.
- **Exceptions.** `FileNotFoundError`, `NotADirectoryError`, `PermissionError`.
- **Windows vs Linux.** Windows l'ordre est souvent alphabétique par hasard du système de fichiers (non garanti) ; Linux dépend du FS.

```python
import os
for name in sorted(os.listdir(".")):          # sorted() : ordre déterministe
    full = os.path.join(".", name)            # reconstituer le chemin
    kind = "dossier" if os.path.isdir(full) else "fichier"
    print(f"{kind:8} {name}")
```

**Erreurs fréquentes.** Oublier `os.path.join` (utiliser `name` seul hors du CWD) ; supposer un ordre ; appels `isdir` coûteux (un `stat` par entrée) → préférer `scandir`.

##### `os.scandir(path='.')` et `os.DirEntry`

- **Description.** Itérateur paresseux d'objets `DirEntry` ; plus rapide que `listdir` + `stat` car il réutilise les informations fournies par l'OS. Supporte le protocole de gestionnaire de contexte (3.6+) pour libérer le descripteur.
- **Retour.** Un itérateur de `DirEntry` (fermer avec `with` ou `.close()`).

Attributs et méthodes de `DirEntry` :

| Membre | Description | Remarque OS |
|---|---|---|
| `name` | Nom de base | |
| `path` | `path` passé à `scandir` + `name` | Absolu si `scandir` reçoit un chemin absolu |
| `inode()` | Numéro d'inode | Windows un appel système requis ; Linux gratuit |
| `is_dir(*, follow_symlinks=True)` | Est un dossier | Généralement sans appel système |
| `is_file(*, follow_symlinks=True)` | Est un fichier | |
| `is_symlink()` | Est un lien symbolique | |
| `is_junction()` (3.12) | Est une jonction Windows | `False` ailleurs |
| `stat(*, follow_symlinks=True)` | `stat_result` | Windows appel système avec `follow_symlinks=False` inutile ; `st_ino`, `st_dev`, `st_nlink` valent 0 dans le résultat mis en cache Windows |

```python
import os

def largest_files(root: str, count: int = 5) -> list[tuple[int, str]]:
    """Retourne les `count` plus gros fichiers directement dans `root`."""
    sizes: list[tuple[int, str]] = []
    with os.scandir(root) as entries:                 # fermeture garantie
        for entry in entries:
            try:
                if entry.is_file(follow_symlinks=False):
                    sizes.append((entry.stat(follow_symlinks=False).st_size, entry.path))
            except OSError as exc:                     # fichier disparu / droits
                print(f"ignoré : {entry.path} ({exc})")
    return sorted(sizes, reverse=True)[:count]

print(largest_files("."))
```

**Erreurs fréquentes.** Ne pas fermer l'itérateur (avertissement `ResourceWarning`) ; réutiliser des `DirEntry` longtemps (infos périmées) ; ne pas gérer les `OSError` par entrée (fichiers supprimés pendant le parcours).

#### Créer / supprimer

##### `os.mkdir(path, mode=0o777, *, dir_fd=None)`

- Crée **un** répertoire. `mode` est filtré par `umask` (Linux) ; Windows ignoré (sauf 3.13 : `0o700` restreint l'accès *(à vérifier)*).
- **Exceptions.** `FileExistsError`, `FileNotFoundError` (parent absent), `PermissionError`.

```python
import os
try:
    os.mkdir("rapport")
except FileExistsError:
    print("déjà là")
```

##### `os.makedirs(name, mode=0o777, exist_ok=False)`

- Crée aussi les parents. Depuis 3.7, `mode` ne s'applique **qu'au dernier** niveau (les parents reçoivent le mode par défaut).
- `exist_ok=True` : pas d'erreur si le répertoire existe ; `FileExistsError` si l'existant n'est **pas** un répertoire.

```python
os.makedirs("data/2025/logs", exist_ok=True)       # idempotent : recommandé
os.makedirs("secret/keys", mode=0o700, exist_ok=True)  # Linux : droits restreints sur le dernier niveau
```

**Erreurs fréquentes.** Oublier `exist_ok=True` dans un script relançable ; espérer que `mode` s'applique à tous les parents.

##### `os.rmdir(path, *, dir_fd=None)`

Supprime un répertoire **vide**. `OSError` (`ENOTEMPTY`) sinon. Pour un répertoire plein : `shutil.rmtree` ([module associé](#module-shutil--copier-déplacer-et-archiver)).

##### `os.removedirs(name)`

Supprime le répertoire **puis tous ses parents devenus vides**, jusqu'à la première erreur (ignorée pour les parents).

```python
os.makedirs("a/b/c")
os.removedirs("a/b/c")      # supprime c, puis b, puis a
```

##### `os.remove(path, *, dir_fd=None)` et `os.unlink(path, *, dir_fd=None)`

Deux noms pour la **même** fonction : supprime un fichier (ou un lien).

- **Exceptions.** `FileNotFoundError` ; `IsADirectoryError` (Linux) ou `PermissionError` (Windows) si c'est un dossier.
- **Windows vs Linux.** Windows impossible de supprimer un fichier **ouvert** par un autre processus (`PermissionError`, `WinError 32`) ; Linux la suppression réussit (le nom disparaît, les données persistent tant que le fichier est ouvert).

```python
import contextlib, os
with contextlib.suppress(FileNotFoundError):    # suppression « si existe », sans course
    os.remove("temp.txt")
```

**Erreur fréquente.** Écrire `if os.path.exists(p): os.remove(p)` → condition de course (TOCTOU). Capturer l'exception est plus sûr.

#### Renommer / remplacer

##### `os.rename(src, dst, *, src_dir_fd=None, dst_dir_fd=None)`

- Linux : si `dst` est un fichier existant, il est **remplacé silencieusement** (atomique) ; Windows `FileExistsError`.
- Échoue entre systèmes de fichiers/lecteurs différents (`OSError`, `EXDEV`) ; utiliser `shutil.move`.

##### `os.replace(src, dst, *, src_dir_fd=None, dst_dir_fd=None)`

Comme `rename`, mais **remplace** `dst` sur toutes les plateformes. À préférer pour les écritures atomiques.

##### `os.renames(old, new)`

Renomme en créant les répertoires intermédiaires de `new` et élague les répertoires vides de `old`.

#### Métadonnées

##### `os.stat(path, *, dir_fd=None, follow_symlinks=True)` / `os.lstat(path)`

- `lstat` = `stat(..., follow_symlinks=False)` : décrit le **lien** lui-même.
- **Retour.** `os.stat_result` (tuple nommé).

Attributs de `stat_result` :

| Attribut | Signification | OS |
|---|---|---|
| `st_mode` | Type + permissions (analyser avec le module `stat`) | tous |
| `st_ino` | Inode / identifiant de fichier | tous (Windows : index de fichier) |
| `st_dev` | Identifiant du périphérique | tous |
| `st_nlink` | Nombre de liens durs | tous |
| `st_uid`, `st_gid` | Propriétaire/groupe | Linux (Windows : toujours 0) |
| `st_size` | Taille en octets | tous |
| `st_atime`, `st_mtime` | Accès / modification (secondes, `float`) | tous |
| `st_ctime` | Linux : changement de métadonnées ; Windows : création | Attention sémantique différente |
| `st_atime_ns`, `st_mtime_ns`, `st_ctime_ns` | Idem en nanosecondes (`int`) | tous |
| `st_birthtime` | Date de création | macOS BSD ; Windows depuis 3.12 |
| `st_blocks`, `st_blksize`, `st_rdev`, `st_flags` | Divers | Linux/macOS (selon disponibilité) |
| `st_file_attributes`, `st_reparse_tag` | Attributs Windows | Windows |

```python
import os, stat, datetime

info = os.stat("doc.txt")
print("Type/droits :", stat.filemode(info.st_mode))        # ex. '-rw-r--r--'
print("Taille      :", info.st_size, "octets")
modified = datetime.datetime.fromtimestamp(info.st_mtime)
print("Modifié le  :", modified.isoformat(timespec="seconds"))
print("Est un dossier ?", stat.S_ISDIR(info.st_mode))
```

**Exceptions.** `FileNotFoundError`, `PermissionError`.
**Erreurs fréquentes.** Confondre `st_ctime` (création sous Windows, changement de métadonnées sous Linux) ; comparer des `float` pour détecter une modification (préférer `*_ns`).

##### `os.chmod(path, mode, *, dir_fd=None, follow_symlinks=True)`

- `mode` : entier (`0o644`) ou combinaison de constantes `stat.S_I*`.
- Windows : **seul** le drapeau lecture seule est honoré (`S_IWRITE` présent ou non) ; les bits de groupe/autres n'ont **aucun effet** (utiliser `icacls` ou les ACL via `pywin32`, volet « Administration Windows » (à venir)).
- Linux : effet complet. `follow_symlinks=False` : disponible selon plateforme (`os.chmod in os.supports_follow_symlinks`).

```python
import os, stat
os.chmod("script.sh", stat.S_IRWXU | stat.S_IRGRP | stat.S_IXGRP)   # 0o750
mode = stat.S_IMODE(os.stat("script.sh").st_mode)
print(oct(mode))
```

 Ne jamais créer un fichier avec des droits larges puis les restreindre ensuite : créer directement avec les bons droits (`os.open(..., 0o600)`).

##### `os.chown(path, uid, gid, *, dir_fd=None, follow_symlinks=True)` Linux

- `-1` pour laisser `uid` ou `gid` inchangé. Nécessite généralement les privilèges root. **N'existe pas sous Windows** (`AttributeError`).
- Pour utiliser des **noms** : `shutil.chown(path, user="alice", group="staff")` ([module associé](#module-shutil--copier-déplacer-et-archiver)).

```python
if hasattr(os, "chown"):
    os.chown("fichier", 1000, -1)       # change seulement le propriétaire
```

##### `os.umask(mask)`

- Définit le masque de création et **retourne l'ancien**. Pas de lecture sans modification : idiome « set puis restore ».
- Bits **retirés** des modes demandés : `0o022` → fichier `0o666` devient `0o644`.
- État global au processus : non thread-safe.

```python
import os
previous = os.umask(0o077)       # sécurité : nouveaux fichiers privés
try:
    fd = os.open("prive.txt", os.O_WRONLY | os.O_CREAT | getattr(os, "O_BINARY", 0), 0o666)
    os.close(fd)                 # Linux : fichier créé en 0o600
finally:
    os.umask(previous)
```

Windows : `umask` existe mais son effet se limite au bit lecture seule.

##### `os.access(path, mode, *, dir_fd=None, effective_ids=False, follow_symlinks=True)`

- `mode` : `os.F_OK` (existe), `os.R_OK`, `os.W_OK`, `os.X_OK` (combinables avec `|`). Retourne `bool`, **sans lever** d'exception d'accès.
- Utilise les UID/GID **réels** (sauf `effective_ids=True` Linux).
- Windows : `X_OK` est toujours vrai pour tout fichier existant ; `W_OK` ne regarde que l'attribut lecture seule, **pas** les ACL.
- **Ne pas l'utiliser pour des contrôles de sécurité** : faille TOCTOU (le fichier peut changer entre `access` et `open`). Faire l'opération et gérer `PermissionError`.

```python
if os.access("config.ini", os.R_OK | os.W_OK):     # indication, pas garantie
    print("probablement lisible et modifiable")
```

#### Parcours : `os.walk`, `os.fwalk`

##### `os.walk(top, topdown=True, onerror=None, followlinks=False)`

- Générateur de tuples `(dirpath, dirnames, filenames)`.
- `topdown=True` : on peut **élaguer** en modifiant `dirnames` **en place** (`dirnames[:] = ...`).
- `onerror` : fonction appelée avec l'`OSError` ; **par défaut les erreurs sont ignorées**.
- `followlinks=False` : ne descend pas dans les liens vers dossiers (évite les boucles). Les liens vers dossiers apparaissent dans `dirnames`.
- Ne pas changer de répertoire courant pendant le parcours si `top` est relatif.

```python
import os

EXCLUDED = {".git", "node_modules", "__pycache__"}

def report_errors(error: OSError) -> None:
    print(f"! {error.filename}: {error.strerror}")

def find_by_extension(root: str, extension: str) -> list[str]:
    matches: list[str] = []
    for dirpath, dirnames, filenames in os.walk(root, onerror=report_errors):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDED]   # élagage en place
        for filename in filenames:
            if filename.lower().endswith(extension):
                matches.append(os.path.join(dirpath, filename))
    return matches

print(find_by_extension(".", ".py"))
```

**Erreurs fréquentes.** `dirnames = [...]` (réaffectation sans effet sur le parcours) ; croire que les erreurs sont signalées sans `onerror` ; ne pas traiter les liens symboliques de fichiers.

##### `os.fwalk(top='.', topdown=True, onerror=None, *, follow_symlinks=False, dir_fd=None)` Linux

Variante basée sur descripteurs : 4-uplet `(dirpath, dirnames, filenames, dirfd)`. Plus rapide et **résistante aux courses** (opère via `dir_fd`). Absente sous Windows.

```python
if hasattr(os, "fwalk"):
    for root, dirs, files, rootfd in os.fwalk("."):
        total = sum(os.stat(f, dir_fd=rootfd, follow_symlinks=False).st_size for f in files)
        print(root, total)
```

#### Environnement

##### `os.environ`

- Objet de type `MutableMapping` : clés/valeurs **`str`** (Linux : `os.environb` en `bytes`).
- Windows : les noms sont **insensibles à la casse** (convertis en majuscules dans `environ`) ; Linux sensibles.
- Affecter `os.environ["X"] = "1"` appelle `putenv` et **est hérité par les processus enfants** (pas par le shell parent).
- Les valeurs doivent être des `str` : `os.environ["N"] = 5` → `TypeError`.

```python
import os
os.environ["APP_MODE"] = "test"
print(os.environ.get("APP_MODE"))
del os.environ["APP_MODE"]                 # appelle unsetenv
print("PATH" in os.environ)
```

##### `os.getenv(key, default=None)`

Équivalent de `os.environ.get(key, default)`. ne pas journaliser des variables contenant des secrets.

```python
port = int(os.getenv("PORT", "8000"))          # toujours convertir : c'est une str
debug = os.getenv("DEBUG", "0").lower() in {"1", "true", "yes"}
```

##### `os.putenv(key, value)` / `os.unsetenv(key)`

Agissent sur l'environnement **du processus (niveau C)** mais **ne mettent pas à jour `os.environ`**. Préférer l'affectation dans `os.environ` / `del os.environ[...]`.
`unsetenv` n'est pas disponible sur toutes les plateformes ; vérifier avec `hasattr`.

```python
os.putenv("DEMO", "1")
print(os.environ.get("DEMO"))      # None : os.environ n'a pas été mis à jour
```

**Erreurs fréquentes.** Penser que modifier `os.environ` change l'environnement du shell parent (jamais) ; stocker autre chose qu'une `str`.

#### Exécuter des commandes et gérer les processus

##### `os.system(command)`

- Exécute une **chaîne** via le shell du système (Linux `/bin/sh`, Windows `cmd.exe`). La sortie va directement sur la sortie standard du processus.
- **Retour.** Windows code de retour du shell ; Linux **statut d'attente encodé** (code de sortie × 256 + signal) : décoder avec `os.waitstatus_to_exitcode(status)` (3.9+, Unix).
- **Injection de commandes** si la chaîne contient une entrée non fiable. **Préférer `subprocess.run([...])`** (volet « Processus et commandes » (à venir)).

```python
import os
status = os.system("echo bonjour")
if os.name == "posix":
    print("code :", os.waitstatus_to_exitcode(status))
else:
    print("code :", status)
```

##### `os.popen(cmd, mode='r', buffering=-1)`

Lance une commande shell et retourne un objet fichier pour lire sa sortie (ou écrire son entrée). `close()` retourne `None` si succès, sinon le statut. Implémenté au-dessus de `subprocess`. **Obsolète en pratique** : utiliser `subprocess.run(..., capture_output=True, text=True)`.

```python
with os.popen("echo test") as pipe:
    output = pipe.read()
print(output.strip())
```

##### `os.exec*` — remplacer le processus courant

Famille : `execl`, `execle`, `execlp`, `execlpe`, `execv`, `execve`, `execvp`, `execvpe`.

| Lettre | Signification |
|---|---|
| `l` | arguments passés **l**istés (`execl(path, arg0, arg1, ...)`) |
| `v` | arguments dans une séquence (**v**ecteur) |
| `p` | cherche le programme dans `PATH` |
| `e` | un dictionnaire d'**e**nvironnement est fourni |

- **Retour.** **Aucun** : en cas de succès le code Python est remplacé ; en cas d'échec `OSError`.
- `argv[0]` est par convention le nom du programme.
- Windows : pas de vrai remplacement : un nouveau processus est créé et le courant se termine ; les arguments **ne sont pas protégés** (espaces/guillemets → à échapper manuellement).
- Vider les tampons (`sys.stdout.flush()`) avant `exec`.

```python
import os, sys
sys.stdout.flush()
if os.name == "posix":
    os.execvp("ls", ["ls", "-l", "/tmp"])           # ne revient jamais
else:
    os.execv(sys.executable, [sys.executable, "-c", "print(1)"])
```

##### `os.spawn*` — lancer un processus

Famille : `spawnl`, `spawnle`, `spawnlp`, `spawnlpe`, `spawnv`, `spawnve`, `spawnvp`, `spawnvpe` (les variantes `p` Linux uniquement).
Premier argument : `mode`.

| Mode | Effet |
|---|---|
| `os.P_WAIT` | Attend ; retourne le **code de sortie** |
| `os.P_NOWAIT` | Retourne tout de suite : Linux pid ; Windows *handle* de processus |
| `os.P_NOWAITO` | Comme `P_NOWAIT`, sans possibilité d'attendre ensuite |
| `os.P_DETACH` Windows | Détaché de la console |
| `os.P_OVERLAY` Windows | Comme `exec*` |

```python
import os, sys
code = os.spawnv(os.P_WAIT, sys.executable, [sys.executable, "-c", "print('ok')"])
print("code de sortie :", code)
```

 Windows les arguments avec espaces **ne sont pas** quotés automatiquement ; `subprocess` le fait correctement. `posix_spawn()` (Linux, 3.8) est une alternative bas niveau, rapide.

##### `os.fork()` Linux

- Duplique le processus. Retourne `0` dans l'**enfant**, le **pid de l'enfant** dans le parent. **Inexistant sous Windows.**
- Depuis 3.12, un `DeprecationWarning` est émis si le processus a plusieurs threads (danger de verrous copiés dans un état incohérent). macOS `fork` + frameworks système = instable.
- Le parent doit `wait`/`waitpid` pour éviter les **zombies**.

```python
import os

r, w = os.pipe()                       # canal parent <- enfant
pid = os.fork()
if pid == 0:                           # === code de l'enfant ===
    os.close(r)
    os.write(w, "bonjour du fils".encode())
    os.close(w)
    os._exit(0)                        # _exit : ne lance pas les nettoyages du parent
else:                                  # === code du parent ===
    os.close(w)
    message = os.read(r, 1024)
    os.close(r)
    _, status = os.waitpid(pid, 0)
    print(message.decode(), "| code :", os.waitstatus_to_exitcode(status))
```

**Erreurs fréquentes.** Oublier de fermer les extrémités inutilisées du pipe (le lecteur ne voit jamais EOF) ; utiliser `sys.exit()` dans l'enfant (exécute les nettoyages du parent) → `os._exit`.

##### `os.kill(pid, sig)`

- Linux : envoie un signal (`signal.SIGTERM`, `SIGKILL`, `SIGINT`…). `sig=0` **teste** l'existence/le droit sans rien envoyer.
- Windows : seuls `signal.CTRL_C_EVENT` et `CTRL_BREAK_EVENT` sont de vrais événements console ; **toute autre valeur** termine le processus (`TerminateProcess`) avec ce code de sortie. ne pas utiliser `sig=0` pour tester un pid sous Windows ; utiliser `psutil.pid_exists` (volet « Bibliothèques réseau externes » (à venir)).
- **Exceptions.** `ProcessLookupError`, `PermissionError`.

```python
import os, signal
try:
    os.kill(12345, signal.SIGTERM)       # Linux ; Windows SIGTERM existe dans signal mais termine brutalement
except ProcessLookupError:
    print("processus inexistant")
except PermissionError:
    print("pas le droit")
```

 Un pid peut être **réutilisé** : vérifier l'identité du processus (nom, heure de création via `psutil`) avant de le tuer.

##### `os.getpid()` / `os.getppid()`

pid du processus courant / de son parent. Windows le parent peut être terminé et son pid réutilisé.

```python
print("moi :", os.getpid(), "| parent :", os.getppid())
```

#### Informations sur le processus, l'utilisateur et la machine

##### `os.getuid()`, `getgid()`, `getgroups()` Linux

UID/GID réels (et `geteuid()`/`getegid()` pour les effectifs). `getgroups()` retourne la liste des GID supplémentaires. **Absents sous Windows** (`AttributeError`) : pour Windows, voir volet « Administration Windows » (à venir) (`getpass.getuser()`, `pywin32`).

```python
if hasattr(os, "getuid"):
    print("root ?", os.geteuid() == 0)
```

##### `os.getlogin()`

Nom de l'utilisateur **connecté au terminal de contrôle**. Peut lever `OSError` (cron, systemd, conteneur, pas de TTY). **Préférer `getpass.getuser()`** (variables d'environnement `LOGNAME`, `USER`… puis base `pwd`).

```python
import getpass, os
try:
    user = os.getlogin()
except OSError:
    user = getpass.getuser()
```

##### Nom de la machine (remplace l'entrée `os.gethostname()` inexistante)

```python
import os, platform, socket
print(socket.gethostname())       # portable, recommandé
print(platform.node())            # portable
if hasattr(os, "uname"):          # Linux/macOS
    print(os.uname().nodename)
```

##### `os.uname()` Linux/macOS

Retourne `(sysname, nodename, release, version, machine)` (attributs nommés). Équivalent portable : `platform.uname()`.

##### `os.cpu_count()`

Nombre de **CPU logiques** de la machine, ou `None` si indéterminé. Ne tient **pas compte** des quotas cgroup (conteneurs) ni nécessairement des affinités.

- `os.process_cpu_count()` (3.13) : nombre de CPU *utilisables* par le processus (tient compte de l'affinité ; paramétrable via `PYTHON_CPU_COUNT` / `-X cpu_count`).
- Linux : `len(os.sched_getaffinity(0))` : CPU autorisés pour ce processus.

```python
workers = os.process_cpu_count() if hasattr(os, "process_cpu_count") else os.cpu_count()
print("workers :", workers or 1)
```

##### `os.strerror(code)`

Message système pour un code `errno`. `os.strerror(2)` → `'No such file or directory'` (Windows : message localisé/spécifique possible).

##### `os.sync()` Linux

Demande au noyau d'écrire tous les tampons disque. Pour un seul fichier : `os.fsync(fd)`. Pour garantir la durabilité, `fsync` aussi sur le répertoire parent après un `replace` (Linux).

##### `os.terminal_size` et `os.get_terminal_size(fd=STDOUT_FILENO)`

`terminal_size` est un tuple nommé `(columns, lines)` (on peut le construire : `os.terminal_size((80, 24))`). `get_terminal_size()` interroge le terminal et lève `OSError` s'il n'y en a pas (sortie redirigée). **Préférer `shutil.get_terminal_size(fallback=(80, 24))`**, qui gère aussi `COLUMNS`/`LINES` et les cas sans terminal.

```python
import os, shutil
try:
    size = os.get_terminal_size()
except OSError:
    size = shutil.get_terminal_size(fallback=(80, 24))
print(size.columns, "x", size.lines)
```

##### `os.pathconf(path, name)`, `os.sysconf(name)`, `os.confstr(name)` Linux

Interrogation de la configuration POSIX. Les noms valides sont dans `os.pathconf_names`, `os.sysconf_names`, `os.confstr_names`.

```python
if hasattr(os, "sysconf"):
    print("taille de page :", os.sysconf("SC_PAGE_SIZE"))
    print("CPU en ligne   :", os.sysconf("SC_NPROCESSORS_ONLN"))   # peut ne pas exister partout
    print("PATH standard  :", os.confstr("CS_PATH"))
    print("nom max        :", os.pathconf(".", "PC_NAME_MAX"))
```

Exceptions : `ValueError` (nom inconnu), `OSError`. **Absentes sous Windows.**

#### Descripteurs de fichiers bas niveau

Un **descripteur** (fd) est un entier identifiant un fichier ouvert pour le processus : `0` stdin, `1` stdout, `2` stderr.

##### `os.open(path, flags, mode=0o777, *, dir_fd=None)`

- Retourne un fd `int` (**non héritable** par défaut, 3.4+).
- `mode` : droits à la création (filtrés par `umask`).
- Windows : **Ajouter `os.O_BINARY`** (sinon traduction de fins de ligne, corruption de données binaires) : `getattr(os, "O_BINARY", 0)` rend le code portable.
- `O_CREAT | O_EXCL` crée atomiquement et **échoue si le fichier existe** (protection contre les liens symboliques pré-placés).

```python
import os

flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
fd = os.open("nouveau.bin", flags, 0o600)
try:
    written = os.write(fd, b"\x00\x01\x02")
    print("octets écrits :", written)
finally:
    os.close(fd)
```

**Exceptions.** `FileExistsError` (`O_EXCL`), `FileNotFoundError`, `PermissionError`.

##### `os.close(fd)`

Ferme le fd. Fermer deux fois → `OSError (EBADF)`. Ne pas mélanger `os.close(fd)` et un objet fichier construit sur le même fd.

##### `os.read(fd, n)`

Lit **jusqu'à** `n` octets (peut en retourner moins !). Retourne `b''` à la fin du fichier (EOF). Sur pipe/socket non bloquants : `BlockingIOError`.

```python
def read_all(fd: int, chunk: int = 65536) -> bytes:
    parts = []
    while True:
        data = os.read(fd, chunk)
        if not data:
            break
        parts.append(data)
    return b"".join(parts)
```

##### `os.write(fd, data)`

Écrit des **octets** (`bytes`-like) ; retourne le **nombre d'octets réellement écrits** (peut être inférieur à `len(data)` sur pipes/sockets) → boucler.

```python
def write_all(fd: int, data: bytes) -> None:
    view = memoryview(data)
    while view:
        written = os.write(fd, view)
        view = view[written:]
```

##### `os.pipe()`

Retourne `(read_fd, write_fd)`. Capacité limitée : écrire sans lire peut **bloquer**. Linux `os.pipe2(flags)` avec `O_NONBLOCK`/`O_CLOEXEC`. Exemple complet en [Exécuter des commandes et gérer les processus](#exécuter-des-commandes-et-gérer-les-processus) (`fork`).

##### `os.dup(fd)` / `os.dup2(fd, fd2, inheritable=True)`

`dup` retourne un nouveau fd sur le même fichier ouvert. `dup2` fait de `fd2` une copie de `fd` (fermant d'abord `fd2` s'il est ouvert) : base de la **redirection**.

```python
import os, sys

sys.stdout.flush()
saved_stdout = os.dup(1)                                   # sauvegarde de stdout
file_fd = os.open("sortie.txt",
                  os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_BINARY", 0), 0o644)
os.dup2(file_fd, 1)                                        # stdout -> fichier
os.close(file_fd)
os.system("echo ecrit dans le fichier")                    # la sortie du processus enfant va dans le fichier
os.dup2(saved_stdout, 1)                                   # restauration
os.close(saved_stdout)
print("de retour sur la console")
```

#### Constantes de plateforme

| Constante | Windows | Linux | Usage |
|---|---|---|---|
| `os.name` | `'nt'` | `'posix'` | Famille d'OS |
| `os.sep` | `\` | `/` | Séparateur de chemin |
| `os.altsep` | `/` | `None` | Séparateur alternatif |
| `os.extsep` | `.` | `.` | Séparateur d'extension |
| `os.pathsep` | `;` | `:` | Séparateur dans `PATH` |
| `os.linesep` | `\r\n` | `\n` | Fin de ligne native (Attention ne pas l'utiliser en mode texte : `open()` traduit déjà `\n`) |
| `os.devnull` | `'nul'` | `'/dev/null'` | Poubelle |
| `os.curdir`, `os.pardir` | `.`, `..` | idem | |
| `os.defpath` | `.;C:\bin` | `/bin:/usr/bin` | PATH par défaut |

```python
with open(os.devnull, "w") as sink:       # ignorer une sortie de façon portable
    sink.write("rien")
```

#### `os.path` (inventaire détaillé des fonctions essentielles)

Les chemins sont traités **comme des chaînes** (aucun accès disque, sauf pour les tests d'existence et `realpath`). Détails Windows/Linux :

| Fonction | Comportement | Windows vs Linux |
|---|---|---|
| `join(a, *p)` | Joint ; un composant **absolu** annule les précédents | Windows `join("C:\\a", "D:\\b")` → `D:\b` ; Attention `join("a", "/b")` → `/b` |
| `split(p)` | `(tête, queue)` | |
| `basename(p)`, `dirname(p)` | Queue / tête | `basename("a/")` → `''` |
| `splitext(p)` | `(racine, '.ext')` | `.bashrc` → `('.bashrc', '')` |
| `splitdrive(p)` | `(lecteur, reste)` | Windows `('C:', '\\x')` ; Linux `('', p)` |
| `splitroot(p)` (3.12) | `(lecteur, racine, reste)` | |
| `abspath(p)` | `normpath(join(getcwd(), p))` | |
| `normpath(p)` | Réduit `..`, `.`, doubles séparateurs | Attention peut changer le sens avec des liens symboliques |
| `normcase(p)` | Windows minuscules et `/`→`\` ; Linux identité | |
| `realpath(p, *, strict=False)` | Résout les liens symboliques ; `strict=True` (3.10) lève si inexistant | |
| `relpath(p, start=curdir)` | Chemin relatif | Windows `ValueError` si lecteurs différents |
| `commonpath(paths)` | Plus long chemin parent commun | `ValueError` si absolu/relatif mélangés |
| `commonprefix(list)` | Préfixe **de caractères** (pas de chemin) | Attention piège : `commonprefix(["/usr/lib", "/usr/local"])` → `/usr/l` |
| `expanduser(p)` | Remplace `~` | Windows `USERPROFILE` ; Linux `HOME`/`pwd` |
| `expandvars(p)` | Remplace `$VAR`/`${VAR}` (+ `%VAR%` Windows) | Variable inconnue : laissée telle quelle |
| `exists`, `isfile`, `isdir`, `islink`, `lexists` | Tests (retournent `False` en cas d'erreur) | |
| `ismount(p)` | Point de montage / racine | |
| `isabs(p)` | Chemin absolu ? | Windows `\x` n'est pas absolu (pas de lecteur) depuis 3.13 *(à vérifier)* |
| `getsize`, `getmtime`, `getatime`, `getctime` | Raccourcis sur `stat` | `OSError` si absent |
| `samefile(a, b)` | Même fichier (comparaison `st_dev`/`st_ino`) | |

```python
import os

path = os.path.join("projet", "src", "main.py")
print(os.path.dirname(path), os.path.basename(path))
root, ext = os.path.splitext(path)
print(root, ext)

home_config = os.path.expanduser(os.path.join("~", ".config", "app.ini"))
print(os.path.abspath(home_config))

# Détection de sortie de répertoire (anti « path traversal ») :
def is_inside(base: str, candidate: str) -> bool:
    base_real = os.path.realpath(base)
    candidate_real = os.path.realpath(candidate)
    try:
        return os.path.commonpath([base_real, candidate_real]) == base_real
    except ValueError:               # Windows lecteurs différents, ou absolu/relatif mélangés
        return False
```

 **Path traversal** : ne jamais faire `os.path.join(BASE, nom_utilisateur)` sans valider (`../../etc/passwd`, ou composant absolu qui annule `BASE`). Utiliser `is_inside` ci-dessus après `realpath`.

#### Utilitaires de conversion

- `os.fspath(path)` : retourne `str`/`bytes` (appelle `__fspath__`).
- `os.fsencode(filename)` / `os.fsdecode(filename)` : `str` ↔ `bytes` selon l'encodage du système de fichiers (avec `surrogateescape` Linux).
- `os.PathLike` : classe de base abstraite ; implémenter `__fspath__` pour rendre un objet utilisable partout.

```python
from pathlib import Path
print(os.fspath(Path("a") / "b"))      # 'a/b' (Linux) ou 'a\\b' (Windows)
```

#### Hasard sécurisé : `os.urandom(n)`

Retourne `n` octets aléatoires **cryptographiquement sûrs** (source du système). Pour des jetons, préférer `secrets.token_bytes` / `token_hex` (volet « Cryptographie et sécurité » (à venir)).

```python
print(os.urandom(16).hex())
```

### Exemples pratiques

#### Rapport d'environnement portable

```python
"""env_report.py — informations clés sur le processus et l'OS."""
import os
import platform
import sys

print(f"OS (os.name)       : {os.name}")
print(f"Plateforme (sys)   : {sys.platform}")
print(f"Système détaillé   : {platform.platform()}")
print(f"PID / PPID         : {os.getpid()} / {os.getppid()}")
print(f"CWD                : {os.getcwd()}")
print(f"CPU logiques       : {os.cpu_count()}")
print(f"Séparateurs        : sep={os.sep!r} pathsep={os.pathsep!r} linesep={os.linesep!r}")
print(f"Poubelle           : {os.devnull}")
print("Dossiers du PATH   :")
for directory in os.environ.get("PATH", "").split(os.pathsep):
    print("  -", directory)
if hasattr(os, "getloadavg"):
    print("Charge (1/5/15 min):", os.getloadavg())
```

Lancement : `python env_report.py`. Windows `getloadavg` absent (message omis grâce à `hasattr`).

#### Écriture atomique d'un fichier

```python
import os

def atomic_write(path: str, data: bytes) -> None:
    """Écrit `data` dans `path` sans jamais exposer un fichier à moitié écrit."""
    absolute = os.path.abspath(path)
    directory = os.path.dirname(absolute)
    temp_path = os.path.join(directory, f".{os.path.basename(absolute)}.{os.getpid()}.tmp")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
    fd = os.open(temp_path, flags, 0o600)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())        # données sur disque
        os.replace(temp_path, absolute)      # remplacement atomique (même volume)
    except BaseException:
        try:
            os.unlink(temp_path)
        except FileNotFoundError:
            pass
        raise

atomic_write("etat.json", b'{"ok": true}')
```

Le fichier temporaire est dans le **même répertoire** : `replace` n'est atomique que sur un même système de fichiers.

### Cas d'utilisation réels

- **Nettoyage de logs** : `walk` + `stat().st_mtime_ns` pour supprimer les fichiers de plus de N jours.
- **Services** : lecture de la configuration via `getenv` (principe des *12-factor apps*).
- **Démons Unix** : `fork` + `setsid` + redirection `dup2` (double fork classique).
- **Audit** : repérage de fichiers modifiables par tous (`stat.S_IWOTH`) sous Linux.
- **Sauvegardes** : `scandir` pour calculer des tailles sans `stat` redondants.

### Spécificités Windows

- Pas de `fork`, `getuid`, `chown`, `fwalk`, `pathconf`, `uname`, `getloadavg`, `sync`.
- `chmod`/`access` : limités à l'attribut lecture seule ; les droits réels reposent sur les **ACL** (voir volet « Administration Windows » (à venir)).
- Fichiers **verrouillés** à l'ouverture : suppression/renommage échouent (`PermissionError`, `WinError 32/5`).
- Chemins longs (> 260 caractères) : peuvent exiger un préfixe `\\?\` ou le support activé dans Windows.
- Noms réservés (`CON`, `NUL`, `COM1`…), insensibilité à la casse, caractères interdits (`<>:"|?*`).
- `os.startfile(path)` ouvre un fichier avec l'application associée.
- `os.add_dll_directory()` (3.8+) pour charger des DLL d'extensions.
- Les variables d'environnement sont insensibles à la casse.

### Spécificités Linux

- API complète : `fork`, `chown`, `getuid`, `fwalk`, `statvfs`, `sched_getaffinity`, `pidfd_open`, `memfd_create`…
- **Permissions POSIX** (rwx pour propriétaire/groupe/autres), `setuid/setgid`, bit *sticky* ; ACL étendues et capabilities hors du module `os`.
- Liens symboliques et durs omniprésents : attention aux boucles et aux attaques par liens.
- `/proc` et `/sys` accessibles comme des fichiers (voir volet « Administration Linux » (à venir)) ; `os.sysconf` pour la configuration noyau.
- macOS : macOS : comportement BSD ; `fork` + threads risqué ; `st_birthtime` disponible.

### Sécurité

1. **Injection de commandes** : `os.system`/`os.popen` + entrée utilisateur = faille ; utiliser `subprocess` avec liste d'arguments, sans `shell=True`.
2. **TOCTOU** (`access`, `exists` puis `open`) : agir puis gérer l'exception.
3. **Path traversal** : valider avec `realpath` + `commonpath` ([`os.path` (inventaire détaillé des fonctions essentielles)](#ospath-inventaire-détaillé-des-fonctions-essentielles)).
4. **Fichiers temporaires** : jamais de noms prévisibles dans `/tmp` ; utiliser `tempfile` ([module associé](#module-tempfile--fichiers-et-répertoires-temporaires)) ou `O_EXCL`.
5. **Droits à la création** : créer avec `0o600`/`0o700` plutôt que `chmod` ensuite ; maîtriser `umask`.
6. **Liens symboliques** : `follow_symlinks=False`, `O_NOFOLLOW`, `lstat` lors de nettoyages privilégiés.
7. **Variables d'environnement** : ne pas faire confiance à `PATH`/`LD_PRELOAD`/`PYTHONPATH` dans des programmes privilégiés.
8. **Héritage de descripteurs** : fds non héritables par défaut (3.4+) ; vérifier avant `exec`/`spawn`.
9. **Journalisation** : ne pas écrire d'environnement complet (secrets) dans les logs.

### Performance

- `scandir` (et `walk`, qui s'en sert) évite un `stat` par fichier : nettement plus rapide que `listdir` + `isdir`.
- `entry.stat()` : appel système sous Windows pour `inode`/`nlink`, gratuit pour taille/mtime selon plateforme (données mises en cache).
- `os.read` avec de gros blocs (64 Ko à 1 Mo) ; `os.sendfile`/`copy_file_range` (Linux) pour des copies zéro-copie.
- `fsync` coûte cher : ne l'appeler que si la durabilité est requise.
- `walk` sur un très gros arbre : élaguer tôt (`dirnames[:]`), éviter de tout charger en mémoire (rester générateur).

### Alternatives

| Besoin | `os` | Alternative |
|---|---|---|
| Chemins | `os.path` | `pathlib` (orienté objet) |
| Commandes | `os.system`, `popen`, `spawn*` | `subprocess` |
| Copie/suppression récursive | — | `shutil` |
| Fichiers temporaires | `os.open` + noms | `tempfile` |
| Ressources système | `cpu_count`, `getloadavg` | `psutil` |
| Parcours avancé | `walk` | `pathlib.Path.walk` (3.12), `glob` |
| Hasard crypto | `urandom` | `secrets` |

### Comparaisons

| Critère | `os.listdir` | `os.scandir` | `os.walk` | `Path.iterdir` |
|---|---|---|---|---|
| Retourne | noms | `DirEntry` | tuples récursifs | `Path` |
| Récursif | non | non | oui | non |
| Métadonnées gratuites | non | oui | non (mais via scandir en interne) | non |
| Ordre | arbitraire | arbitraire | arbitraire | arbitraire |

| Critère | `os.rename` | `os.replace` | `shutil.move` |
|---|---|---|---|
| Écrase la destination | Linux oui / Windows non | oui | selon cas |
| Entre volumes | non | non | oui (copie + suppression) |
| Atomique | oui (même volume) | oui (même volume) | non garanti |

| Critère | `os.system` | `os.popen` | `os.spawn*` | `subprocess.run` |
|---|---|---|---|---|
| Capture de sortie | non | oui | non | oui |
| Sans shell | non | non | oui | oui |
| Quoting sûr | non | non | Windows non | oui |
| Recommandé | non | non | rarement | **oui** |

### Références officielles

- `os` : https://docs.python.org/3/library/os.html
- `os.path` : https://docs.python.org/3/library/os.path.html
- `stat` : https://docs.python.org/3/library/stat.html
- Exceptions OS : https://docs.python.org/3/library/exceptions.html#os-exceptions
- `errno` : https://docs.python.org/3/library/errno.html
- `contextlib.chdir` : https://docs.python.org/3/library/contextlib.html#contextlib.chdir

## Module `pathlib` : manipuler les chemins comme des objets

> **Note de vérification.** Rédigé à partir de la documentation officielle telle que je la connais, sans relecture en ligne pendant la rédaction. `pathlib` a **beaucoup évolué** entre 3.4 et 3.14 : toute mention de version est à confirmer sur https://docs.python.org/3/library/pathlib.html (rubriques « Added/Changed in version »). Les points incertains sont marqués *(à vérifier)*.

> **Précisions sur le cahier des charges.**
> - `Path.copy()` et `Path.move()` n'existent **que dans les versions récentes (3.14)** ; ils sont présentés comme tels ([Équivalences `os` / `os.path` ↔ `pathlib`](#équivalences-os--ospath--pathlib)), avec des alternatives pour les versions antérieures.
> - `Path.with_stem()` existe depuis **3.9**.
> - `Path.__truediv__()` est la méthode spéciale derrière l'opérateur `/`.

### Présentation

`pathlib` (ajouté en 3.4, PEP 428) fournit une API **orientée objet** pour manipuler les chemins du système de fichiers. Au lieu de chaînes manipulées par `os.path`, on utilise des objets **immuables, hachables, comparables**.

Deux familles de classes :

- **Chemins purs** (`PurePath`, `PurePosixPath`, `PureWindowsPath`) : manipulation **syntaxique** uniquement, **aucun accès disque**. Utilisables sur n'importe quel OS (ex. analyser un chemin Windows depuis Linux).
- **Chemins concrets** (`Path`, `PosixPath`, `WindowsPath`) : héritent des chemins purs et ajoutent les **opérations d'E/S**.

```mermaid
classDiagram
    PurePath <|-- PurePosixPath
    PurePath <|-- PureWindowsPath
    PurePath <|-- Path
    PurePosixPath <|-- PosixPath
    PureWindowsPath <|-- WindowsPath
    Path <|-- PosixPath
    Path <|-- WindowsPath
    class PurePath{
      parts drive root anchor
      name stem suffix suffixes
      parent parents
      joinpath with_name with_suffix relative_to match
    }
    class Path{
      cwd home exists stat
      mkdir open read_text iterdir glob
    }
```

`Path(...)` retourne automatiquement un `PosixPath` (Linux/macOS) ou un `WindowsPath` (Windows). Instancier explicitement `WindowsPath` sous Linux (ou `PosixPath` sous Windows) lève `NotImplementedError` (3.13 : `pathlib.UnsupportedOperation`, sous-classe de `NotImplementedError`).

### Objectif

Savoir : construire et décomposer des chemins portables ; effectuer toutes les opérations de fichiers courantes via `Path` ; rechercher avec `glob`/`rglob`/`walk` ; connaître les **différences de version** ; passer d'`os.path` à `pathlib` en sachant où `os` reste nécessaire.

### Installation

Aucune : bibliothèque standard.

### Importation

```python
from pathlib import Path                    # le cas général
from pathlib import PurePath, PurePosixPath, PureWindowsPath
import pathlib                              # pour pathlib.UnsupportedOperation (3.13+)
```

### Architecture et fonctionnement

#### Anatomie d'un chemin

```
PureWindowsPath("C:/Users/Bob/archive.tar.gz")
 drive  = "C:"          root = "\\"          anchor = "C:\\"
 parts  = ("C:\\", "Users", "Bob", "archive.tar.gz")
 name   = "archive.tar.gz"   stem = "archive.tar"
 suffix = ".gz"              suffixes = [".tar", ".gz"]
 parent = PureWindowsPath("C:/Users/Bob")
```

| Notion | Définition |
|---|---|
| **drive** | Lettre de lecteur (`C:`) ou partage UNC (`\\serveur\partage`) Windows ; chaîne vide Linux |
| **root** | Séparateur racine (`\` ou `/`), vide pour un chemin relatif |
| **anchor** | `drive + root` |
| **parts** | Tuple des composants, l'ancre en premier élément |

#### Normalisation à la construction

À la création, `pathlib` : fusionne les séparateurs doubles, retire les `.` isolés (`a/./b` → `a/b`) et les `/` finaux. Il **ne réduit pas `..`** (car `a/../b` ≠ `b` si `a` est un lien symbolique) : utiliser `resolve()`.

#### Sensibilité à la casse

| Flavour | Égalité / hachage |
|---|---|
| `PurePosixPath` | **Sensible** à la casse |
| `PureWindowsPath` | **Insensible** à la casse (`"A" == "a"`) |

Comparer un chemin POSIX et un chemin Windows avec `<`, `>` lève `TypeError` ; `==` retourne `False`.

#### Immutabilité

Aucune méthode ne modifie l'objet : `with_suffix`, `joinpath`, `/`… retournent **de nouveaux** objets.

#### Accès disque

Seules les méthodes de `Path` (pas `PurePath`) interagissent avec le disque. Les propriétés (`name`, `suffix`, `parent`…) sont purement syntaxiques et **ne lèvent jamais** d'erreur d'E/S.

#### Exceptions rencontrées

| Exception | Contexte |
|---|---|
| `FileNotFoundError`, `FileExistsError`, `PermissionError`, `IsADirectoryError`, `NotADirectoryError`, `OSError` | Opérations disque (voir [`os`](#module-os--interagir-avec-le-système-dexploitation)) |
| `ValueError` | `relative_to` impossible, `with_name("")`, `with_suffix("x")` invalide, `as_uri()` sur chemin relatif |
| `NotImplementedError` / `pathlib.UnsupportedOperation` (3.13) | Fonction indisponible sur l'OS (`owner()` Windows…) |
| `RuntimeError` | `home()`/`expanduser()` si le répertoire personnel est indéterminable ; boucle de liens symboliques avec `resolve()` (avant 3.13 ; depuis 3.13 `OSError` *(à vérifier)*) |
| `TypeError` | Comparaison entre flavours, argument de mauvais type |

### API complète et inventaire

#### Classes

| Classe | Rôle |
|---|---|
| `PurePath` | Base : opérations syntaxiques. `PurePath(...)` retourne une `PurePosixPath` ou `PureWindowsPath` selon l'OS |
| `PurePosixPath` | Syntaxe POSIX, utilisable partout |
| `PureWindowsPath` | Syntaxe Windows, utilisable partout |
| `Path` | Chemin concret (E/S) |
| `PosixPath` | `Path` pour Linux/macOS |
| `WindowsPath` | `Path` pour Windows |
| `pathlib.UnsupportedOperation` (3.13) | Opération non supportée |

#### Propriétés de `PurePath`

`parts`, `drive`, `root`, `anchor`, `parents`, `parent`, `name`, `suffix`, `suffixes`, `stem`. (3.13 : `parser`, module de chemins bas niveau utilisé par la classe *(à vérifier)*.)

#### Méthodes de `PurePath`

| Méthode | Depuis | Rôle |
|---|---|---|
| `__truediv__`, `__rtruediv__` (`/`) | 3.4 | Joindre |
| `joinpath(*other)` | 3.4 | Joindre |
| `__str__`, `__bytes__`, `__fspath__` | 3.4/3.6 | Conversions |
| `as_posix()` | 3.4 | Chaîne avec `/` |
| `as_uri()` | 3.4 | URI `file://` (chemin absolu requis) |
| `is_absolute()` | 3.4 | Absolu ? |
| `is_relative_to(other)` | **3.9** | Appartient à `other` ? |
| `is_reserved()` | 3.4 | Nom réservé Windows ; **déprécié en 3.13** (→ `os.path.isreserved`) |
| `match(pattern, *, case_sensitive=None)` | 3.4 (`case_sensitive` : 3.12) | Motif de type glob (de droite à gauche) |
| `full_match(pattern, *, case_sensitive=None)` | **3.13** | Motif complet (supporte `**`) |
| `relative_to(other, walk_up=False)` | 3.4 (`walk_up` : **3.12**) | Chemin relatif |
| `with_name(name)` | 3.4 | Remplace le nom |
| `with_stem(stem)` | **3.9** | Remplace le radical |
| `with_suffix(suffix)` | 3.4 | Remplace/supprime l'extension |
| `with_segments(*pathsegments)` | **3.12** | Point d'extension pour les sous-classes |

#### Méthodes de classe de `Path`

`cwd()`, `home()` (3.5), `from_uri(uri)` (**3.13**).

#### Méthodes de `Path`

| Groupe | Méthodes |
|---|---|
| Résolution | `absolute()`, `resolve(strict=False)`, `expanduser()` (3.5), `readlink()` (**3.9**) |
| Tests | `exists()`, `is_file()`, `is_dir()`, `is_symlink()`, `is_junction()` (**3.12**), `is_mount()`, `is_socket()`, `is_fifo()`, `is_block_device()`, `is_char_device()`, `samefile()` |
| Métadonnées | `stat()`, `lstat()`, `owner()`, `group()` Linux, `chmod()`, `lchmod()` |
| Création/suppression | `mkdir()`, `rmdir()`, `unlink()`, `touch()` |
| Renommage | `rename()`, `replace()` |
| E/S | `open()`, `read_text()`, `read_bytes()`, `write_text()`, `write_bytes()` |
| Parcours | `iterdir()`, `glob()`, `rglob()`, `walk()` (**3.12**) |
| Liens | `symlink_to()`, `hardlink_to()` (**3.10**), `readlink()` |
| Copie/déplacement | `copy()`, `copy_into()`, `move()`, `move_into()` (**3.14**) ; `info` (3.14) *(à vérifier)* |

> Retiré : `Path.link_to()` (déprécié en 3.10, supprimé en **3.12**) → utiliser `hardlink_to()` (l'ordre cible/source est inversé).

### Explication individuelle de chaque API

#### Construction

##### `PurePath(*pathsegments)` / `Path(*pathsegments)`

- **Description.** Construit un chemin en joignant les segments (chaînes ou objets `PathLike`).
- **Paramètres.** `*pathsegments` : `str | os.PathLike`. Aucun segment → `Path('.')`.
- **Règle clé.** Un segment **absolu** annule les précédents : `Path("a", "/b")` → `/b`. Windows un segment avec un autre lecteur remplace aussi le lecteur.
- **Exceptions.** `TypeError` si segment invalide (ex. `int`).

```python
from pathlib import Path, PurePosixPath, PureWindowsPath

print(Path("projet", "src", "main.py"))         # projet/src/main.py (Linux) ; projet\src\main.py (Windows)
print(Path("a", "/b"))                          # /b  ← piège classique
print(PureWindowsPath("C:/Users", "Bob"))       # C:\Users\Bob (sur n'importe quel OS)
print(PurePosixPath("a//b/./c/"))               # a/b/c
```

**Cas d'usage.** `PureWindowsPath` pour analyser un chemin Windows reçu dans un log, depuis un serveur Linux.

##### `PurePosixPath`, `PureWindowsPath`, `PosixPath`, `WindowsPath`

- `PurePosixPath` / `PureWindowsPath` : instanciables partout ; **pas d'E/S**.
- `PosixPath` / `WindowsPath` : seulement sur l'OS correspondant.

```python
from pathlib import PureWindowsPath

windows_path = PureWindowsPath(r"C:\Users\Bob\file.txt")
print(windows_path.parts)     # ('C:\\', 'Users', 'Bob', 'file.txt')
print(windows_path.drive, windows_path.root, windows_path.anchor)
```

#### Méthodes de classe

##### `Path.cwd()`

Retourne un `Path` du répertoire courant (équivalent `Path(os.getcwd())`). Mêmes réserves qu'`os.getcwd()` : ce n'est **pas** le dossier du script. `FileNotFoundError` si le CWD n'existe plus (Linux).

##### `Path.home()`

Retourne le répertoire personnel de l'utilisateur (via `os.path.expanduser("~")`). `RuntimeError` si indéterminable. Windows repose sur `USERPROFILE` ; Linux sur `HOME` puis la base `pwd`.

```python
from pathlib import Path
config_dir = Path.home() / ".config" / "monapp"
print(config_dir)
```

##### `Path.from_uri(uri)` (3.13)

Construit un chemin depuis une URI `file://` (`ValueError` si l'URI n'est pas un `file:`/n'est pas locale). Réciproque de `as_uri()`.

#### Joindre : `/`, `joinpath`, `__truediv__`

- `p / "x"` appelle `p.__truediv__("x")` ; `"x" / p` appelle `p.__rtruediv__("x")`. Au moins **un** opérande doit être un `Path`.
- `joinpath(*other)` accepte plusieurs segments : `p.joinpath("a", "b")` ≡ `p / "a" / "b"`.
- Même règle que le constructeur : un segment absolu annule le début.

```python
from pathlib import Path
base = Path("/srv/app")
print(base / "logs" / "app.log")              # /srv/app/logs/app.log
print(base.joinpath("data", "2025"))
print("prefix" / Path("file"))                # __rtruediv__ → prefix/file
print(base / "/etc/passwd")                   # /etc/passwd  ← danger si l'entrée est non fiable !
```

 **Path traversal** : voir [Sécurité : valider un chemin fourni par l'utilisateur](#sécurité--valider-un-chemin-fourni-par-lutilisateur) pour valider une entrée utilisateur.

**Erreur fréquente.** `Path("a") + "b"` → `TypeError` (pas d'opérateur `+`) ; utiliser `/`, `joinpath`, ou `with_name`.

#### Propriétés syntaxiques

| Propriété | Retour | Exemple (`/home/ada/data.tar.gz`) | Cas limites |
|---|---|---|---|
| `parts` | `tuple[str, ...]` | `('/', 'home', 'ada', 'data.tar.gz')` | Ancre en premier si absolu |
| `drive` | `str` | `''` Linux ; `'C:'` Windows | UNC : `\\srv\share` |
| `root` | `str` | `'/'` | `''` si relatif |
| `anchor` | `str` | `'/'` | `drive + root` |
| `parent` | `Path` | `/home/ada` | Parent de `/` = `/` ; de `Path('a')` = `.` ; de `.` = `.` |
| `parents` | séquence immuable | `parents[0]` = `/home/ada`, `parents[-1]` = `/` | Indices négatifs et tranches : **3.10** |
| `name` | `str` | `'data.tar.gz'` | `''` pour `/` ou `.`… (`Path('.').name == ''`) |
| `suffix` | `str` | `'.gz'` | `''` si pas d'extension ; `.bashrc` → `''` |
| `suffixes` | `list[str]` | `['.tar', '.gz']` | `[]` si aucune |
| `stem` | `str` | `'data.tar'` | `name` sans le dernier suffixe |

```python
from pathlib import PurePosixPath

p = PurePosixPath("/home/ada/data.tar.gz")
print(p.parent, p.name, p.stem, p.suffix, p.suffixes)
print(list(p.parents))               # [/home/ada, /home, /]
print(p.parents[1], p.parts)

hidden = PurePosixPath(".bashrc")
print(repr(hidden.suffix), hidden.stem)   # '' .bashrc
```

**Erreurs fréquentes.**
- Retirer toutes les extensions avec `.stem` (il ne retire que la dernière) : `Path(p.name.removesuffix("".join(p.suffixes)))` (3.9+).
- Utiliser `parent` sur un chemin relatif en s'attendant à un résultat « vide » (donne `.`).
- Supposer que `suffixes` est fiable pour un nom du type `version.1.2.txt` (`['.1', '.2', '.txt']`).

#### Dérivation : `with_name`, `with_stem`, `with_suffix`

| Méthode | Comportement | Exceptions |
|---|---|---|
| `with_name(name)` | Remplace le dernier composant | `ValueError` si le chemin n'a pas de nom (`/`), si `name` vide ou contient un séparateur |
| `with_stem(stem)` (3.9) | Remplace le radical, garde le suffixe | idem |
| `with_suffix(suffix)` | Remplace/supprime (`""`) le suffixe | `ValueError` si `suffix` ne commence pas par `.` (sauf vide), contient un séparateur, ou si le chemin n'a pas de nom |

```python
from pathlib import Path
report = Path("out/rapport.txt")
print(report.with_suffix(".md"))        # out/rapport.md
print(report.with_suffix(""))           # out/rapport
print(report.with_stem("bilan"))        # out/bilan.txt
print(report.with_name("index.html"))   # out/index.html
print(Path("a.tar.gz").with_suffix(".zip"))   # a.tar.zip  ← ne remplace que le DERNIER suffixe
```

#### Absolu, relatif, résolution

##### `is_absolute()`

Linux : vrai si `root` non vide. Windows exige **drive et root** (ou UNC) : `PureWindowsPath("\\x").is_absolute()` → `False` (comportement précisé en 3.13 *(à vérifier)*).

##### `Path.absolute()`

Retourne un chemin absolu **sans normaliser** ni résoudre les liens (`..` conservés ; ne vérifie pas l'existence).

##### `Path.resolve(strict=False)`

- Rend absolu, **élimine `..`** et **résout les liens symboliques**.
- `strict=False` : un chemin inexistant est accepté (la partie résolvable est résolue, le reste ajouté tel quel). `strict=True` : lève `FileNotFoundError`.
- Boucle de liens : `RuntimeError` (avant 3.13) / `OSError` *(à vérifier)*.
- Windows : résout aussi les lecteurs mappés/substitués et jonctions selon la version.

```python
from pathlib import Path
p = Path("projet/../projet/./src")
print(p.absolute())          # <cwd>/projet/../projet/src  (non normalisé)
print(p.resolve())           # <cwd>/projet/src (normalisé ; liens suivis)
print(Path("inexistant.txt").resolve(strict=False))
try:
    Path("inexistant.txt").resolve(strict=True)
except FileNotFoundError as exc:
    print("introuvable :", exc.filename)
```

**Dossier du script (idiome standard).**

```python
BASE_DIR = Path(__file__).resolve().parent     # n'existe pas dans le REPL ni via `python -c`
```

##### `Path.expanduser()`

Remplace `~` ou `~user` initial. `RuntimeError` si le dossier personnel est introuvable.

```python
print(Path("~/notes.txt").expanduser())
```

##### `PurePath.relative_to(other, walk_up=False)`

- Retourne `self` relativement à `other`. `ValueError` si `self` n'est pas « sous » `other`.
- `walk_up=True` (3.12) autorise `..` : `Path("/a/b").relative_to("/a/c", walk_up=True)` → `../b`. (Ne consulte pas le disque ; refuse `..` dans `other`.)
- Passer plusieurs arguments (`relative_to("a", "b")`) est déprécié depuis 3.12.

```python
from pathlib import PurePosixPath
file = PurePosixPath("/srv/app/logs/app.log")
print(file.relative_to("/srv/app"))                      # logs/app.log
try:
    file.relative_to("/etc")
except ValueError as exc:
    print("erreur :", exc)
print(PurePosixPath("/a/b").relative_to("/a/c", walk_up=True))   # ../b  (3.12+)
```

##### `PurePath.is_relative_to(other)` (3.9)

Version booléenne de `relative_to` (pas d'exception).

```python
print(file.is_relative_to("/srv"))     # True
```

 Purement **syntaxique** : `/srv/app/../../etc` est « relatif à `/srv/app` » syntaxiquement. Pour la sécurité, appeler `resolve()` avant ([Sécurité : valider un chemin fourni par l'utilisateur](#sécurité--valider-un-chemin-fourni-par-lutilisateur)).

##### `Path.readlink()` (3.9)

Retourne la cible d'un lien symbolique (non résolue). `OSError` si ce n'est pas un lien.

#### Conversions

| API | Retour | Notes |
|---|---|---|
| `str(p)` | chaîne native | `\` sous Windows |
| `p.as_posix()` | chaîne avec `/` | Utile pour logs/URL/stockage portable |
| `bytes(p)` / `os.fsencode(p)` | `bytes` | |
| `os.fspath(p)` / `p.__fspath__()` | chaîne | Protocole `PathLike` : `p` est accepté par `open()`, `os.*`, `shutil.*`… |
| `p.as_uri()` | `file:///…` | `ValueError` si `p` est relatif ; caractères encodés (`%20`) |

```python
from pathlib import PureWindowsPath, Path
w = PureWindowsPath(r"C:\Mes Docs\a.txt")
print(w.as_posix())        # C:/Mes Docs/a.txt
print(w.as_uri())          # file:///C:/Mes%20Docs/a.txt
print(Path("/tmp/x y").as_uri())    # file:///tmp/x%20y
```

#### Motifs : `match`, `full_match`

##### `PurePath.match(pattern, *, case_sensitive=None)`

- Motif **glob** (`*`, `?`, `[seq]`) comparé **depuis la droite** pour un motif relatif : `Path("a/b.py").match("*.py")` → `True`, `Path("a/b/c.py").match("b/*.py")` → `True`.
- Motif absolu : doit correspondre au chemin entier.
- `**` n'est pas un vrai « récursif » dans `match` (avant 3.13) : se comporte comme `*`.
- `case_sensitive` (3.12) : `None` = selon la flavour.

##### `PurePath.full_match(pattern, *, case_sensitive=None)` (3.13)

Compare le chemin **entier** et gère `**` comme `glob` :

```python
from pathlib import PurePosixPath
print(PurePosixPath("a/b/c.py").match("*.py"))              # True  (comparaison par la droite)
print(PurePosixPath("a/b/c.py").match("a/*.py"))            # False
print(PurePosixPath("a/b/c.py").full_match("a/**/*.py"))    # True  (3.13+)
```

#### Tests d'existence et de type

Toutes retournent un `bool`, **sans lever** de `FileNotFoundError` : elles retournent `False` pour un chemin inexistant, un lien cassé, ou certaines erreurs (nom invalide, `ENOTDIR`). Les autres `OSError` (ex. `PermissionError`) peuvent selon les versions être **propagées**. 3.12 : `exists(*, follow_symlinks=True)` ; 3.13 : `is_file`/`is_dir(*, follow_symlinks=True)` *(à vérifier)*.

| Méthode | Vrai si |
|---|---|
| `exists()` | Le chemin existe (lien cassé → `False` si suivi) |
| `is_file()` | Fichier régulier (ou lien vers) |
| `is_dir()` | Répertoire (ou lien vers) |
| `is_symlink()` | Lien symbolique (même cassé) |
| `is_junction()` (3.12) | Jonction Windows ; `False` ailleurs |
| `is_mount()` | Point de montage Linux ; Windows supporté depuis 3.12 |
| `is_socket()` | Socket Unix |
| `is_fifo()` | Tube nommé |
| `is_block_device()` | Périphérique bloc |
| `is_char_device()` | Périphérique caractère |

```python
from pathlib import Path
for candidate in (Path("."), Path("/dev/null"), Path("/etc/hosts"), Path("n'existe pas")):
    print(f"{str(candidate):15} dir={candidate.is_dir()!s:5} file={candidate.is_file()!s:5} "
          f"char={candidate.is_char_device()!s:5} link={candidate.is_symlink()}")
```

 **Erreurs fréquentes.**
- `exists()` puis action : condition de course (TOCTOU) → agir et gérer l'exception.
- `is_file()` est faux pour un lien cassé ; `exists()` aussi ; seul `is_symlink()` est vrai.
- Windows : `is_socket`, `is_fifo`, `is_block_device`, `is_char_device` retournent généralement `False`.

##### `Path.samefile(other_path)`

Vrai si `self` et `other_path` désignent le **même fichier** (comparaison `st_ino`/`st_dev`). `FileNotFoundError` si l'un n'existe pas. Gère liens durs et symboliques.

```python
print(Path("a.txt").samefile("./a.txt"))
```

#### Métadonnées : `stat`, `lstat`, `chmod`, `owner`, `group`

##### `Path.stat(*, follow_symlinks=True)`

Retourne un `os.stat_result` (voir [Métadonnées](#métadonnées)). `follow_symlinks` : 3.10. `FileNotFoundError`, `PermissionError`.

```python
import datetime
info = Path("data.csv").stat()
print(info.st_size, datetime.datetime.fromtimestamp(info.st_mtime))
```

##### `Path.lstat()`

Comme `stat()` mais décrit le **lien lui-même**.

##### `Path.chmod(mode, *, follow_symlinks=True)` / `Path.lchmod(mode)`

- `mode` : entier (ex. `0o644`). Mêmes limites qu'`os.chmod` : Windows seul l'attribut lecture seule est pris en compte.
- `follow_symlinks` : 3.10 ; `lchmod` = `chmod(follow_symlinks=False)` (selon plateforme).

```python
script = Path("run.sh")
script.chmod(0o750)          # Linux
```

##### `Path.owner()` / `Path.group()` Linux

Nom d'utilisateur / de groupe propriétaire. Windows : `NotImplementedError` (3.13 : `UnsupportedOperation`) ; `KeyError` si l'UID n'a pas de nom ; 3.13 : paramètre `follow_symlinks` *(à vérifier)*.

#### Créer, supprimer, renommer

##### `Path.mkdir(mode=0o777, parents=False, exist_ok=False)`

| Paramètre | Rôle |
|---|---|
| `mode` | Droits (filtrés par `umask` Linux ; ignoré Windows sauf cas récents) |
| `parents` | Crée les parents manquants (comme `mkdir -p`) ; `mode` ne s'applique qu'au dernier niveau |
| `exist_ok` | Pas d'erreur si le répertoire existe (si l'existant n'est pas un répertoire → `FileExistsError`) |

**Exceptions.** `FileExistsError`, `FileNotFoundError` (parent manquant sans `parents=True`), `PermissionError`.

```python
Path("data/2025/logs").mkdir(parents=True, exist_ok=True)     # idempotent : à privilégier
```

##### `Path.rmdir()`

Supprime un répertoire **vide** (`OSError`/`ENOTEMPTY` sinon). Récursif : `shutil.rmtree` ([module associé](#module-shutil--copier-déplacer-et-archiver)).

##### `Path.unlink(missing_ok=False)`

Supprime un fichier ou un lien. `missing_ok=True` (3.8) évite `FileNotFoundError`. `IsADirectoryError` (Linux) / `PermissionError` (Windows) sur un dossier.

```python
Path("temp.txt").unlink(missing_ok=True)          # sans condition de course
```

##### `Path.touch(mode=0o666, exist_ok=True)`

Crée un fichier vide, ou met à jour `mtime`/`atime` s'il existe. `exist_ok=False` → `FileExistsError` si présent (création exclusive).

```python
Path("verrou.lock").touch(exist_ok=False)      # création atomique exclusive
```

##### `Path.rename(target)` / `Path.replace(target)`

- Retournent le **nouveau `Path`** (depuis 3.8).
- `rename` : Linux remplace silencieusement un fichier existant ; Windows `FileExistsError`. `replace` : remplace toujours. Échec entre volumes différents (`OSError`, `EXDEV`).
- `target` : `str` ou `Path` ; relatif → relatif au **CWD**, pas à `self`.

```python
source = Path("brouillon.txt")
final = source.replace(Path("final.txt"))      # portable
print(final)
```

#### Lecture et écriture

##### `Path.open(mode='r', buffering=-1, encoding=None, errors=None, newline=None)`

Équivalent de `open(path, ...)`. Retourne un objet fichier.
 **Toujours préciser `encoding="utf-8"`** en mode texte : l'encodage par défaut dépend de la locale (Windows souvent cp1252) ; un changement de défaut vers UTF-8 est prévu dans les versions récentes (PEP 686), mais ne comptez pas dessus pour du code portable. `python -X warn_default_encoding` (3.10) signale les oublis (`EncodingWarning`).

```python
with Path("journal.txt").open("a", encoding="utf-8") as handle:
    handle.write("ligne\n")
```

##### `Path.read_text(encoding=None, errors=None)` (3.13 : `newline`)

Lit tout le fichier en `str` (ouvre et ferme). `UnicodeDecodeError`, `FileNotFoundError`, `IsADirectoryError`.

```python
content = Path("config.ini").read_text(encoding="utf-8")
safe = Path("binaire.log").read_text(encoding="utf-8", errors="replace")   # tolérant
```

##### `Path.read_bytes()`

Lit tout en `bytes`.

##### `Path.write_text(data, encoding=None, errors=None, newline=None)` (`newline` : 3.10)

**Écrase** le fichier (mode `w`) ; retourne le **nombre de caractères** écrits. `TypeError` si `data` n'est pas une `str`.

##### `Path.write_bytes(data)`

Écrase ; retourne le **nombre d'octets**. `data` : `bytes`/`bytearray`/`memoryview`.

```python
count = Path("hello.txt").write_text("Bonjour\n", encoding="utf-8")
print(count)                                # 8
Path("raw.bin").write_bytes(bytes([0, 1, 2]))
```

 **Limites.** `read_*` chargent tout en mémoire : pour de gros fichiers, utiliser `open()` et lire par blocs. `write_*` ne sont **pas atomiques** : voir [Écriture atomique avec `pathlib`](#écriture-atomique-avec-pathlib) pour l'écriture atomique.

#### Parcours de répertoires

##### `Path.iterdir()`

Itère sur les entrées **directes** (objets `Path`), **ordre arbitraire**, sans `.`/`..`. `FileNotFoundError`, `NotADirectoryError`, `PermissionError`.

```python
for entry in sorted(Path(".").iterdir()):
    print(("d" if entry.is_dir() else "-"), entry.name)
```

##### `Path.glob(pattern, *, case_sensitive=None, recurse_symlinks=False)`

- Retourne un itérateur de `Path` correspondant au motif, **relativement à `self`**.
- Syntaxe : `*` (tout sauf séparateur), `?`, `[abc]`, `[!abc]`, `**` (zéro ou plusieurs niveaux).
- Particularités de version :
  - `case_sensitive` : 3.12 ; `recurse_symlinks` : 3.13.
  - Motif terminé par `/` → ne retourne que des répertoires (3.11).
  - Motif terminé par `**` : fichiers **et** répertoires en 3.13 ; **uniquement des répertoires** avant.
  - `ValueError` pour un motif vide (`NotImplementedError` pour un motif absolu / `..` récursif selon version).
- **Les fichiers cachés (`.nom`) sont inclus** (contrairement au module `glob`).
- Aucune garantie d'ordre.

```python
root = Path("projet")
print(list(root.glob("*.py")))                  # fichiers .py directement dans projet
print(sorted(root.glob("src/**/*.py")))         # récursif sous src
print(list(root.glob("*/")))                    # sous-répertoires directs (3.11+)
```

##### `Path.rglob(pattern, *, case_sensitive=None, recurse_symlinks=False)`

Équivalent de `glob("**/" + pattern)` : recherche **récursive**.

```python
python_files = sorted(Path(".").rglob("*.py"))
largest = sorted(Path(".").rglob("*"), key=lambda p: p.stat().st_size if p.is_file() else -1)[-3:]
```

 **Piège de performance.** `rglob("*")` parcourt tout l'arbre, y compris `.git`/`node_modules` : pour exclure des dossiers, préférer `walk` avec élagage.

##### `Path.walk(top_down=True, on_error=None, follow_symlinks=False)` (3.12)

Équivalent de `os.walk`, mais `dirpath` est un `Path` ; `dirnames` et `filenames` restent des listes de `str`. Élaguer en modifiant `dirnames` en place (avec `top_down=True`).

```python
from pathlib import Path

EXCLUDED = {".git", "__pycache__", "node_modules"}
total_lines = 0
for directory, dirnames, filenames in Path("projet").walk(on_error=print):
    dirnames[:] = [d for d in dirnames if d not in EXCLUDED]
    for filename in filenames:
        if filename.endswith(".py"):
            total_lines += len((directory / filename).read_text(encoding="utf-8").splitlines())
print("Lignes Python :", total_lines)
```

Avant 3.12 : `os.walk(path)` (retournant des `str`).

#### Liens

##### `Path.symlink_to(target, target_is_directory=False)`

Fait de `self` un lien symbolique **vers** `target`. Windows `target_is_directory` est utile (type de lien) ; la création requiert un privilège ou le **mode développeur** (`OSError`, `WinError 1314`). `FileExistsError` si `self` existe.

##### `Path.hardlink_to(target)` (3.10)

Fait de `self` un **lien dur** vers `target` (ordre inverse de l'ancien `link_to`). Même système de fichiers requis.

```python
link = Path("raccourci")
if not link.exists() and not link.is_symlink():
    link.symlink_to(Path("original.txt"))
print(link.readlink())
```

#### Fonctions de copie et déplacement (3.14) et alternatives

| Méthode | Disponibilité | Rôle |
|---|---|---|
| `copy(target, *, follow_symlinks=True, dirs_exist_ok=False, preserve_metadata=False)` | **3.14** | Copie fichier ou arborescence ; retourne le nouveau `Path` |
| `copy_into(target_dir, ...)` | 3.14 | Copie **dans** un répertoire |
| `move(target)` | 3.14 | Déplace (rename ou copie+suppression) ; retourne le `Path` |
| `move_into(target_dir)` | 3.14 | Déplace **dans** un répertoire |

*(signatures exactes à vérifier dans la doc 3.14)*

**Avant 3.14** (et pour tout code portable) : `shutil.copy`/`copy2`/`copytree`/`move` ([module associé](#module-shutil--copier-déplacer-et-archiver)), qui acceptent des `Path`.

```python
import shutil
from pathlib import Path

source = Path("rapport.pdf")
destination = Path("archive") / source.name
destination.parent.mkdir(exist_ok=True)
shutil.copy2(source, destination)         # copie + métadonnées ; fonctionne sur toutes les versions
```

Test de disponibilité : `hasattr(Path, "copy")`.

#### Sous-classer (3.12) : `with_segments`

`PurePath.with_segments(*pathsegments)` est appelé en interne pour construire les chemins dérivés (`parent`, `/`, etc.) ; une sous-classe peut le **surcharger** pour propager des attributs.

```python
from pathlib import PurePosixPath

class TaggedPath(PurePosixPath):
    def __init__(self, *segments, tag="none"):
        super().__init__(*segments)
        self.tag = tag
    def with_segments(self, *segments):          # propage `tag` aux chemins dérivés
        return type(self)(*segments, tag=self.tag)

p = TaggedPath("/a/b", tag="prod")
print((p / "c").tag, p.parent.tag)               # prod prod
```

#### Équivalences `os` / `os.path` ↔ `pathlib`

| `os` / `os.path` | `pathlib` |
|---|---|
| `os.getcwd()` | `Path.cwd()` |
| `os.path.expanduser("~")` | `Path.home()` / `expanduser()` |
| `os.path.join(a, b)` | `Path(a) / b` |
| `os.path.abspath(p)` | `Path(p).absolute()` (ou `resolve()`) |
| `os.path.realpath(p)` | `Path(p).resolve()` |
| `os.path.relpath(p, s)` | `Path(p).relative_to(s, walk_up=True)` (3.12) |
| `os.path.basename` / `dirname` | `.name` / `.parent` |
| `os.path.splitext(p)` | `.stem`, `.suffix` |
| `os.path.exists/isfile/isdir/islink` | `.exists()/.is_file()/.is_dir()/.is_symlink()` |
| `os.path.getsize(p)` | `.stat().st_size` |
| `os.path.getmtime(p)` | `.stat().st_mtime` |
| `os.path.samefile` | `.samefile()` |
| `os.listdir(p)` | `Path(p).iterdir()` (objets `Path`) |
| `os.scandir(p)` | **pas d'équivalent direct** (3.14 : `Path.info`) |
| `os.walk(p)` | `Path(p).walk()` (3.12) |
| `os.mkdir/makedirs` | `.mkdir(parents=..., exist_ok=...)` |
| `os.remove/unlink` | `.unlink(missing_ok=...)` |
| `os.rmdir` | `.rmdir()` |
| `os.rename/replace` | `.rename()/.replace()` |
| `os.chmod`, `os.stat`, `os.lstat` | `.chmod()`, `.stat()`, `.lstat()` |
| `os.symlink`, `os.readlink`, `os.link` | `.symlink_to()`, `.readlink()`, `.hardlink_to()` |
| `glob.glob(p)` | `.glob()` / `.rglob()` |
| `open(p)` | `.open()`, `.read_text()`… |
| `os.access`, `os.chown`, `os.umask`, `os.environ`, processus | **Restent dans `os`** |

#### Gestionnaires et idiomes courants

```python
from pathlib import Path

# 1. Dossier de données relatif au module, quel que soit le CWD
DATA_DIR = Path(__file__).resolve().parent / "data"

# 2. Créer le dossier parent d'un fichier avant d'y écrire
output = Path("out/2025/resultat.json")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text("{}", encoding="utf-8")

# 3. Changer l'extension de tous les fichiers .txt
for txt in Path("docs").glob("*.txt"):
    txt.rename(txt.with_suffix(".md"))

# 4. Paramètre « chemin » qui accepte str ou Path
def lire(chemin: str | Path) -> str:
    return Path(chemin).read_text(encoding="utf-8")
```

#### Sécurité : valider un chemin fourni par l'utilisateur

```python
from pathlib import Path

def safe_join(base: Path, user_supplied: str) -> Path:
    """Retourne base/user_supplied, ou lève ValueError si le résultat sort de `base`."""
    base_resolved = base.resolve(strict=True)
    candidate = (base_resolved / user_supplied).resolve(strict=False)
    if not candidate.is_relative_to(base_resolved):        # 3.9+
        raise ValueError(f"chemin hors du répertoire autorisé : {user_supplied!r}")
    return candidate

uploads = Path("uploads"); uploads.mkdir(exist_ok=True)
print(safe_join(uploads, "photo.png"))
for hostile in ("../../etc/passwd", "/etc/passwd"):
    try:
        safe_join(uploads, hostile)
    except ValueError as exc:
        print("refusé :", exc)
```

Pourquoi : `base / "/etc/passwd"` **ignore** `base` ; `..` doit être résolu avant la comparaison ; les liens symboliques sont suivis par `resolve`. Reste une fenêtre TOCTOU entre la validation et l'ouverture.

### Exemples pratiques

#### Inventaire d'un projet

```python
"""inventory.py — nombre de fichiers et taille par extension."""
from collections import defaultdict
from pathlib import Path

def inventory(root: Path) -> dict[str, tuple[int, int]]:
    stats: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for path in root.rglob("*"):
        if path.is_file() and not path.is_symlink():
            try:
                size = path.stat().st_size
            except OSError:                       # fichier disparu, droits…
                continue
            key = path.suffix.lower() or "(sans extension)"
            stats[key][0] += 1
            stats[key][1] += size
    return {ext: (count, total) for ext, (count, total) in stats.items()}

if __name__ == "__main__":
    result = inventory(Path("."))
    for ext, (count, total) in sorted(result.items(), key=lambda kv: -kv[1][1]):
        print(f"{ext:20} {count:6} fichiers {total:12} octets")
```

#### Écriture atomique avec `pathlib`

```python
import os
from pathlib import Path

def atomic_write_text(path: Path, text: str, encoding: str = "utf-8") -> None:
    """Écrit `text` dans `path` de manière atomique (même volume)."""
    path = path.resolve()
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        with temporary.open("x", encoding=encoding) as handle:     # "x" : échoue s'il existe
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        temporary.replace(path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise

atomic_write_text(Path("etat.json"), '{"ok": true}\n')
```

#### Analyser des chemins Windows depuis Linux

```python
from pathlib import PureWindowsPath

log_paths = [r"C:\Windows\System32\cmd.exe", r"\\srv01\partage\rapport.docx", r"D:\data\x.tar.gz"]
for raw in log_paths:
    path = PureWindowsPath(raw)
    print(f"{path.drive:14} {path.name:12} ext={path.suffix:4} parent={path.parent}")
```

### Cas d'utilisation réels

- **Outils CLI** : résolution de fichiers de configuration (`Path.home() / ".config"`).
- **Pipelines de données** : `glob("data/*.csv")` puis `with_suffix(".parquet")`.
- **Déploiement** : construction de chemins portables Windows/Linux.
- **Analyse de logs hétérogènes** : `PureWindowsPath`/`PurePosixPath` pour normaliser des chemins venant d'autres OS.
- **Tests** : la fixture `tmp_path` de pytest fournit un `Path` temporaire.

### Spécificités Windows

- Chemins **insensibles à la casse** ; `\` et `/` acceptés en entrée ; `as_posix()` pour sortir en `/`.
- **Lecteurs** (`C:`) et chemins **UNC** (`\\serveur\partage`) : `drive`/`anchor`.
- `C:foo` (lecteur sans racine) est un chemin **semi-relatif** : cas piège.
- **Noms réservés** (`CON`, `NUL`, `COM1`…) : `is_reserved()` (déprécié 3.13 → `os.path.isreserved`).
- Chemins longs : préfixe `\\?\` ou support activé ; `resolve()` peut le gérer selon version.
- `symlink_to` nécessite privilège/mode développeur ; `owner()`/`group()` indisponibles ; `chmod` limité à lecture seule.
- Fichiers ouverts → `unlink`/`rename` échouent (`PermissionError`).

### Spécificités Linux

- Sensibilité à la casse ; seuls `/` et `\0` interdits dans un nom.
- `owner()`, `group()`, `is_mount()`, `is_socket()`, `is_fifo()`, `is_block_device()`, `is_char_device()` pleinement utiles.
- Les noms de fichiers sont des **octets** ; les noms non décodables apparaissent avec des *surrogates* (`surrogateescape`) : `print` peut lever `UnicodeEncodeError` → utiliser `os.fsencode(p)` ou `repr(p)`.
- `/proc`, `/sys` : `Path("/proc/cpuinfo").read_text()` fonctionne mais `stat().st_size` est souvent `0`.
- macOS : macOS : système de fichiers par défaut insensible à la casse mais `PosixPath` reste **sensible** (désaccord possible).

### Sécurité

1. **Path traversal** : `safe_join` ([Sécurité : valider un chemin fourni par l'utilisateur](#sécurité--valider-un-chemin-fourni-par-lutilisateur)) ; ne jamais concaténer des entrées brutes.
2. **`/` avec segment absolu** : `base / user_input` peut remplacer `base`.
3. **TOCTOU** : `exists()` puis action ; préférer `try/except`, `touch(exist_ok=False)`, `open("x")`.
4. **Liens symboliques** : `resolve()` les suit ; `lstat()`/`is_symlink()` pour détecter ; `follow_symlinks=False` quand disponible ; `Path.walk(follow_symlinks=False)` par défaut.
5. **Zip Slip / Tar Slip** : valider chaque membre d'archive avec `safe_join` avant extraction ([Archives, compression et intégrité des données](#archives-compression-et-intégrité-des-données)).
6. **Droits** : `write_text`/`touch` créent avec le `umask` courant ; pour un secret, créer via `os.open(..., 0o600)` puis `os.fdopen`.
7. **Lecture massive** : `read_text` d'un fichier arbitrairement gros → épuisement mémoire.
8. **Noms réservés/ADS Windows** (`fichier.txt:flux`) : valider les noms provenant de l'extérieur.

### Performance

- `pathlib` crée des objets : légèrement plus lent qu'`os.path` sur de très gros volumes ; l'écart est négligeable en pratique face aux E/S.
- `iterdir()` + `is_dir()` = un `stat` par entrée ; `os.scandir` est plus rapide (informations mises en cache).
- `rglob("*")` sur de grands arbres : élaguer avec `walk`.
- Évitez `resolve()` dans une boucle chaude (appels système) ; calculer une fois.
- Les gros fichiers : `open()` + lecture par blocs plutôt que `read_text`/`read_bytes`.
- Les versions récentes ont notablement accéléré `glob`/`walk` (3.12–3.13) *(à vérifier)*.

### Alternatives

| Besoin | `pathlib` | Alternative |
|---|---|---|
| Chemins sous forme de chaînes | `Path` | `os.path` |
| Parcours rapide avec métadonnées | `iterdir`/`walk` | `os.scandir` |
| Motifs glob avancés | `glob`/`rglob` | module `glob` (tri, `root_dir`, `include_hidden` 3.11), `fnmatch` |
| Copie/déplacement | 3.14 `copy`/`move` | `shutil` |
| Chemins virtuels/distants/archives | — | `zipfile.Path`, `importlib.resources`, `fsspec`, `cloudpathlib` (tiers) |
| Chemins « confortables » tiers | — | `pathlib2` (obsolète), `path` (tiers) |

### Comparaisons

| Critère | `os.path` | `pathlib` |
|---|---|---|
| Type | `str`/`bytes` | Objets immuables |
| Lisibilité (`/`, méthodes) | Moyenne | Élevée |
| Chemin pur sans E/S d'un autre OS | `posixpath`/`ntpath` | `PurePosixPath`/`PureWindowsPath` |
| Accepté par `open`/`os`/`shutil` | oui | oui (`PathLike`) |
| Performance brute | Légèrement meilleure | Légèrement moindre |
| Fonctions d'E/S intégrées | non | oui |

| Critère | `Path.glob` | module `glob` | `Path.walk` | `os.walk` |
|---|---|---|---|---|
| Fichiers cachés inclus | **oui** | non (par défaut) | oui | oui |
| Retourne | `Path` | `str` | `Path` + `str` | `str` |
| Élagage | non | non | oui | oui |
| Disponible | 3.4+ | toujours | 3.12+ | toujours |

### Références officielles

- `pathlib` : https://docs.python.org/3/library/pathlib.html
- `os.path` : https://docs.python.org/3/library/os.path.html
- `glob` : https://docs.python.org/3/library/glob.html
- PEP 428 : https://peps.python.org/pep-0428/
- Notes de version (Nouveautés de chaque version) : https://docs.python.org/3/whatsnew/

## Module `stat` : métadonnées et permissions des fichiers

### Présentation

`stat` définit des **constantes** et des **fonctions** pour interpréter le résultat de `os.stat()`, `os.lstat()` et `os.fstat()` : type de fichier, bits de permission, attributs spécifiques (Windows, BSD). Il ne fait **aucun accès disque** : il décode des **entiers** (`st_mode`).

### Objectif

Décoder `st_mode` (type + permissions) ; construire des masques pour `os.chmod` ; interpréter les attributs Windows (`st_file_attributes`) et BSD (`st_flags`) ; auditer des permissions.

### Installation

Aucune.

### Importation

```python
import stat
import os
```

### Architecture et fonctionnement

#### Structure de `st_mode`

```
Bits (octal)   0o  F  F  S  U  G  O
Exemple fichier : 0o100644   (type 0o100000 = fichier ; droits 0o644)
Exemple dossier : 0o040755
```

| Partie | Masque | Fonction |
|---|---|---|
| **Type** | `S_IFMT` (`0o170000`) | `stat.S_IFMT(mode)` extrait le type |
| **Permissions** | `0o7777` | `stat.S_IMODE(mode)` extrait les droits (utilisables avec `os.chmod`) |
| setuid/setgid/sticky | `0o4000` / `0o2000` / `0o1000` | `S_ISUID`, `S_ISGID`, `S_ISVTX` |

#### Interprétation des 9 bits de droits

|  | Propriétaire (U) | Groupe (G) | Autres (O) |
|---|---|---|---|
| Lecture | `S_IRUSR` `0o400` | `S_IRGRP` `0o040` | `S_IROTH` `0o004` |
| Écriture | `S_IWUSR` `0o200` | `S_IWGRP` `0o020` | `S_IWOTH` `0o002` |
| Exécution | `S_IXUSR` `0o100` | `S_IXGRP` `0o010` | `S_IXOTH` `0o001` |

Sur un **dossier** : `r` = lister, `w` = créer/supprimer des entrées, `x` = traverser.

#### Ce que Windows fournit

Windows : `st_mode` est **synthétisé** : type correct, mais droits réduits à « lecture seule ou non » (`0o444`/`0o666`, `x` selon l'extension). Les vrais attributs : `st_file_attributes` (masque `FILE_ATTRIBUTE_*`) et `st_reparse_tag` (liens/jonctions).

### API complète et inventaire

#### Fonctions

| Fonction | Retour |
|---|---|
| `S_ISDIR(mode)` | Dossier ? |
| `S_ISREG(mode)` | Fichier régulier ? |
| `S_ISLNK(mode)` | Lien symbolique ? (n'a de sens qu'avec `lstat`) |
| `S_ISSOCK(mode)` | Socket ? |
| `S_ISFIFO(mode)` | Tube nommé ? |
| `S_ISCHR(mode)` | Périphérique caractère ? |
| `S_ISBLK(mode)` | Périphérique bloc ? |
| `S_ISDOOR(mode)` | *Door* (Solaris) ; **toujours `False`** ailleurs |
| `S_ISPORT(mode)` | *Event port* (Solaris) ; toujours `False` ailleurs |
| `S_ISWHT(mode)` | *Whiteout* (BSD/union FS) ; toujours `False` ailleurs |
| `S_IMODE(mode)` | Bits de permission (`mode & 0o7777`) |
| `S_IFMT(mode)` | Bits de **type** (`mode & 0o170000`) |
| `filemode(mode)` | Chaîne de type `'-rwxr-xr-x'` (3.3) |

#### Constantes de type

`S_IFSOCK`, `S_IFLNK`, `S_IFREG`, `S_IFBLK`, `S_IFDIR`, `S_IFCHR`, `S_IFIFO`, `S_IFDOOR`, `S_IFPORT`, `S_IFWHT`.

#### Constantes de permission

`S_ISUID`, `S_ISGID`, `S_ISVTX`, `S_ENFMT` (alias historique de `S_ISGID`), `S_IRWXU`, `S_IRUSR`, `S_IWUSR`, `S_IXUSR`, `S_IRWXG`, `S_IRGRP`, `S_IWGRP`, `S_IXGRP`, `S_IRWXO`, `S_IROTH`, `S_IWOTH`, `S_IXOTH`, ainsi que les synonymes historiques `S_IREAD`, `S_IWRITE`, `S_IEXEC` (= `S_IRUSR`, `S_IWUSR`, `S_IXUSR`).

#### Indices de tuple `stat`

`ST_MODE`, `ST_INO`, `ST_DEV`, `ST_NLINK`, `ST_UID`, `ST_GID`, `ST_SIZE`, `ST_ATIME`, `ST_MTIME`, `ST_CTIME` (indices pour l'**ancien accès par tuple** : `os.stat(p)[stat.ST_SIZE]`).

#### Drapeaux de fichier (`st_flags`, BSD/macOS)

`UF_NODUMP`, `UF_IMMUTABLE`, `UF_APPEND`, `UF_OPAQUE`, `UF_NOUNLINK`, `UF_COMPRESSED`, `UF_HIDDEN`, `SF_ARCHIVED`, `SF_IMMUTABLE`, `SF_APPEND`, `SF_NOUNLINK`, `SF_SNAPSHOT`.

#### Attributs Windows (`st_file_attributes`)

`FILE_ATTRIBUTE_ARCHIVE`, `FILE_ATTRIBUTE_COMPRESSED`, `FILE_ATTRIBUTE_DEVICE`, `FILE_ATTRIBUTE_DIRECTORY`, `FILE_ATTRIBUTE_ENCRYPTED`, `FILE_ATTRIBUTE_HIDDEN`, `FILE_ATTRIBUTE_INTEGRITY_STREAM`, `FILE_ATTRIBUTE_NORMAL`, `FILE_ATTRIBUTE_NOT_CONTENT_INDEXED`, `FILE_ATTRIBUTE_NO_SCRUB_DATA`, `FILE_ATTRIBUTE_OFFLINE`, `FILE_ATTRIBUTE_READONLY`, `FILE_ATTRIBUTE_REPARSE_POINT`, `FILE_ATTRIBUTE_SPARSE_FILE`, `FILE_ATTRIBUTE_SYSTEM`, `FILE_ATTRIBUTE_TEMPORARY`, `FILE_ATTRIBUTE_VIRTUAL` ; étiquettes de points d'analyse : `IO_REPARSE_TAG_SYMLINK`, `IO_REPARSE_TAG_MOUNT_POINT`, `IO_REPARSE_TAG_APPEXECLINK`.

#### Attributs de `os.stat_result` (résumé)

| Attribut | Remarque |
|---|---|
| `st_mode`, `st_ino`, `st_dev`, `st_nlink`, `st_uid`, `st_gid`, `st_size` | portables (Windows `uid`/`gid` = 0) |
| `st_atime`, `st_mtime`, `st_ctime` (`float`) et `*_ns` (`int`) | `ctime` : Linux changement de métadonnées ; Windows création |
| `st_birthtime` (+ `_ns` 3.12) | macOS BSD ; Windows depuis 3.12 |
| `st_blocks`, `st_blksize`, `st_rdev` | Unix |
| `st_flags` | BSD/macOS |
| `st_file_attributes`, `st_reparse_tag` | Windows |
| `st_fstype`, `st_gen`, `st_rsize`, `st_creator`, `st_type` | plateformes spécifiques (Solaris, anciens Mac) |

### Explication individuelle de chaque API

#### Tests de type : `S_ISDIR`, `S_ISREG`, `S_ISLNK`, `S_ISSOCK`, `S_ISFIFO`, `S_ISCHR`, `S_ISBLK`

- **Paramètre.** `mode` : `int` (`st_mode`). **Retour.** `bool`. Aucune exception hors `TypeError`.
- `S_ISLNK` n'est vrai qu'avec **`os.lstat`** : `os.stat` suit le lien et décrit la **cible**.

```python
import os, stat

def kind(path: str) -> str:
    mode = os.lstat(path).st_mode             # lstat : ne suit pas les liens
    if stat.S_ISLNK(mode):  return "lien symbolique"
    if stat.S_ISDIR(mode):  return "dossier"
    if stat.S_ISREG(mode):  return "fichier"
    if stat.S_ISSOCK(mode): return "socket"
    if stat.S_ISFIFO(mode): return "tube nommé"
    if stat.S_ISCHR(mode):  return "périphérique caractère"
    if stat.S_ISBLK(mode):  return "périphérique bloc"
    return "autre"

for p in (".", "/dev/null", "/dev/sda"):
    try:
        print(p, "->", kind(p))
    except OSError as exc:
        print(p, "->", exc.strerror)
```

#### `S_ISDOOR`, `S_ISPORT`, `S_ISWHT`

Existent **partout** mais retournent `False` si la plateforme ne les définit pas (Solaris pour *door*/*port*, BSD pour *whiteout*). Utiles pour du code strictement portable.

#### `stat.S_IMODE(mode)` et `stat.S_IFMT(mode)`

```python
import os, stat
mode = os.stat("script.sh").st_mode
print(oct(mode))                    # ex. 0o100755
print(oct(stat.S_IMODE(mode)))      # 0o755  : droits seuls
print(oct(stat.S_IFMT(mode)))       # 0o100000 : type seul
print(stat.S_IFMT(mode) == stat.S_IFREG)
```

`S_IMODE` retourne une valeur **acceptée par `os.chmod`** ; `S_IFMT` est comparé aux constantes `S_IF*`.

#### `stat.filemode(mode)` (3.3)

Retourne la représentation façon `ls -l` : 1er caractère = type (`-`, `d`, `l`, `c`, `b`, `p`, `s`), puis `rwx` pour U/G/O ; `s`/`S` (setuid/setgid), `t`/`T` (sticky) à la place de `x`.

```python
print(stat.filemode(0o100644))   # -rw-r--r--
print(stat.filemode(0o040755))   # drwxr-xr-x
print(stat.filemode(0o041777))   # drwxrwxrwt   (sticky, ex. /tmp)
print(stat.filemode(0o104755))   # -rwsr-xr-x   (setuid)
print(stat.filemode(0o120777))   # lrwxrwxrwx
```

Windows : Sous Windows les droits affichés sont **fictifs** (ex. `-rw-rw-rw-` ou `-r--r--r--`).

#### Constantes de permission

```python
import os, stat

path = "script.sh"
mode = os.stat(path).st_mode

# Ajouter le droit d'exécution pour le propriétaire, sans toucher aux autres bits
os.chmod(path, stat.S_IMODE(mode) | stat.S_IXUSR)

# Retirer l'écriture pour groupe et autres
os.chmod(path, stat.S_IMODE(os.stat(path).st_mode) & ~(stat.S_IWGRP | stat.S_IWOTH))

# Droits exacts 0o640
os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP)
```

 `os.chmod(path, mode)` **remplace** tous les bits : lire d'abord le mode actuel pour le modifier. `S_IREAD`/`S_IWRITE`/`S_IEXEC` sont des synonymes historiques de `S_IRUSR`/`S_IWUSR`/`S_IXUSR` (Windows : `S_IWRITE` = retirer l'attribut lecture seule).

#### `S_ISUID`, `S_ISGID`, `S_ISVTX`, `S_ENFMT`

- `S_ISUID` : le programme s'exécute avec l'UID du **propriétaire** (vecteur d'élévation de privilèges).
- `S_ISGID` : fichier : GID du groupe ; dossier : les nouveaux éléments **héritent du groupe**.
- `S_ISVTX` (*sticky*) sur un dossier : seuls le propriétaire du fichier/du dossier (ou root) peuvent supprimer/renommer (ex. `/tmp`).
- `S_ENFMT` : alias historique de `S_ISGID` (verrouillage obligatoire, System V).

#### Indices `ST_*`

```python
size = os.stat("fichier")[stat.ST_SIZE]       # style ancien ; préférer os.stat(...).st_size
```

#### Drapeaux `UF_*`/`SF_*` (macOS/BSD)

```python
info = os.stat("fichier")
flags = getattr(info, "st_flags", 0)
print("immuable utilisateur :", bool(flags & stat.UF_IMMUTABLE))
```

`os.chflags` (macOS/BSD) permet de les modifier ; `SF_*` (système) nécessitent root.

#### Attributs Windows

```python
import os, stat

def windows_flags(path: str) -> dict[str, bool]:
    info = os.stat(path)
    attributes = getattr(info, "st_file_attributes", 0)        # absent hors Windows
    return {
        "lecture_seule": bool(attributes & stat.FILE_ATTRIBUTE_READONLY),
        "cache": bool(attributes & stat.FILE_ATTRIBUTE_HIDDEN),
        "systeme": bool(attributes & stat.FILE_ATTRIBUTE_SYSTEM),
        "point_analyse": bool(attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT),   # lien/jonction
    }
```

 Pour définir ces attributs, `os.chmod` n'agit que sur la lecture seule ; il faut `ctypes` (`SetFileAttributesW`) ou `attrib` via `subprocess` (volet « Administration Windows » (à venir)).
Les constantes `FILE_ATTRIBUTE_*` existent dans le module sur toutes les plateformes ; seul `st_file_attributes` est propre à Windows.

#### Attributs de `stat_result` : règles d'usage

- Utiliser **`st_mtime_ns`** (entier) pour comparer des dates : les `float` perdent en précision.
- `st_ino`/`st_dev` (Linux) identifient un fichier de façon unique (détection de liens durs, `samefile`).
- `st_nlink > 1` → liens durs.
- `st_blocks * 512` : espace réellement alloué (fichiers *sparse* : inférieur à `st_size`).
- `st_ctime` Windows : création (avertissement de dépréciation en 3.12 → utiliser `st_birthtime`) *(à vérifier)*.

### Exemples pratiques

#### Audit de permissions dangereuses (Linux)

```python
"""permscan.py — repère fichiers/dossiers à permissions risquées (lecture seule, sans suivre les liens)."""
from __future__ import annotations

import os
import stat
import sys


def scan(root: str):
    for dirpath, dirnames, filenames in os.walk(root, onerror=lambda e: print(f"! {e.filename}: {e.strerror}", file=sys.stderr)):
        for name in dirnames + filenames:
            full = os.path.join(dirpath, name)
            try:
                mode = os.lstat(full).st_mode
            except OSError:
                continue
            if stat.S_ISLNK(mode):
                continue
            if stat.S_ISDIR(mode) and mode & stat.S_IWOTH and not mode & stat.S_ISVTX:
                yield "dossier modifiable par tous SANS sticky", full, stat.filemode(mode)
            elif stat.S_ISREG(mode):
                if mode & stat.S_IWOTH:
                    yield "fichier modifiable par tous", full, stat.filemode(mode)
                if mode & (stat.S_ISUID | stat.S_ISGID):
                    yield "setuid/setgid", full, stat.filemode(mode)


if __name__ == "__main__":
    for reason, path, symbolic in scan(sys.argv[1] if len(sys.argv) > 1 else "."):
        print(f"{symbolic}  {reason:45} {path}")
```

Lancement : `python permscan.py /usr/local`. Windows : les bits `S_IWOTH`… sont fictifs → résultats non significatifs (voir la volet « Administration Windows » (à venir) pour les ACL).

#### Détecter les liens durs et fichiers *sparse*

```python
import os

def describe_storage(path: str) -> str:
    info = os.lstat(path)
    allocated = getattr(info, "st_blocks", None)
    parts = [f"taille={info.st_size}", f"liens durs={info.st_nlink}"]
    if allocated is not None:
        parts.append(f"alloué={allocated * 512}")
        if allocated * 512 < info.st_size:
            parts.append("(sparse probable)")
    return ", ".join(parts)
```

### Cas d'utilisation réels

Audits de sécurité, vérification de droits de fichiers sensibles (clés SSH `0o600`), outils de sauvegarde (détection de types spéciaux), logique de `chmod` précise, analyse d'attributs Windows (cachés/système), gestionnaires de fichiers.

### Spécificités Windows

`st_mode` approximatif ; utiliser `st_file_attributes`/`st_reparse_tag` ; `S_ISLNK` n'est vrai que pour de vrais liens symboliques (les **jonctions** sont des points d'analyse : `os.path.isjunction` 3.12, `FILE_ATTRIBUTE_REPARSE_POINT`) ; les droits réels reposent sur les **ACL** (hors module `stat`).

### Spécificités Linux

Pleine sémantique POSIX ; ACL POSIX étendues et *capabilities* **non visibles** via `stat` ; attributs de fichier `chattr` (immuable, append-only) hors `st_mode` ; `S_ISDOOR`/`S_ISPORT` toujours faux.

### Sécurité

1. **`os.lstat`** pour les audits : ne pas suivre les liens.
2. Vérifier `S_ISUID`/`S_ISGID` : fichiers privilégiés.
3. Dossiers `S_IWOTH` sans `S_ISVTX` : n'importe qui peut supprimer les fichiers des autres.
4. Clés/secrets : `0o600` ; contrôler `S_IMODE(mode) & 0o077 == 0`.
5. Ne pas se fier aux droits Windows rapportés par `stat`.
6. Course (TOCTOU) entre `stat` et l'action : préférer des opérations atomiques (`os.open` avec `O_NOFOLLOW`, `dir_fd`).

```python
def is_private(path: str) -> bool:
    mode = os.lstat(path).st_mode
    return stat.S_ISREG(mode) and (stat.S_IMODE(mode) & 0o077) == 0
```

### Performance

`stat` est un appel système par fichier : réutiliser les résultats (`DirEntry.stat()` avec `scandir`, mis en cache) ; les tests `S_IS*` sont de simples opérations binaires, quasi gratuites.

### Alternatives

`pathlib` (`Path.is_dir()`, `Path.stat()`, `Path.owner()`), `os.path.isdir/isfile/islink`, `DirEntry.is_dir()`, `os.access`, `pwd`/`grp` pour les noms, `getfacl`/`icacls` pour les ACL (via `subprocess`).

### Comparaisons

| Besoin | `stat.S_IS*(os.lstat(p).st_mode)` | `Path.is_*()` | `os.path.is*` |
|---|---|---|---|
| Ne pas suivre les liens | **oui** (`lstat`) | par défaut suit (`follow_symlinks` selon version) | `islink` seulement |
| Types rares (FIFO, socket, bloc) | **tous** | la plupart | non |
| Un seul appel système | **oui** (réutilisable) | un par test | un par test |

### Références officielles

**Références** : https://docs.python.org/3/library/stat.html · https://docs.python.org/3/library/os.html#os.stat_result

## Module `glob` : rechercher des fichiers par motif

### Présentation

`glob` trouve les chemins correspondant à un **motif de style shell** (`*`, `?`, `[...]`) en **parcourant le disque**. C'est un module de recherche (contrairement à `fnmatch`, qui compare des chaînes sans accès disque).

### Objectif

Lister des fichiers par motif ; utiliser la récursivité (`**`) ; maîtriser `root_dir`, `include_hidden` ; échapper les motifs ; comprendre les différences avec `pathlib`.

### Installation

Aucune.

### Importation

```python
import glob
```

### Architecture et fonctionnement

- Le motif est découpé par séparateurs ; chaque segment avec « magie » (`*`, `?`, `[`) est comparé via `fnmatch` aux entrées du dossier correspondant (lecture avec `os.scandir`).
- Syntaxe : `*` (0+ caractères, hors séparateur), `?` (1 caractère), `[abc]`, `[a-z]`, `[!abc]` ; `**` (récursif, **seulement avec `recursive=True`**).
- **Pas d'expansion** : ni `~`, ni variables d'environnement, ni accolades `{a,b}`.
- Les noms commençant par `.` ne sont **pas** retournés par `*` (sauf `include_hidden=True`, 3.11+).
- Les erreurs d'accès (`OSError`) pendant le parcours sont **ignorées silencieusement**.
- Les liens cassés sont retournés (test d'existence sans suivre).
- Les résultats ont le **même préfixe** que le motif (relatif/absolu).

```mermaid
flowchart LR
    P["motif 'src/**/*.py'"] --> S[Découpage en segments]
    S --> L[scandir des dossiers]
    L --> F[fnmatch sur chaque nom]
    F --> R[Liste ou itérateur de chemins]
```

### API complète et inventaire

| API | Depuis | Rôle |
|---|---|---|
| `glob.glob(pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False)` | `root_dir`, `dir_fd` : 3.10 ; `include_hidden` : 3.11 | Liste |
| `glob.iglob(...)` (mêmes paramètres) | idem | Itérateur |
| `glob.escape(pathname)` | 3.4 | Échappe `*`, `?`, `[` |
| `glob.translate(pat, *, recursive=False, include_hidden=False, seps=None)` | **3.13** | Motif glob → expression régulière (chaîne) |

Non documentés (**API internes**, à ne pas utiliser) : `glob.glob0`, `glob.glob1`, `glob.has_magic`.

### Explication individuelle de chaque API

#### `glob.glob(pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False)`

| Paramètre | Type | Défaut | Rôle |
|---|---|---|---|
| `pathname` | `str`/`bytes`/`PathLike` | — | Motif (relatif ou absolu) |
| `root_dir` | chemin | `None` | Base de recherche ; les résultats sont **relatifs à `root_dir`** (comme si le CWD était `root_dir`) |
| `dir_fd` | `int` | `None` | Descripteur de dossier (Unix) |
| `recursive` | `bool` | `False` | `**` correspond à 0+ dossiers |
| `include_hidden` | `bool` | `False` | `*`/`**` incluent `.nom` |

- **Retour.** `list` de chemins, **ordre arbitraire**. Aucun résultat → `[]` (pas d'exception).
- Un motif terminé par un séparateur ne retourne que des **répertoires**.

```python
import glob

print(glob.glob("*.txt"))                                # niveau courant
print(sorted(glob.glob("src/**/*.py", recursive=True)))  # récursif (tri explicite)
print(glob.glob("*", root_dir="/etc")[:5])               # relatif à /etc (3.10+)
print(glob.glob("data/*/"))                              # sous-dossiers de data
print(glob.glob(".*"))                                   # fichiers cachés (motif commençant par .)
print(glob.glob("*", include_hidden=True))               # 3.11+
```

**Erreurs fréquentes.**
- Oublier `recursive=True` : `**` se comporte alors comme `*`.
- Supposer un **tri** (non garanti).
- Motifs contenant des `[`/`*` littéraux dans un nom : échapper ([`glob.escape(pathname)`](#globescapepathname)).
- Windows : utiliser `\` pour échapper (impossible : c'est le séparateur) → `glob.escape`.
- Croire que `~` est étendu : `os.path.expanduser` d'abord.
- Charger des millions de résultats en liste : préférer `iglob`.

**Windows vs Linux.** Windows la comparaison est **insensible à la casse** (via `normcase`/système de fichiers) ; Linux sensible. Motifs absolus Windows : `glob.glob(r"C:\Users\*")`. Récursion `**` : `glob` suit les liens vers des dossiers *(à vérifier)* — `pathlib` ne le fait pas par défaut : risque de boucles.

#### `glob.iglob(pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False)`

Même rôle que `glob` mais retourne un **itérateur paresseux**.

```python
import glob
for path in glob.iglob("**/*.log", recursive=True):
    print(path)
    break                       # arrêt anticipé possible : pas de liste complète en mémoire
```

#### `glob.escape(pathname)`

Échappe les caractères spéciaux (`*`, `?`, `[`) en les plaçant entre crochets (`[*]`) pour les traiter littéralement. Windows : les lecteurs/UNC ne sont pas échappés.

```python
import glob
name = "rapport[v2]*.txt"
print(glob.escape(name))                               # rapport[[]v2][*].txt
print(glob.glob(glob.escape("dossier[1]") + "/*"))     # contenu d'un dossier littéralement nommé 'dossier[1]'
```

Chaque caractère spécial (`[`, `*`, `?`) est encadré par `[ ]` pour être traité littéralement ; le `]` seul n'a pas besoin d'être échappé.

**Usage.** Toujours échapper la partie **variable/non fiable** d'un motif.

```python
def files_with_prefix(user_prefix: str) -> list[str]:
    return glob.glob(glob.escape(user_prefix) + "*")
```

#### `glob.translate(pat, *, recursive=False, include_hidden=False, seps=None)` (3.13)

Convertit un motif glob en **chaîne d'expression régulière** capable de correspondre aux chemins complets (utile pour filtrer sans accès disque).

```python
import glob, re
regex = re.compile(glob.translate("src/**/*.py", recursive=True, include_hidden=True))
print(bool(regex.match("src/pkg/mod.py")))
```

(Disponible uniquement en 3.13+ ; avant : `fnmatch.translate`, moins fidèle pour les chemins.)

### Exemples pratiques

#### Trouver les 5 plus gros `.log`

```python
import glob, os

logs = glob.glob("**/*.log", recursive=True)
sized = []
for path in logs:
    try:
        sized.append((os.path.getsize(path), path))
    except OSError:
        continue                      # fichier disparu / droits
for size, path in sorted(sized, reverse=True)[:5]:
    print(f"{size:>12} {path}")
```

#### Exclusions avec `glob` (post-filtrage)

```python
import glob, os
excluded = {".git", "node_modules", "__pycache__"}
sources = [
    p for p in glob.iglob("**/*.py", recursive=True)
    if not excluded.intersection(p.replace("\\", "/").split("/"))
]
```

### Cas d'utilisation réels

Collecte de fichiers de données (`data/*.csv`), rotation de logs (`app.log.*`), scripts de build, tests (`tests/test_*.py`).

### Spécificités Windows

Casse insensible ; `\` séparateur (donc pas d'échappement) ; lecteurs (`C:`) ; chemins longs ; fichiers cachés = attribut Windows (≠ nom commençant par `.`) : `glob` ne tient compte **que du nom**.

### Spécificités Linux

Casse sensible ; fichiers cachés = préfixe `.` ; liens symboliques et boucles possibles avec `**` ; permissions : dossiers illisibles ignorés silencieusement.

### Sécurité

- **Injection de motif** : un utilisateur fournissant `*` ou `../*` peut lister des fichiers inattendus ; `glob.escape` + validation du résultat (`realpath` + `commonpath`, voir [`os`](#module-os--interagir-avec-le-système-dexploitation)).
- Les erreurs étant ignorées, un parcours peut paraître complet alors qu'il ne l'est pas (permissions) : ne pas en déduire l'absence d'un fichier.
- Ne pas utiliser `glob` comme contrôle d'accès.

### Performance

- `iglob` pour de grands volumes ; `root_dir` évite de reconstruire des préfixes ; `**` parcourt tout l'arbre (coûteux) ; éviter `**/*` sur un disque entier.
- Pour des exclusions de dossiers : `os.walk`/`Path.walk` avec élagage plus efficace.

### Alternatives

`pathlib.Path.glob/rglob` (objets `Path`, fichiers cachés inclus), `os.walk` + `fnmatch.filter`, `os.scandir`, `fd`/`find` via `subprocess`, `wcmatch` (tiers : accolades, exclusions).

### Comparaisons

| Critère | `glob.glob` | `Path.glob` | `os.walk`+`fnmatch` |
|---|---|---|---|
| Fichiers cachés | non (sauf `include_hidden`) | **oui** | oui |
| Retour | `list[str]` | itérateur de `Path` | tuples |
| Récursif | `recursive=True` | `rglob` / `**` | oui |
| Élagage | non | non | **oui** |

### Références officielles

**Références** : https://docs.python.org/3/library/glob.html

## Module `fnmatch` : filtrer des noms par motif

### Présentation

`fnmatch` compare des **chaînes** à des motifs de style shell, **sans accès disque**. C'est le moteur utilisé par `glob`, `shutil.ignore_patterns` et `Path.match` (partiellement).

### Objectif

Tester/filtrer des noms par motif ; comprendre la **normalisation de casse** selon l'OS ; convertir un motif en expression régulière.

### Installation

Aucune.

### Importation

```python
import fnmatch
```

### Architecture et fonctionnement

Syntaxe : `*` (**tout, y compris `/`**), `?`, `[seq]`, `[!seq]`. Aucune règle spéciale pour les séparateurs de chemin ni pour les points initiaux. Les motifs sont convertis en expressions régulières (mises en cache).

 Contrairement à `glob`, **`*` correspond aussi à `/`** : `fnmatch("a/b/c.py", "*.py")` est vrai.

### API complète et inventaire

| API | Rôle |
|---|---|
| `fnmatch.fnmatch(name, pat)` | Teste, **avec normalisation de casse** selon l'OS |
| `fnmatch.fnmatchcase(name, pat)` | Teste, **sensible à la casse** partout |
| `fnmatch.filter(names, pat)` | Retourne la liste des noms correspondants (normalisation comme `fnmatch`) |
| `fnmatch.translate(pat)` | Motif → chaîne d'expression régulière |

### Explication individuelle de chaque API

#### `fnmatch.fnmatch(name, pat)`

- **Paramètres.** `name` (`str`), `pat` (`str`). **Retour.** `bool`.
- **Normalisation.** Applique `os.path.normcase` aux deux : Windows minuscules et `/`→`\` ; Linux aucune modification.

```python
import fnmatch
print(fnmatch.fnmatch("Rapport.TXT", "*.txt"))     # Windows True ; Linux False
print(fnmatch.fnmatch("a/b/c.py", "*.py"))         # True : * franchit les '/'
print(fnmatch.fnmatch("fichier1.log", "fichier[0-9].log"))   # True
print(fnmatch.fnmatch("fichierA.log", "fichier[!0-9].log"))  # True
```

#### `fnmatch.fnmatchcase(name, pat)`

Comparaison **exactement sensible à la casse**, sans normalisation : comportement identique sur tous les OS → **recommandé pour du code portable et déterministe**.

```python
print(fnmatch.fnmatchcase("Rapport.TXT", "*.txt"))   # False partout
```

#### `fnmatch.filter(names, pat)`

Retourne la sous-liste de `names` correspondant à `pat` (plus rapide qu'une boucle car le motif est compilé une fois).

```python
names = ["a.py", "b.txt", "c.PY", "test_x.py"]
print(fnmatch.filter(names, "*.py"))        # Linux ['a.py', 'test_x.py'] ; Windows inclut 'c.PY'
print([n for n in names if fnmatch.fnmatchcase(n, "test_*.py")])
```

#### `fnmatch.translate(pat)`

Retourne le motif sous forme de **chaîne regex** (à compiler avec `re.compile`). Le format exact (ex. `(?s:.*\.py)\Z`) peut varier selon la version.

```python
import fnmatch, re
regex = re.compile(fnmatch.translate("*.py"))
print(regex.pattern)                      # (?s:.*\.py)\Z  (selon version)
print(bool(regex.match("main.py")))       # True
```

**Usage.** Compiler une fois et réutiliser sur des millions de noms ; combiner plusieurs motifs (`|`).

```python
patterns = ["*.py", "*.pyi", "test_*"]
combined = re.compile("|".join(fnmatch.translate(p) for p in patterns))
print(bool(combined.match("x.pyi")))
```

### Exemples pratiques

#### Filtre d'exclusion de type `.gitignore` simplifié

```python
import fnmatch
import os

def is_ignored(relative_path: str, patterns: list[str]) -> bool:
    """Vrai si un composant du chemin ou le chemin entier correspond à un motif."""
    posix = relative_path.replace(os.sep, "/")
    parts = posix.split("/")
    for pattern in patterns:
        if fnmatch.fnmatchcase(posix, pattern):
            return True
        if any(fnmatch.fnmatchcase(part, pattern) for part in parts):
            return True
    return False

IGNORED = ["__pycache__", "*.pyc", ".git", "build/*"]
print(is_ignored("src/__pycache__/m.pyc", IGNORED))   # True
print(is_ignored("src/main.py", IGNORED))             # False
```

#### Parcours avec élagage et motifs

```python
import fnmatch, os

def find(root: str, include: str, exclude_dirs: list[str]):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not any(fnmatch.fnmatchcase(d, p) for p in exclude_dirs)]
        for name in fnmatch.filter(filenames, include):
            yield os.path.join(dirpath, name)

for path in find(".", "*.py", [".git", "__pycache__", ".venv"]):
    print(path)
```

### Cas d'utilisation réels

Filtres d'exclusion (sauvegarde, linters), listes d'inclusion de logs, routage de noms de fichiers, `copytree(ignore=…)`.

### Spécificités Windows

`fnmatch`/`filter` normalisent la casse **et** les séparateurs ; pour une logique identique à Linux : `fnmatchcase`. Chemins avec `\` : convertir en `/` avant d'appliquer vos motifs « style POSIX ».

### Spécificités Linux

Pas de normalisation ; sensible à la casse ; `*` franchit `/`.

### Sécurité

- Motifs fournis par l'utilisateur → coût regex (les motifs glob convertis sont généralement sûrs, mais éviter des motifs gigantesques) ; limiter la longueur.
- `fnmatch` **ne protège pas** contre le path traversal : `fnmatch("../etc/passwd", "*")` est vrai. Ne jamais l'utiliser comme contrôle d'accès.
- Différence de casse Windows/Linux = contournements possibles de listes d'exclusion : normaliser explicitement.

### Performance

`filter` et `translate` + `re.compile` (compilé une seule fois) pour de gros volumes ; `fnmatch`/`fnmatchcase` utilisent un cache interne limité : pour très nombreux motifs distincts, précompiler vous-même.

### Alternatives

`re`, `pathlib.PurePath.match`/`full_match` (3.13), `glob.translate` (3.13, motifs de chemins), `wcmatch`, `pathspec` (tiers, syntaxe `.gitignore` complète).

### Comparaisons

| Critère | `fnmatch` | `glob` | `PurePath.match` |
|---|---|---|---|
| Accès disque | non | oui | non |
| `*` franchit `/` | **oui** | non | non |
| Normalisation de casse OS | oui (sauf `fnmatchcase`) | via FS | selon flavour |
| Cible | chaînes | chemins du disque | objets chemin |

### Références officielles

**Références** : https://docs.python.org/3/library/fnmatch.html

## Module `shutil` : copier, déplacer et archiver

> **Note de vérification.** Rédigé à partir de la documentation officielle telle que je la connais, sans relecture en ligne pendant la rédaction. Les mentions de version sont à confirmer sur https://docs.python.org/3/library/shutil.html (et pages `glob`, `fnmatch`). Les points incertains sont marqués *(à vérifier)*.

### Présentation

`shutil` (« shell utilities ») fournit des opérations de **haut niveau** sur les fichiers et collections de fichiers : copie, déplacement, suppression récursive, archives, espace disque, recherche d'exécutables, taille du terminal. Là où `os` expose des appels système unitaires, `shutil` offre des opérations composites (copier une arborescence, supprimer un dossier plein).

```mermaid
flowchart LR
    S[shutil] --> C[Copie<br/>copyfileobj copyfile copymode copystat copy copy2 copytree]
    S --> M[Déplacement / suppression<br/>move rmtree]
    S --> A[Archives<br/>make_archive unpack_archive formats]
    S --> I[Infos<br/>disk_usage which get_terminal_size chown]
```

> **Avertissement du cahier officiel.** Même les fonctions de copie de plus haut niveau **ne copient pas toutes les métadonnées** (propriétaires, ACL, forks de ressources macOS, date de création Windows…).

### Objectif

Copier, déplacer, supprimer et archiver en sachant **ce qui est préservé** (données, droits, dates, attributs étendus) ; gérer les erreurs multiples de `copytree` ; supprimer sans danger avec `rmtree` ; créer/extraire des archives de façon sûre (`filter`).

### Installation

Aucune : bibliothèque standard.

### Importation

```python
import shutil
from shutil import copy2, copytree, rmtree, move          # possible
# Exceptions
from shutil import Error, SameFileError, SpecialFileError, ReadError, RegistryError
```

### Architecture et fonctionnement

#### Hiérarchie de copie

| Fonction | Contenu | Droits (mode) | Dates / flags / xattrs | Destination = dossier ? | Retour |
|---|---|---|---|---|---|
| `copyfileobj(fsrc, fdst)` | flux → flux | — | — | non (objets fichiers) | `None` |
| `copyfile(src, dst)` | Oui | Non | Non | **non** (nom complet requis) | `dst` |
| `copymode(src, dst)` | Non | Oui | Non | non | `None` |
| `copystat(src, dst)` | Non | Oui | Oui (+ xattrs Linux) | non | `None` |
| `copy(src, dst)` | Oui | Oui | Non | **oui** | chemin copié |
| `copy2(src, dst)` | Oui | Oui | Oui (`copystat`) | **oui** | chemin copié |
| `copytree(src, dst)` | arbre | via `copy2` (défaut) | via `copy2` | `dst` ne doit pas exister* | `dst` |

\* sauf `dirs_exist_ok=True` (3.8+).

#### Copie rapide (3.8+)

`copyfile`, `copy`, `copy2`, `copytree` et `move` utilisent des appels « zéro copie » quand la plateforme le permet : Linux `sendfile`/`copy_file_range`, macOS `fcopyfile`, Windows lecture/écriture avec un **tampon plus grand (1 Mio)**. Ils retombent sur une boucle de lecture/écriture sinon.

#### Exceptions

| Exception | Cause |
|---|---|
| `shutil.Error` (sous-classe d'`OSError`) | Erreur générique ; pour `copytree`, `args[0]` est une **liste de tuples** `(src, dst, message)` |
| `shutil.SameFileError` | Source et destination identiques (`copyfile`, `copy`, `copy2`) |
| `shutil.SpecialFileError` | Copie d'un fichier spécial (tube nommé…) |
| `shutil.ReadError` | Archive illisible dans `unpack_archive` |
| `shutil.RegistryError` | Format d'archive/dépaquetage mal enregistré |
| `shutil.ExecError` | Définie par le module, **historique** (non utilisée par l'API actuelle) |
| `FileNotFoundError`, `PermissionError`, `IsADirectoryError`, `FileExistsError`, `OSError` | Comme dans `os` |

### API complète et inventaire

| Catégorie | API | Depuis / remarque |
|---|---|---|
| Copie de fichier | `copyfileobj`, `copyfile`, `copymode`, `copystat`, `copy`, `copy2` | `follow_symlinks` : 3.3 |
| Arborescences | `copytree`, `ignore_patterns`, `rmtree`, `rmtree.avoids_symlink_attacks` | `dirs_exist_ok` 3.8 ; `onexc` 3.12 ; `dir_fd` 3.11 |
| Déplacement | `move` | accepte `Path` depuis 3.9 |
| Disque / utilisateur | `disk_usage`, `chown` | `chown` Linux ; `dir_fd`/`follow_symlinks` pour `chown` : 3.13 *(à vérifier)* |
| Exécutables | `which` | |
| Archives | `make_archive`, `get_archive_formats`, `register_archive_format`, `unregister_archive_format`, `unpack_archive`, `get_unpack_formats`, `register_unpack_format`, `unregister_unpack_format` | `filter` : 3.12 (et correctifs de sécurité des branches antérieures) |
| Terminal | `get_terminal_size` | 3.3 |
| Exceptions | `Error`, `SameFileError`, `SpecialFileError`, `ReadError`, `RegistryError` (`ExecError` historique) | |

> Retiré : `shutil.copy_tree`/`distutils.dir_util.copy_tree` n'existent pas dans `shutil` (`distutils` retiré en 3.12). Le nom correct est **`copytree`**.

### Explication individuelle de chaque API

#### `shutil.copyfileobj(fsrc, fdst, length=0)`

- **Description.** Copie le contenu d'un objet fichier ouvert vers un autre, par blocs.
- **Paramètres.** `fsrc` : objet avec `read()` ; `fdst` : objet avec `write()` ; `length` (`int`, défaut `0` = taille de tampon par défaut ; 1 Mio Windows, 64 Kio ailleurs).
- **Retour.** `None`. **Exceptions.** `OSError`, `ValueError` (fichier fermé).
- Les deux flux doivent être de **même nature** (binaire/binaire ou texte/texte).

```python
import shutil, urllib.request
with urllib.request.urlopen("https://example.com/") as response, open("page.html", "wb") as out:
    shutil.copyfileobj(response, out, length=64 * 1024)      # copie en flux, sans tout charger
```

**Erreurs fréquentes.** Mélanger texte et binaire ; oublier que la position du flux source n'est **pas** remise à zéro ; ne pas fermer les flux. **Usage.** Copie flux↔fichier, téléchargements, `gzip`/`zipfile`.

#### `shutil.copyfile(src, dst, *, follow_symlinks=True)`

- **Description.** Copie le **contenu** (uniquement) ; `dst` est écrasé.
- **Paramètres.** `src`, `dst` : chemins (`str`/`PathLike`) — `dst` doit être un **nom de fichier complet**. `follow_symlinks=False` : si `src` est un lien, crée un lien (pas de copie du contenu).
- **Retour.** `dst`.
- **Exceptions.** `SameFileError`, `SpecialFileError`, `IsADirectoryError` (Linux)/`PermissionError` (Windows) si `dst` est un dossier, `FileNotFoundError`, `PermissionError`.

```python
import shutil
try:
    shutil.copyfile("a.txt", "b.txt")
    shutil.copyfile("a.txt", "a.txt")
except shutil.SameFileError:
    print("source et destination identiques")
```

**Quand l'utiliser.** Copie de données pures, sans conserver droits ni dates (la plus rapide des variantes « fichier »).

#### `shutil.copymode(src, dst, *, follow_symlinks=True)`

Copie **uniquement les bits de permission** (le fichier de destination doit exister). Windows : se limite à l'attribut lecture seule. Retour `None`.

#### `shutil.copystat(src, dst, *, follow_symlinks=True)`

Copie droits, dates d'accès/modification, *flags* (macOS BSD) et **attributs étendus** (Linux uniquement). Ne copie **ni** le propriétaire **ni** les ACL ; Windows la date de **création** n'est pas copiée.

```python
shutil.copyfile("a.txt", "b.txt")
shutil.copystat("a.txt", "b.txt")        # équivaut à ce que fait copy2 en plus de la copie
```

#### `shutil.copy(src, dst, *, follow_symlinks=True)`

Contenu **+ droits**. `dst` peut être un **répertoire** (le fichier garde son nom). Retourne le chemin du fichier créé.

```python
destination = shutil.copy("rapport.pdf", "archive/")     # → 'archive/rapport.pdf'
```

 Si `archive` **n'existe pas** (sans `/` final), le fichier est copié sous le nom `archive` : piège classique. Créer d'abord le dossier (`Path("archive").mkdir(exist_ok=True)`).

#### `shutil.copy2(src, dst, *, follow_symlinks=True)`

Comme `copy` + `copystat` (dates, flags, xattrs Linux). **C'est la variante par défaut de `copytree` et `move`.** Retourne le chemin créé.

 Même `copy2` ne préserve pas : propriétaire, ACL, date de création Windows, forks de ressources macOS, liens durs partagés.

#### `shutil.copytree(src, dst, symlinks=False, ignore=None, copy_function=copy2, ignore_dangling_symlinks=False, dirs_exist_ok=False)`

| Paramètre | Type | Défaut | Rôle |
|---|---|---|---|
| `src`, `dst` | chemins | — | `dst` **ne doit pas exister** (sauf `dirs_exist_ok=True`) |
| `symlinks` | `bool` | `False` | `False` : le **contenu** des cibles est copié ; `True` : les liens sont recréés **comme liens** |
| `ignore` | callable ou `None` | `None` | `ignore(dossier, noms) -> iterable de noms à ignorer` |
| `copy_function` | callable | `copy2` | `f(src, dst)` : ex. `shutil.copy` ou `shutil.copyfile` (plus rapide, sans métadonnées) |
| `ignore_dangling_symlinks` | `bool` | `False` | Ignorer les liens cassés quand `symlinks=False` |
| `dirs_exist_ok` | `bool` | `False` | (3.8) Autorise un `dst` existant, fusionne |

- **Retour.** `dst`. **Exceptions.** `FileExistsError` (dst existe), `shutil.Error` (agrège **toutes** les erreurs, levée à la fin).

```python
import shutil

try:
    shutil.copytree(
        "projet", "sauvegarde/projet",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git"),
        dirs_exist_ok=True,
    )
except shutil.Error as exc:
    for source, destination, message in exc.args[0]:       # liste de tuples
        print(f"échec {source} -> {destination} : {message}")
```

**`ignore` personnalisé :**

```python
def ignore_big_files(directory: str, names: list[str]) -> set[str]:
    import os
    return {n for n in names if os.path.isfile(os.path.join(directory, n))
            and os.path.getsize(os.path.join(directory, n)) > 10_000_000}

shutil.copytree("data", "data_light", ignore=ignore_big_files)
```

**Erreurs fréquentes.** Copier un dossier **dans lui-même** (`copytree("a", "a/b")` : récursion/erreur) ; oublier `dirs_exist_ok` ; ne pas gérer `shutil.Error` (certains fichiers sont déjà copiés quand l'erreur survient) ; `symlinks=False` + lien cyclique.

#### `shutil.ignore_patterns(*patterns)`

Fabrique une fonction `ignore` pour `copytree` à partir de motifs **`fnmatch`** (voir module [`fnmatch`](#module-fnmatch--filtrer-des-noms-par-motif)). Les motifs s'appliquent aux **noms** (pas aux chemins).

```python
ignore = shutil.ignore_patterns("*.tmp", "build", "node_modules")
```

#### `shutil.rmtree(path, ignore_errors=False, onerror=None, *, onexc=None, dir_fd=None)`

| Paramètre | Rôle | Version |
|---|---|---|
| `path` | Dossier à supprimer (un **lien symbolique** → `OSError`) | |
| `ignore_errors` | Ignorer toutes les erreurs | |
| `onerror(fonction, chemin, exc_info)` | Rappel avec le triplet `sys.exc_info()` | **déprécié 3.12** |
| `onexc(fonction, chemin, exception)` | Rappel avec l'**instance** d'exception | **3.12** |
| `dir_fd` | `path` relatif à un descripteur | 3.11, Unix |

- **Retour.** `None`. **Attribut** `rmtree.avoids_symlink_attacks` : `True` si l'implémentation résiste aux attaques par liens symboliques (`fwalk` dispo, Linux ; en général `False` sous Windows).
- Windows : Un fichier **lecture seule** ou **verrouillé** fait échouer la suppression.

```python
import os, shutil, stat, sys
from pathlib import Path

def remove_readonly(function, path, error):
    """Gestionnaire : retire l'attribut lecture seule puis réessaie (cas Windows)."""
    exception = error if isinstance(error, BaseException) else error[1]
    if isinstance(exception, PermissionError):
        os.chmod(path, stat.S_IWRITE)
        function(path)
    else:
        raise exception

def safe_rmtree(target: Path) -> None:
    resolved = target.resolve(strict=True)
    forbidden = {Path(resolved.anchor), Path.home().resolve()}
    if resolved in forbidden or len(resolved.parts) < 3:
        raise ValueError(f"refus de supprimer {resolved}")
    if sys.version_info >= (3, 12):
        shutil.rmtree(resolved, onexc=remove_readonly)
    else:
        shutil.rmtree(resolved, onerror=remove_readonly)       # exc_info : tuple (géré ci-dessus)

safe_rmtree(Path("build_temporaire"))
```

 **Danger.** `rmtree(variable)` avec une variable vide, `/`, `~` ou fournie par l'utilisateur est une cause classique de pertes de données : toujours valider/résoudre (voir `safe_rmtree`).

#### `shutil.move(src, dst, copy_function=copy2)`

- Déplace un fichier ou un dossier ; retourne la **destination finale**.
- Si `dst` est un **dossier existant**, `src` est déplacé **dedans** (`shutil.Error` si un élément du même nom y est déjà).
- Si `dst` est un fichier existant, comportement d'`os.rename` (Linux écrase ; Windows erreur).
- Si `os.rename` échoue (autre volume/lecteur), **copie puis suppression** (via `copy_function`) : non atomique.

```python
final = shutil.move("telechargements/video.mp4", "D:/archives/")      # Windows entre lecteurs
print(final)
```

**Erreurs fréquentes.** Croire le déplacement atomique ; écraser sans le vouloir ; oublier que le résultat dépend de l'**existence** de `dst`.

#### `shutil.disk_usage(path)`

Retourne un tuple nommé `(total, used, free)` en **octets**. `path` : n'importe quel chemin sur le volume (Windows lecteur/dossier). `OSError` si introuvable. Linux : `used + free` peut être **inférieur** à `total` (blocs réservés root).

```python
import shutil
usage = shutil.disk_usage("/" if __import__("os").name == "posix" else "C:\\")
print(f"libre : {usage.free / 2**30:.1f} Gio ({usage.free / usage.total:.0%})")
```

#### `shutil.chown(path, user=None, group=None, *, dir_fd=None, follow_symlinks=True)` Linux

Change propriétaire/groupe par **nom** ou identifiant ; au moins l'un des deux est requis (`ValueError`). `LookupError` si le nom n'existe pas ; `PermissionError` sans privilège. `dir_fd`/`follow_symlinks` : 3.13 *(à vérifier)*. **Absent sous Windows.**

```python
if hasattr(shutil, "chown"):
    shutil.chown("site/", user="www-data", group="www-data")
```

#### `shutil.which(cmd, mode=os.F_OK | os.X_OK, path=None)`

Retourne le chemin complet de l'exécutable que lancerait `cmd`, ou `None`. `path` : chaîne de dossiers (séparateur `os.pathsep`) remplaçant `PATH`.
- Windows : tient compte de **`PATHEXT`** (`.EXE`, `.BAT`…) et, selon version/variables d'environnement, du **répertoire courant** (risque de détournement ; voir 3.12 / `NoDefaultCurrentDirectoryInExePath` *(à vérifier)*).

```python
git = shutil.which("git")
if git is None:
    raise SystemExit("git est introuvable dans le PATH")
print("git :", git)
```

 Préférer passer le chemin absolu trouvé à `subprocess` ; ne pas exécuter un binaire trouvé dans un dossier modifiable par n'importe quel utilisateur.

#### `shutil.get_terminal_size(fallback=(80, 24))`

Taille du terminal en `os.terminal_size(columns, lines)`. Ordre : variables `COLUMNS`/`LINES` → `os.get_terminal_size()` sur `sys.__stdout__` → `fallback` (si non-TTY, redirection…). **Ne lève pas d'exception**. Préférable à `os.get_terminal_size`.

#### Archives : `make_archive`

`shutil.make_archive(base_name, format, root_dir=None, base_dir=None, verbose=0, dry_run=0, owner=None, group=None, logger=None)`

| Paramètre | Rôle |
|---|---|
| `base_name` | Nom de l'archive **sans extension** (peut inclure un chemin) |
| `format` | `"zip"`, `"tar"`, `"gztar"`, `"bztar"`, `"xztar"` (+ éventuels formats récents ou enregistrés ; voir `get_archive_formats()`) |
| `root_dir` | Dossier racine à partir duquel l'archive est construite |
| `base_dir` | Dossier de départ **relatif à `root_dir`** (préfixe des entrées) |
| `owner`, `group` | (tar) propriétaire/groupe écrits dans l'archive |

- **Retour.** Le nom de l'archive créée (avec extension). `ValueError` si format inconnu.
- Depuis 3.10.6, l'implémentation **ne change plus de répertoire courant** (thread-safe) *(à vérifier)* ; avant, elle faisait un `chdir` temporaire.

```python
archive = shutil.make_archive(
    "sauvegarde_docs",                 # → sauvegarde_docs.zip
    "zip",
    root_dir="/home/ada",              # racine
    base_dir="documents",              # seul ce dossier est archivé, avec le préfixe 'documents/'
)
print(archive)
```

**Erreurs fréquentes.** Confondre `root_dir` et `base_dir` (archive avec arborescence absolue ou dossiers parasites) ; créer l'archive **à l'intérieur** du dossier archivé (elle s'inclut elle-même) ; oublier que les extensions sont ajoutées automatiquement.

#### Archives : `get_archive_formats`, `register_archive_format`, `unregister_archive_format`

- `get_archive_formats()` → liste de tuples `(nom, description)`.
- `register_archive_format(name, function, extra_args=None, description='')` : `function(base_name, base_dir, **kwargs)` doit créer l'archive et retourner son nom ; `extra_args` : liste de couples `(clé, valeur)` passés en arguments nommés. `TypeError` si `function` non appelable, `TypeError` si `extra_args` n'est pas une séquence de couples.
- `unregister_archive_format(name)`.

```python
import shutil
from pathlib import Path

def make_filelist(base_name, base_dir, root_dir=None, **kwargs):
    """Format fictif : écrit la liste des fichiers dans <base_name>.lst."""
    root = Path(root_dir or ".")
    output = f"{base_name}.lst"
    with open(output, "w", encoding="utf-8") as handle:
        for item in sorted((root / base_dir).rglob("*")):
            handle.write(item.relative_to(root).as_posix() + "\n")
    return output

shutil.register_archive_format("filelist", make_filelist, description="Liste de fichiers")
print([name for name, _ in shutil.get_archive_formats()])
print(shutil.make_archive("liste", "filelist", root_dir=".", base_dir="src"))
shutil.unregister_archive_format("filelist")
```

#### Archives : `unpack_archive`

`shutil.unpack_archive(filename, extract_dir=None, format=None, *, filter=None)`

| Paramètre | Rôle |
|---|---|
| `filename` | Archive à extraire |
| `extract_dir` | Dossier cible (défaut : répertoire courant) |
| `format` | Format explicite ; sinon déduit de l'**extension** |
| `filter` | (3.12 ; et versions de correctifs de sécurité des branches antérieures) filtre d'extraction **tar** : `"fully_trusted"`, `"tar"`, `"data"` ou fonction |

- **Exceptions.** `ValueError` (format non reconnu), `shutil.ReadError` (archive illisible), `OSError`.

```python
shutil.unpack_archive("donnees.tar.gz", "extraction", filter="data")    # recommandé pour une archive non fiable
shutil.unpack_archive("rapport.zip", "extraction")
```

 **Sécurité (Zip/Tar Slip).** Une archive peut contenir des chemins `../../x`, des liens symboliques, des fichiers spéciaux, des droits dangereux. Pour les **tar**, utiliser `filter="data"` (le plus strict : refuse chemins absolus/sortants, liens externes, périphériques, supprime les bits setuid/setgid). Les versions 3.12 et 3.13 émettent un avertissement si `filter` est omis ; le défaut devient plus strict dans les versions récentes *(à vérifier : 3.14)*. Pour les **zip**, il n'y a pas de filtre : valider chaque entrée (voir [module associé](#module-zipfile--archives-zip), `zipfile`). Limiter aussi taille cumulée et nombre d'entrées (*zip bomb*).

#### Archives : `get_unpack_formats`, `register_unpack_format`, `unregister_unpack_format`

- `get_unpack_formats()` → liste de `(nom, [extensions], description)`.
- `register_unpack_format(name, extensions, function, extra_args=None, description='')` : `function(filename, extract_dir, **kwargs)`. `RegistryError` si une extension est déjà associée à un autre format.
- `unregister_unpack_format(name)`.

```python
import shutil
from pathlib import Path

def unpack_filelist(filename, extract_dir):
    Path(extract_dir).mkdir(parents=True, exist_ok=True)
    shutil.copy(filename, extract_dir)                  # exemple minimal

shutil.register_unpack_format("filelist", [".lst"], unpack_filelist, description="Liste de fichiers")
for name, extensions, description in shutil.get_unpack_formats():
    print(name, extensions, description)
shutil.unregister_unpack_format("filelist")
```

#### Exceptions du module

```python
import shutil
try:
    shutil.copytree("src", "dst")
except FileExistsError:
    print("dst existe : utiliser dirs_exist_ok=True")
except shutil.Error as exc:
    print("copies partielles ; erreurs :", exc.args[0])
except OSError as exc:
    print("erreur système :", exc)
```

### Exemples pratiques

#### Copie sûre avec contrôle d'espace disque

```python
import shutil
from pathlib import Path

def directory_size(path: Path) -> int:
    return sum(p.stat().st_size for p in path.rglob("*") if p.is_file() and not p.is_symlink())

def copy_with_space_check(source: Path, destination: Path, margin: float = 1.1) -> Path:
    required = int(directory_size(source) * margin)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(destination.parent).free < required:
        raise OSError(f"espace insuffisant : {required} octets requis")
    return Path(shutil.copytree(source, destination, symlinks=True, dirs_exist_ok=False))
```

#### Déplacement avec résolution de collision

```python
import shutil
from pathlib import Path

def move_unique(source: Path, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / source.name
    counter = 1
    while target.exists():
        target = directory / f"{source.stem}_{counter}{source.suffix}"
        counter += 1
    return Path(shutil.move(str(source), str(target)))
```

### Cas d'utilisation réels

- Sauvegardes horodatées (`copytree` + `make_archive`) et rotation.
- Déploiement : copie d'artefacts, nettoyage des répertoires de build (`rmtree`).
- Surveillance d'espace disque (`disk_usage`) avant un traitement.
- Vérification de prérequis (`which("ffmpeg")`).
- Distribution d'extractions de données (`unpack_archive` avec `filter="data"`).

### Spécificités Windows

- **Verrouillage** : `rmtree`/`move` échouent sur des fichiers ouverts (`WinError 32`).
- Fichiers en **lecture seule** : `rmtree` échoue → gestionnaire `onexc` ([`shutil.rmtree(…)`](#shutilrmtreepath-ignore_errorsfalse-onerrornone--onexcnone-dir_fdnone)).
- `copy2` ne copie **ni date de création, ni ACL, ni propriétaire**.
- Chemins longs (> 260), noms réservés (`CON`, `NUL`…), casse insensible.
- Liens symboliques : privilège/mode développeur nécessaire ; `symlinks=True` peut échouer.
- `which` : `PATHEXT` ; `chown` indisponible.
- Pour copier ACL/propriétaires : `robocopy /COPYALL` ou `icacls` via `subprocess`.

### Spécificités Linux

- `copystat` copie les **attributs étendus** (xattrs) ; pas le propriétaire (`chown` séparé, root requis).
- Liens durs, fichiers *sparse*, *reflinks* : non préservés comme tels.
- Fichiers spéciaux (tubes, sockets, périphériques) : `SpecialFileError` / ignorés.
- `rmtree` résiste aux attaques par liens (`avoids_symlink_attacks`).
- `/tmp` partagé : voir `tempfile` (module dédié).
- Pour une copie fidèle (ACL, xattrs, liens durs) : `rsync -aHAX` ou `cp -a` via `subprocess`.

### Sécurité

1. `rmtree` : valider le chemin (jamais vide, `/`, `~`, racine de lecteur) ; privilégier une liste blanche de racines autorisées.
2. `unpack_archive` : **toujours** `filter="data"` pour du tar non fiable ; validation manuelle pour zip ; limiter taille/nombre d'entrées.
3. `copytree(symlinks=False)` copie le **contenu** de cibles de liens (fuite possible de fichiers sensibles pointés par des liens).
4. Condition de course entre `exists()` et `move()`/`copy()` : gérer les exceptions plutôt que tester.
5. `copy`/`copy2` conservent des droits potentiellement trop larges (ex. `0o777`) ; vérifier après copie de secrets.
6. `which` : risque de détournement de PATH/cwd (Windows).
7. Écrire des archives dans un dossier non partagé, avec des droits restreints.

### Performance

- Utiliser `copyfile` ou `copy_function=shutil.copyfile` dans `copytree` quand les métadonnées sont inutiles : plus rapide.
- Les nombreux petits fichiers sont dominés par la latence des métadonnées (réseau/NAS) : paralléliser avec `concurrent.futures.ThreadPoolExecutor` (copies E/S).
- `rmtree` sur d'énormes arbres : la suppression est séquentielle ; parfois plus rapide avec des outils natifs (`rd /s /q`, `rm -rf`).
- La copie rapide (3.8+) accélère les gros fichiers ; entre volumes différents, aucun gain de renommage.
- `make_archive` n'est pas parallélisé ; pour de gros volumes, choisir `zip`/`gztar` selon besoin CPU vs taille.

### Alternatives

| Besoin | `shutil` | Alternative |
|---|---|---|
| Copie fidèle complète | `copy2`/`copytree` | `robocopy` Windows, `rsync`/`cp -a` Linux via `subprocess` |
| Synchronisation | — | `rsync`, `robocopy /MIR`, `filecmp` + logique maison |
| Corbeille | — | `send2trash` (tiers) |
| Copie `pathlib` | `shutil.copy*` | `Path.copy`/`move` (3.14) |
| Archives | `make_archive` | `zipfile`, `tarfile` (contrôle fin, [module associé](#module-tarfile--archives-tar)) |
| Systèmes de fichiers distants | — | `fsspec` |

### Comparaisons

| Critère | `copyfile` | `copy` | `copy2` | `copytree` |
|---|---|---|---|---|
| Données | Oui | Oui | Oui | Oui |
| Droits | Non | Oui | Oui | Oui (via `copy2`) |
| Dates | Non | Non | Oui | Oui |
| `dst` peut être un dossier | Non | Oui | Oui | n/a |
| Rapidité relative | ++++ | +++ | ++ | dépend |

| Critère | `os.rename` | `os.replace` | `shutil.move` |
|---|---|---|---|
| Entre volumes | Non | Non | Oui |
| Atomique | Oui | Oui | Non si copie |
| Écrasement | Linux oui / Windows non | oui | variable |

### Références officielles

- `shutil` : https://docs.python.org/3/library/shutil.html
- Filtres d'extraction `tarfile` : https://docs.python.org/3/library/tarfile.html#tarfile-extraction-filter

## Module `filecmp` : comparer fichiers et répertoires

> **Note de vérification.** Rédigé à partir de la documentation officielle telle que je la connais, sans relecture en ligne pendant la rédaction. Les mentions de version sont à confirmer sur https://docs.python.org/3/library/filecmp.html, `.../tempfile.html` et `.../stat.html`. Les points incertains sont marqués *(à vérifier)*.

### Présentation

`filecmp` compare des **fichiers** et des **répertoires**. Il répond à « ces deux fichiers sont-ils identiques ? » et « quelles différences de **structure** y a-t-il entre ces deux arborescences ? ». Ce n'est **pas** un outil de différences de contenu (pour un `diff` ligne à ligne : `difflib`).

### Objectif

Comparer superficiellement (métadonnées) ou en profondeur (contenu) ; utiliser `dircmp` pour auditer des arborescences (sauvegardes, déploiements) ; connaître les **faux positifs** de la comparaison superficielle.

### Installation

Aucune : bibliothèque standard.

### Importation

```python
import filecmp
from filecmp import dircmp, cmp, cmpfiles
```

### Architecture et fonctionnement

#### Comparaison superficielle vs profonde

| Mode | Principe | Coût | Risque |
|---|---|---|---|
| **Superficielle** (`shallow=True`, défaut) | Compare la **signature `os.stat`** : *type de fichier, taille, date de modification*. Si identiques → « égaux » **sans lire le contenu** | Très faible | **Faux positifs** : deux fichiers de même taille et même `mtime` mais de contenu différent |
| **Profonde** (`shallow=False`) | Si les signatures ne prouvent pas l'égalité, ou si `shallow=False`, **lit et compare le contenu** octet par octet | Proportionnel à la taille | Aucun (hors lecture impossible) |

Algorithme de `cmp(f1, f2, shallow)` :

```mermaid
flowchart TD
    A[cmp f1 f2] --> B{Les deux sont des fichiers réguliers ?}
    B -- non --> F[False]
    B -- oui --> C{shallow et signatures identiques ?}
    C -- oui --> T[True sans lecture]
    C -- non --> D{Tailles différentes ?}
    D -- oui --> F
    D -- non --> E[Comparaison du contenu par blocs]
    E --> R[True / False]
```

#### Cache

Les résultats de `cmp` sont **mis en cache** (clé : chemins + signatures). Une modification qui **n'altère pas** la signature (même taille, même `mtime`) peut donc rester invisible ; `filecmp.clear_cache()` (3.4) vide le cache.

#### Exceptions

`cmp`/`cmpfiles` n'enregistrent pas d'exceptions propres : `cmp` lève `OSError` (`FileNotFoundError`, `PermissionError`) si un fichier est illisible ; `cmpfiles` **range** ces cas dans la liste `errors` au lieu de lever.

### API complète et inventaire

| API | Rôle |
|---|---|
| `filecmp.cmp(f1, f2, shallow=True)` | Compare deux fichiers → `bool` |
| `filecmp.cmpfiles(a, b, common, shallow=True)` | Compare une liste de fichiers communs entre deux dossiers → `(match, mismatch, errors)` |
| `filecmp.clear_cache()` | Vide le cache de `cmp` (3.4) |
| `filecmp.dircmp(a, b, ignore=None, hide=None, *, shallow=True)` | Comparaison de répertoires (`shallow` : **3.13** *(à vérifier)*) |
| `filecmp.DEFAULT_IGNORES` | Liste des noms ignorés par défaut |

Attributs de `dircmp` : `left`, `right`, `hide`, `ignore`, `left_list`, `right_list`, `common`, `left_only`, `right_only`, `common_dirs`, `common_files`, `common_funny`, `same_files`, `diff_files`, `funny_files`, `subdirs`.
Méthodes de `dircmp` : `report()`, `report_partial_closure()`, `report_full_closure()`.

### Explication individuelle de chaque API

#### `filecmp.cmp(f1, f2, shallow=True)`

- **Paramètres.** `f1`, `f2` : chemins (`str`/`PathLike`) ; `shallow` (`bool`, défaut `True`).
- **Retour.** `True` si les fichiers sont considérés égaux, sinon `False` (retourne aussi `False` si l'un des deux n'est **pas un fichier régulier**, p. ex. un dossier).
- **Exceptions.** `OSError`.

```python
import filecmp
print(filecmp.cmp("a.bin", "b.bin"))                  # superficiel
print(filecmp.cmp("a.bin", "b.bin", shallow=False))    # contenu : à utiliser pour vérifier une copie
```

**Erreurs fréquentes.** Croire `shallow=True` fiable pour vérifier l'intégrité ; comparer des **dossiers** (retourne `False`) ; oublier le cache après modification dans la même seconde.
**Cas d'usage.** `shallow=False` pour valider une sauvegarde ; `shallow=True` pour un premier tri rapide.

#### `filecmp.cmpfiles(a, b, common, shallow=True)`

- **Paramètres.** `a`, `b` : dossiers ; `common` : liste de **noms** (relatifs aux deux dossiers).
- **Retour.** Tuple de trois listes de noms : `(match, mismatch, errors)`. `errors` : fichiers **absents d'un côté, illisibles, ou non réguliers**.

```python
import filecmp, os

common = sorted(set(os.listdir("source")) & set(os.listdir("copie")))
match, mismatch, errors = filecmp.cmpfiles("source", "copie", common, shallow=False)
print("identiques :", match)
print("différents :", mismatch)
print("erreurs    :", errors)
```

#### `filecmp.clear_cache()` (3.4)

Vide le cache interne de `cmp`. À appeler avant une re-vérification si les fichiers ont pu changer sans changer de signature.

#### `filecmp.dircmp(a, b, ignore=None, hide=None, *, shallow=True)`

| Paramètre | Défaut | Rôle |
|---|---|---|
| `a`, `b` | — | Dossiers « gauche » et « droite » |
| `ignore` | `filecmp.DEFAULT_IGNORES` | Noms **exclus** de la comparaison (le paramètre **remplace** la liste par défaut) |
| `hide` | `[os.curdir, os.pardir]` | Noms **masqués** dans les rapports |
| `shallow` | `True` | Mode superficiel/profond (**3.13** ; avant : toujours superficiel) |

Les attributs sont calculés **à la demande** (paresseusement) à la première lecture.

| Attribut | Contenu |
|---|---|
| `left`, `right` | Chemins `a`, `b` |
| `left_list`, `right_list` | Contenus filtrés (sans `hide`/`ignore`) |
| `common` | Noms présents des deux côtés |
| `left_only`, `right_only` | Noms présents d'un seul côté |
| `common_dirs` | Sous-dossiers communs |
| `common_files` | Fichiers communs |
| `common_funny` | Noms communs mais de **types différents** (fichier d'un côté, dossier de l'autre) ou **incomparables** |
| `same_files` | Fichiers communs jugés **identiques** |
| `diff_files` | Fichiers communs jugés **différents** |
| `funny_files` | Fichiers communs **non comparables** (erreur de lecture…) |
| `subdirs` | `dict` nom → objet `dircmp` des sous-dossiers communs |

Méthodes :

| Méthode | Effet |
|---|---|
| `report()` | Affiche sur `stdout` le rapport du **seul** niveau courant |
| `report_partial_closure()` | Niveau courant + sous-dossiers **directs** |
| `report_full_closure()` | **Récursif** sur tout l'arbre |

```python
import filecmp

comparison = filecmp.dircmp("v1", "v2")
print("seulement à gauche :", comparison.left_only)
print("seulement à droite :", comparison.right_only)
print("différents         :", comparison.diff_files)
comparison.report_full_closure()
```

**`DEFAULT_IGNORES`** : liste de noms de métadonnées de systèmes de gestion de versions et caches (contient notamment `RCS`, `CVS`, `tags`, `.git`, `.hg`, `.bzr`, `_darcs`, `__pycache__` ; liste exacte à vérifier selon la version). Pour ajouter : `ignore=filecmp.DEFAULT_IGNORES + [".venv"]`.

**Erreurs fréquentes.**
- `ignore=[".venv"]` **remplace** `DEFAULT_IGNORES` (on perd `.git`, `__pycache__`…).
- Se fier à `same_files` avec la comparaison superficielle.
- S'attendre à une comparaison **récursive** de `same_files`/`diff_files` (limitée au niveau courant ; parcourir `subdirs`).
- Oublier que `dircmp` **ne montre pas** *ce qui* diffère dans un fichier.

### Exemples pratiques

#### Comparaison récursive profonde, indépendante de la version

```python
"""deep_compare.py — compare deux arborescences en profondeur (contenu) sans dépendre de dircmp(shallow=)."""
from __future__ import annotations

import filecmp
import sys


def collect(comparison: filecmp.dircmp, prefix: str = "") -> dict[str, list[str]]:
    report: dict[str, list[str]] = {"left_only": [], "right_only": [], "different": [], "funny": []}
    report["left_only"] += [prefix + n for n in comparison.left_only]
    report["right_only"] += [prefix + n for n in comparison.right_only]
    report["funny"] += [prefix + n for n in comparison.common_funny]

    # Comparaison PROFONDE des fichiers communs (shallow=False), valable dans toutes les versions
    _, mismatch, errors = filecmp.cmpfiles(
        comparison.left, comparison.right, comparison.common_files, shallow=False
    )
    report["different"] += [prefix + n for n in mismatch]
    report["funny"] += [prefix + n for n in errors]

    for name, sub in comparison.subdirs.items():
        child = collect(sub, f"{prefix}{name}/")
        for key in report:
            report[key] += child[key]
    return report


def main(left: str, right: str) -> int:
    comparison = filecmp.dircmp(left, right, ignore=filecmp.DEFAULT_IGNORES + [".venv"])
    report = collect(comparison)
    for key, names in report.items():
        print(f"{key} ({len(names)})")
        for name in sorted(names):
            print("  ", name)
    return 0 if not any(report.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1], sys.argv[2]))
```

Lancement : `python deep_compare.py dossierA dossierB`. Code de sortie `0` si identiques, `1` sinon.

#### Vérifier une copie

```python
import filecmp, shutil

shutil.copy2("grosfichier.iso", "sauvegarde.iso")
assert filecmp.cmp("grosfichier.iso", "sauvegarde.iso", shallow=False), "copie corrompue"
```

### Cas d'utilisation réels

Contrôle de sauvegardes, validation de déploiements, détection de dérive de configuration entre environnements, tests de non-régression de fichiers générés.

### Spécificités Windows

Résolution de `mtime` selon le système de fichiers (NTFS fin ; FAT/exFAT ~2 s) : accroît les faux positifs en mode superficiel. Fichiers verrouillés → entrées dans `errors`/`funny_files`. Casse insensible : `Readme.TXT` et `README.txt` sont le même nom.

### Spécificités Linux

Les liens symboliques sont **suivis** par `os.stat` dans la signature ; un lien cassé tombe dans `errors`/`funny`. Fichiers spéciaux (tubes, sockets) : non réguliers → comparaison `False`. Les sauvegardes qui ne conservent pas `mtime` (ex. `copy` au lieu de `copy2`) apparaissent toujours « différentes » en mode superficiel si les signatures diffèrent, puis le contenu est lu.

### Sécurité

- **Ne pas** utiliser `shallow=True` pour vérifier l'intégrité ou détecter une altération malveillante : un attaquant peut restaurer taille et `mtime`.
- Pour une preuve d'intégrité : **hachage** (`hashlib`, [module associé](#module-hashlib--empreintes-et-hachage)) ou signatures.
- Comparer des fichiers non fiables peut consommer beaucoup d'E/S (fichiers énormes) : limiter.

### Performance

Le mode superficiel évite toute lecture (très rapide) ; le mode profond lit les **deux** fichiers (s'arrête à la première différence). Pour de nombreux gros fichiers, un hachage mis en cache (taille + `mtime_ns` → empreinte) est plus rapide à répétition. `clear_cache()` si vous relancez des comparaisons dans un processus long.

### Alternatives

`hashlib` (empreintes), `difflib` (différences de texte), `diff`/`cmp` systèmes, `rsync --checksum`, `dirhash`/`checksumdir` (tiers), `robocopy /L` Windows.

### Comparaisons

| Critère | `cmp` | `cmpfiles` | `dircmp` | Hachage |
|---|---|---|---|---|
| Portée | 2 fichiers | N fichiers | arborescences | n fichiers |
| Détecte tout changement | `shallow=False` | `shallow=False` | via profondeur (3.13) ou `cmpfiles` | oui |
| Montre le détail du contenu | non | non | non | non |
| Réutilisable en cache persistant | non | non | non | **oui** |

### Références officielles

**Références** : https://docs.python.org/3/library/filecmp.html

## Module `tempfile` : fichiers et répertoires temporaires

### Présentation

`tempfile` crée des **fichiers et répertoires temporaires de façon sûre** (noms aléatoires, création atomique, droits restrictifs) et les nettoie automatiquement. C'est le seul moyen correct de créer un fichier temporaire : ne **jamais** composer soi-même `/tmp/monfichier`.

### Objectif

Choisir la bonne API (`TemporaryFile`, `NamedTemporaryFile`, `SpooledTemporaryFile`, `TemporaryDirectory`, `mkstemp`, `mkdtemp`) ; gérer le nettoyage ; connaître les différences **Windows/Linux** ; éviter les failles liées aux fichiers temporaires.

### Installation

Aucune.

### Importation

```python
import tempfile
from tempfile import TemporaryDirectory, NamedTemporaryFile
```

### Architecture et fonctionnement

#### Où se trouve le répertoire temporaire ?

`tempfile.gettempdir()` teste, dans l'ordre : variables d'environnement **`TMPDIR`**, **`TEMP`**, **`TMP`** ; puis des emplacements de la plateforme (Windows `C:\TEMP`, `C:\TMP`, `\TEMP`, `\TMP` ; Linux/macOS `/tmp`, `/var/tmp`, `/usr/tmp`) ; enfin le répertoire courant. Un candidat n'est retenu que s'il est **accessible en écriture** (le module tente d'y créer un fichier). Le résultat est mémorisé dans `tempfile.tempdir`.

#### Nommage et création

Nom = `prefix` (défaut `"tmp"`) + **8 caractères aléatoires** + `suffix`. La création utilise `O_EXCL` (échec si le nom existe : pas de course) et des droits **`0o600`** (fichiers) / **`0o700`** (dossiers).

#### Panorama des API

| API | Nom visible ? | Suppression | Retour | Usage typique |
|---|---|---|---|---|
| `TemporaryFile` | Linux non (fichier « sans nom ») / Windows oui mais auto-supprimé | à la fermeture | objet fichier | Données internes, jamais partagées par chemin |
| `NamedTemporaryFile` | **oui** (`.name`) | à la fermeture (`delete=True`) | objet fichier | Passer un chemin à un programme/bibliothèque |
| `SpooledTemporaryFile` | non | à la fermeture | objet fichier | En mémoire jusqu'à `max_size`, puis disque |
| `TemporaryDirectory` | oui (`.name`) | à la sortie du `with` / `cleanup()` | objet gestionnaire | Espace de travail multi-fichiers |
| `mkstemp` | oui | **manuelle** | `(fd, chemin)` | Contrôle bas niveau |
| `mkdtemp` | oui | **manuelle** | chemin | Idem pour dossiers |
| `mktemp` | oui | — | chemin | Attention **obsolète et dangereux** |

#### Exceptions

`FileExistsError` (collision, après nombreux essais), `FileNotFoundError` (aucun répertoire temporaire utilisable), `PermissionError`, `OSError` (disque plein), `ValueError` (paramètres invalides). `TemporaryDirectory.cleanup()` peut lever `PermissionError`/`OSError` si des fichiers sont verrouillés (Windows).

### API complète et inventaire

| API | Signature (résumé) | Remarque de version |
|---|---|---|
| `TemporaryFile` | `(mode='w+b', buffering=-1, encoding=None, newline=None, suffix=None, prefix=None, dir=None, *, errors=None)` | `errors` : 3.8 |
| `NamedTemporaryFile` | idem + `delete=True`, `delete_on_close=True` | `delete_on_close` : **3.12** |
| `SpooledTemporaryFile` | `(max_size=0, mode='w+b', buffering=-1, encoding=None, newline=None, suffix=None, prefix=None, dir=None, *, errors=None)` ; méthode `rollover()` | Interface `io` complète : 3.11 |
| `TemporaryDirectory` | `(suffix=None, prefix=None, dir=None, ignore_cleanup_errors=False, *, delete=True)` ; méthode `cleanup()`, attribut `name` | `ignore_cleanup_errors` : 3.10 ; `delete` : **3.12** |
| `mkstemp` | `(suffix=None, prefix=None, dir=None, text=False)` → `(fd, chemin)` | |
| `mkdtemp` | `(suffix=None, prefix=None, dir=None)` → chemin | chemin toujours absolu : 3.12 |
| `gettempdir()` / `gettempdirb()` | `str` / `bytes` | |
| `gettempprefix()` / `gettempprefixb()` | `str` / `bytes` (`"tmp"`) | |
| `tempfile.tempdir` | Variable globale modifiable (`None` par défaut) | |
| `mktemp(suffix='', prefix='tmp', dir=None)` | **obsolète** (non sûr) | |

### Explication individuelle de chaque API

#### `tempfile.TemporaryFile(...)`

- **Description.** Fichier temporaire **anonyme**, supprimé dès qu'il est fermé (ou à la sortie du `with`).
- **Paramètres.** `mode` (défaut `'w+b'` : lecture/écriture binaire) ; `buffering`, `encoding`, `newline`, `errors` comme `open()` ; `suffix`/`prefix`/`dir` : nom et emplacement.
- **Retour.** Un objet fichier (Linux un vrai objet fichier ; Windows un enveloppeur).
- Linux : Sous Linux, l'implémentation utilise `O_TMPFILE` quand disponible : le fichier **n'a jamais de nom** dans le système de fichiers. L'attribut `.name` n'est **pas fiable** (peut être un entier).

```python
import tempfile

with tempfile.TemporaryFile("w+", encoding="utf-8") as scratch:
    scratch.write("données intermédiaires\n")
    scratch.seek(0)                      # revenir au début avant de relire
    print(scratch.read())
# fichier supprimé ici
```

**Erreurs fréquentes.** Oublier `seek(0)` avant relecture ; utiliser le mode binaire par défaut puis écrire une `str` (`TypeError`) ; supposer que le fichier a un chemin utilisable.

#### `tempfile.NamedTemporaryFile(..., delete=True, delete_on_close=True)`

- **Description.** Comme `TemporaryFile` mais avec un **nom** : `f.name` est le chemin.
- **`delete`** : supprimer à la fermeture (défaut `True`). **`delete_on_close`** (3.12) : si `delete=True` et `delete_on_close=False`, le fichier survit à `close()` et n'est supprimé qu'à la **sortie du gestionnaire de contexte** (ou à la destruction).
- Windows **Tant que le fichier est ouvert avec `delete=True`, il ne peut pas être rouvert par son nom** (par vous ou un autre programme). Linux c'est possible.

```python
import subprocess, sys, tempfile

# Python 3.12+ : le fichier est fermé (donc lisible par un autre processus, même sous Windows)
with tempfile.NamedTemporaryFile("w", suffix=".py", delete_on_close=False, encoding="utf-8") as script:
    script.write("print('exécuté depuis un fichier temporaire')\n")
    script.close()                                    # fermé mais PAS supprimé
    subprocess.run([sys.executable, script.name], check=True)
# supprimé ici
```

**Motif portable toutes versions** (`delete=False` + nettoyage manuel) :

```python
import os, subprocess, sys, tempfile

temporary = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8")
try:
    with temporary:                                   # écrit puis ferme
        temporary.write("print('ok')\n")
    subprocess.run([sys.executable, temporary.name], check=True)
finally:
    os.unlink(temporary.name)                         # nettoyage garanti
```

#### `tempfile.SpooledTemporaryFile(max_size=0, ...)`

- **Description.** Reste **en mémoire** (tampon) tant que la taille ne dépasse pas `max_size`, puis bascule sur un vrai fichier temporaire (**rollover**).
- `max_size=0` : **jamais** de bascule automatique (reste en mémoire) *(à vérifier selon version)*.
- Bascule aussi si l'on appelle `fileno()` ou **`rollover()`** (explicite).
- Depuis 3.11, implémente pleinement l'interface `io` (`readable()`, `seekable()`, `writable()`, itération…).
- Le fichier basculé suit les règles de `TemporaryFile` (anonyme/auto-supprimé).

```python
import tempfile

with tempfile.SpooledTemporaryFile(max_size=1024, mode="w+", encoding="utf-8") as buffer:
    buffer.write("petit contenu en mémoire\n")
    buffer.write("x" * 5000)                   # dépasse max_size : bascule sur disque
    buffer.seek(0)
    print(len(buffer.read()))
    buffer.rollover()                          # force la bascule sur disque (idempotent si déjà fait)
```

**Usage.** Traiter des **uploads** : petits fichiers en RAM, gros sur disque ; `FastAPI`/`Starlette` s'en servent pour `UploadFile`.

#### `tempfile.TemporaryDirectory(suffix=None, prefix=None, dir=None, ignore_cleanup_errors=False, *, delete=True)`

- **Description.** Répertoire temporaire ; supprimé **récursivement** avec son contenu.
- Comme gestionnaire de contexte : `with ... as chemin` → `chemin` est une **`str`** (pas un `Path`).
- `name` : attribut ; `cleanup()` : suppression explicite (sûre si appelée plusieurs fois).
- `ignore_cleanup_errors=True` (3.10) : ignore les erreurs de suppression (fichiers verrouillés Windows).
- `delete=False` (3.12) : **conserve** le dossier à la sortie (utile pour inspecter après un échec).
- Si l'objet est détruit sans `cleanup()`, un finaliseur nettoie et émet un `ResourceWarning`.

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory(prefix="job_") as workdir:
    work = Path(workdir)
    (work / "entree.txt").write_text("contenu", encoding="utf-8")
    result = (work / "entree.txt").read_text(encoding="utf-8")
    print(result)
print(Path(workdir).exists())                      # False : nettoyé
```

**Erreurs fréquentes.** Utiliser le chemin après la sortie du `with` ; traiter le retour comme un `Path` ; laisser un fichier ouvert dans le dossier à la sortie (Windows : échec de suppression).

#### `tempfile.mkstemp(suffix=None, prefix=None, dir=None, text=False)`

- **Retour.** `(fd, chemin)` : `fd` est un **descripteur** déjà ouvert (`O_RDWR | O_CREAT | O_EXCL`, droits `0o600`, **non héritable**). `chemin` est absolu.
- **Vous devez** fermer `fd` **et** supprimer le fichier.
- `text=False` (défaut) : mode binaire (Windows `O_BINARY`) ; `text=True` : mode texte.

```python
import os, tempfile

fd, path = tempfile.mkstemp(suffix=".json", prefix="export_")
try:
    with os.fdopen(fd, "w", encoding="utf-8") as handle:     # fdopen prend possession du fd
        handle.write('{"ok": true}')
    print("fichier :", path)
finally:
    os.unlink(path)
```

**Erreur fréquente.** Oublier de fermer `fd` (fuite de descripteur, Windows impossible de supprimer) ; fermer à la fois `os.close(fd)` **et** l'objet issu de `fdopen` (double fermeture).

#### `tempfile.mkdtemp(suffix=None, prefix=None, dir=None)`

Crée un dossier (`0o700`) et retourne son **chemin** (absolu ; garanti depuis 3.12). Suppression **manuelle** : `shutil.rmtree(path)`.

```python
import shutil, tempfile
path = tempfile.mkdtemp(prefix="build_")
try:
    ...                                              # travail
finally:
    shutil.rmtree(path, ignore_errors=True)
```

Préférer `TemporaryDirectory` sauf besoin de durée de vie spéciale.

#### `gettempdir()`, `gettempdirb()`, `gettempprefix()`, `gettempprefixb()`

```python
import tempfile
print(tempfile.gettempdir())        # '/tmp' ou 'C:\\Users\\Ada\\AppData\\Local\\Temp'
print(tempfile.gettempdirb())       # même chose en bytes
print(tempfile.gettempprefix())     # 'tmp'
print(tempfile.gettempprefixb())    # b'tmp'
```

Pour changer l'emplacement : variable d'environnement `TMPDIR` (Linux) / `TEMP`/`TMP` (Windows) **avant** le premier appel, ou assigner `tempfile.tempdir = "/chemin"` (global au processus ; non thread-safe), ou passer `dir=` à chaque appel (recommandé).

#### `tempfile.mktemp()` — à ne pas utiliser

Retourne seulement un **nom inexistant** sans le créer : entre le test et l'ouverture un attaquant peut créer un lien symbolique (**course TOCTOU**). Obsolète depuis longtemps ; remplacer par `mkstemp`/`NamedTemporaryFile`.

### Exemples pratiques

#### Traitement atomique d'un fichier généré

```python
import os
import tempfile
from pathlib import Path

def write_report_atomically(target: Path, text: str) -> None:
    """Écrit dans un temporaire du même dossier puis remplace atomiquement."""
    with tempfile.NamedTemporaryFile(
        "w", dir=target.parent, prefix=f".{target.name}.", suffix=".tmp",
        delete=False, encoding="utf-8",
    ) as handle:
        temporary_path = Path(handle.name)
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    try:
        temporary_path.replace(target)                  # atomique sur le même volume
    except BaseException:
        temporary_path.unlink(missing_ok=True)
        raise
```

#### Espace de travail pour un test

```python
import tempfile
from pathlib import Path

def run_with_workspace(function):
    with tempfile.TemporaryDirectory(prefix="ws_", ignore_cleanup_errors=True) as directory:
        return function(Path(directory))

print(run_with_workspace(lambda ws: (ws / "a.txt").write_text("ok", encoding="utf-8")))
```

### Cas d'utilisation réels

Fichiers intermédiaires de conversion, extraction d'archives non fiables dans un dossier isolé, tests (`tmp_path` de pytest s'appuie sur ces mécanismes), mise en tampon d'uploads, génération de fichiers passés à un outil externe.

### Spécificités Windows

- `NamedTemporaryFile(delete=True)` : fichier **non rouvrable** tant qu'ouvert ; solutions : `delete=False` + nettoyage manuel, ou `delete_on_close=False` (3.12+).
- Antivirus/indexeur : `PermissionError` à la suppression → `ignore_cleanup_errors=True` ou boucle de nouvelles tentatives.
- Dossier temporaire **par utilisateur** (`%TEMP%`).
- Fichiers en lecture seule dans un `TemporaryDirectory` : le module gère le cas courant, mais des verrous restent possibles.
- `mkstemp(text=...)` : conséquences sur les fins de ligne.

### Spécificités Linux

- `/tmp` est **partagé** par tous (bit *sticky* `t`) et souvent **nettoyé** au redémarrage/périodiquement (`systemd-tmpfiles`) ; `/var/tmp` persiste plus longtemps.
- `/tmp` peut être un **tmpfs** (RAM) : de gros fichiers y consomment de la mémoire → `dir="/var/tmp"` ou un volume dédié.
- `O_TMPFILE` : fichiers anonymes ; en cas de plantage, rien ne reste.
- Conteneurs : `/tmp` éphémère ; vérifier les droits et l'espace.

### Sécurité

1. Jamais de noms prévisibles dans un dossier partagé (attaque par lien symbolique, course, déni de service).
2. N'utiliser **ni** `mktemp` **ni** `open("/tmp/x", "w")`.
3. Droits `0o600`/`0o700` par défaut ; ne pas les élargir (`chmod`) sans nécessité.
4. Les **données sensibles** peuvent persister sur disque après un plantage : privilégier `TemporaryFile` (anonyme) ou la mémoire (`SpooledTemporaryFile`), chiffrer si nécessaire ; la suppression n'efface pas les blocs (pas d'effacement sécurisé).
5. Ne pas exposer `f.name` à un tiers non fiable ; ne pas inclure de secrets dans `prefix`/`suffix`.
6. Valider le `suffix` provenant d'un utilisateur (pas de séparateur de chemin).
7. Quand un chemin est passé à un autre processus (`NamedTemporaryFile`), un autre utilisateur du même compte pourrait y accéder : isoler par un `TemporaryDirectory` dédié.

### Performance

- `SpooledTemporaryFile` évite le disque pour les petits volumes.
- `dir=` vers un disque rapide ou un tmpfs selon le profil (attention à la RAM).
- `buffering` adapté (gros blocs pour gros fichiers).
- Créer un `TemporaryDirectory` unique par traitement plutôt qu'un fichier temporaire par élément.
- `fsync` coûteux : seulement pour la durabilité.

### Alternatives

`pytest` (`tmp_path`, `tmp_path_factory`), `io.BytesIO`/`StringIO` (tout en mémoire), `memfd_create` Linux (os), `atomicwrites` (tiers, écriture atomique), `pathlib` + nom aléatoire via `secrets` (déconseillé pour le partage).

### Comparaisons

| Critère | `TemporaryFile` | `NamedTemporaryFile` | `SpooledTemporaryFile` | `mkstemp` |
|---|---|---|---|---|
| Nom utilisable | non | **oui** | non | **oui** |
| Nettoyage auto | oui | oui | oui | **non** |
| Rouvrable par nom Windows | n/a | non (si `delete=True`) | n/a | oui |
| En mémoire d'abord | non | non | **oui** | non |
| Bas niveau (fd) | non | non | non | **oui** |

### Références officielles

**Références** : https://docs.python.org/3/library/tempfile.html

---

# Archives, compression et intégrité des données

Cette catégorie traite le contenu des fichiers comme un flux d'octets : compression (`zlib`, `gzip`, `bz2`, `lzma`), conteneurs d'archives (`zipfile`, `tarfile`), puis empreintes cryptographiques (`hashlib`) pour vérifier l'intégrité des données.

## Compression : `zlib`, `gzip`, `bz2`, `lzma`

> **Note de vérification.** Rédigé à partir de la documentation officielle telle que je la connais, sans relecture en ligne pendant la rédaction. Références : https://docs.python.org/3/library/zlib.html, `.../gzip.html`, `.../bz2.html`, `.../lzma.html`, `.../hashlib.html`. Les points incertains sont marqués *(à vérifier)*.

> **Choix de structure.** Les quatre modules de compression (`zlib`, `gzip`, `bz2`, `lzma`) partagent les mêmes concepts (flux, niveaux, compresseurs incrémentaux, bombes de décompression). Cette partie les traite **ensemble** avec les rubriques communes ; la rubrique « [API complète et inventaire](#api-complete-et-inventaire-zlib) » inventorie les API **par module** et la rubrique « [Explication individuelle de chaque API](#explication-individuelle-de-chaque-api-zlib) » explique chaque API **individuellement**. [`hashlib`](#module-hashlib--empreintes-et-hachage) a son module propre.

### Présentation

| Module | Algorithme / format | Rôle |
|---|---|---|
| `zlib` | **DEFLATE** (flux zlib : en-tête 2 octets + deflate + Adler-32) | Bibliothèque de base : compression en mémoire, flux, CRC-32/Adler-32 |
| `gzip` | DEFLATE dans un conteneur **gzip** (en-tête 10 octets, nom/date optionnels, CRC-32 + taille) | Fichiers `.gz`, interface « fichier » |
| `bz2` | **bzip2** (Burrows-Wheeler + Huffman) | Fichiers `.bz2`, meilleur ratio que gzip, plus lent |
| `lzma` | **LZMA/LZMA2** dans les conteneurs **`.xz`** et `.lzma` | Meilleur ratio, plus lent et plus gourmand en mémoire |

Ce sont des compressions **de flux** (un seul fichier/flux). Pour plusieurs fichiers : `tarfile` (tar + compression) ou `zipfile` (par entrée).

```mermaid
flowchart LR
    D[Données] --> Z[zlib<br/>DEFLATE brut/zlib/gzip]
    Z --> G[gzip<br/>fichier .gz]
    D --> B[bz2<br/>.bz2]
    D --> L[lzma<br/>.xz / .lzma]
    G --> T[tarfile<br/>.tar.gz]
    B --> T
    L --> T
```

### Objectif

Compresser/décompresser en mémoire et en **flux** ; lire/écrire des fichiers `.gz`/`.bz2`/`.xz` (binaire et texte) ; choisir algorithme et niveau ; **se protéger des bombes de décompression** ; calculer des sommes de contrôle (CRC-32, Adler-32).

### Installation

Stdlib, mais **optionnelle à la compilation** : `bz2` et `lzma` dépendent de `libbz2`/`liblzma`. Sur des builds Python minimalistes (certaines compilations `pyenv`, images de conteneur), l'import peut échouer :

```text
ModuleNotFoundError: No module named '_lzma'      ← installer liblzma-dev / xz-devel puis recompiler Python
```

### Importation

```python
import zlib
import gzip
import bz2
import lzma
```

### Architecture et fonctionnement

#### Trois interfaces par algorithme

| Interface | Quand l'utiliser | Exemples |
|---|---|---|
| **Fonctions « one-shot »** | Petites données entièrement en mémoire | `zlib.compress`, `gzip.compress`, `bz2.compress`, `lzma.compress` |
| **Objets compresseur/décompresseur incrémentaux** | Flux, gros volumes, limites de taille de sortie | `zlib.compressobj`, `bz2.BZ2Compressor`, `lzma.LZMADecompressor` |
| **Objets « fichier »** | Lire/écrire des fichiers compressés comme des fichiers normaux | `gzip.open`, `GzipFile`, `bz2.open`, `BZ2File`, `lzma.open`, `LZMAFile` |

#### Niveaux de compression

| Module | Paramètre | Plage | Défaut | Remarque |
|---|---|---|---|---|
| `zlib` | `level` | 0–9, `-1` | `-1` (≈ 6) | 0 = stockage |
| `gzip` | `compresslevel` | 0–9 | **9** | 0 = stockage |
| `bz2` | `compresslevel` | **1**–9 | 9 | taille de bloc 100–900 Ko |
| `lzma` | `preset` | 0–9 (+ `PRESET_EXTREME`) | 6 | 9 : très gourmand en mémoire |

#### Paramètre `wbits` de zlib (format du flux)

| `wbits` | Format |
|---|---|
| `9` à `15` (`zlib.MAX_WBITS`=15) | **zlib** (en-tête + Adler-32) ; valeur = taille de fenêtre (log₂) |
| `-9` à `-15` | **DEFLATE brut** (sans en-tête ni somme de contrôle) |
| `25` à `31` (= 16 + 9…15) | **gzip** |
| `40` à `47` (= 32 + 9…15) | **Détection automatique** zlib/gzip (décompression seulement) |

#### Exceptions

| Module | Exceptions |
|---|---|
| `zlib` | `zlib.error` |
| `gzip` | `gzip.BadGzipFile` (3.8, sous-classe d'`OSError`), `EOFError` (fichier tronqué), `zlib.error` (données corrompues) |
| `bz2` | `OSError` (flux invalide), `EOFError` (fin de flux atteinte/tronqué), `ValueError` (paramètres) |
| `lzma` | `lzma.LZMAError` (dont dépassement de `memlimit`), `EOFError`, `ValueError` |

### API complète et inventaire {#api-complete-et-inventaire-zlib}

#### `zlib`

| API | Signature | Rôle |
|---|---|---|
| `compress` | `compress(data, /, level=-1, wbits=15)` (`wbits` : 3.11) | One-shot |
| `decompress` | `decompress(data, /, wbits=15, bufsize=16384)` | One-shot |
| `compressobj` | `compressobj(level=-1, method=DEFLATED, wbits=MAX_WBITS, memLevel=DEF_MEM_LEVEL, strategy=Z_DEFAULT_STRATEGY[, zdict])` | Compresseur incrémental |
| `decompressobj` | `decompressobj(wbits=MAX_WBITS[, zdict])` | Décompresseur incrémental |
| `crc32` | `crc32(data[, value])` | CRC-32 (entier non signé) |
| `adler32` | `adler32(data[, value])` | Adler-32 |
| Objet compresseur | `compress(data)`, `flush(mode=Z_FINISH)`, `copy()` | |
| Objet décompresseur | `decompress(data, max_length=0)`, `flush([length])`, `copy()` ; attributs `unused_data`, `unconsumed_tail`, `eof` (3.3) | |
| Constantes | `MAX_WBITS`, `DEFLATED`, `DEF_MEM_LEVEL`, `DEF_BUF_SIZE`, `Z_NO_COMPRESSION`, `Z_BEST_SPEED`, `Z_BEST_COMPRESSION`, `Z_DEFAULT_COMPRESSION` ; stratégies `Z_DEFAULT_STRATEGY`, `Z_FILTERED`, `Z_HUFFMAN_ONLY`, `Z_RLE`, `Z_FIXED` ; vidages `Z_NO_FLUSH`, `Z_PARTIAL_FLUSH`, `Z_SYNC_FLUSH`, `Z_FULL_FLUSH`, `Z_FINISH`, `Z_BLOCK`, `Z_TREES` ; `ZLIB_VERSION`, `ZLIB_RUNTIME_VERSION` | |
| Exception | `zlib.error` | |

#### `gzip`

| API | Signature |
|---|---|
| `gzip.open` | `open(filename, mode='rb', compresslevel=9, encoding=None, errors=None, newline=None)` |
| `GzipFile` | `GzipFile(filename=None, mode=None, compresslevel=9, fileobj=None, mtime=None)` ; méthodes `peek(n)`, `fileno()`, `rewind()`, `seek`, `read`, `write`, `readline`, `close`… ; attribut `mtime` ; `name`, `mode` |
| `gzip.compress` | `compress(data, compresslevel=9, *, mtime=None)` (`mtime` : 3.8) |
| `gzip.decompress` | `decompress(data)` (gère les **membres concaténés**) |
| `gzip.BadGzipFile` | Exception (3.8) |
| CLI | `python -m gzip` (3.12) *(à vérifier)* |

#### `bz2`

| API | Signature |
|---|---|
| `bz2.open` | `open(filename, mode='rb', compresslevel=9, encoding=None, errors=None, newline=None)` |
| `BZ2File` | `BZ2File(filename, mode='r', *, compresslevel=9)` ; `peek`, `fileno`, `readable`, `seekable`, `writable`, `read1`, `readinto`, `seek`… |
| `BZ2Compressor` | `BZ2Compressor(compresslevel=9)` ; `compress(data)`, `flush()` |
| `BZ2Decompressor` | `decompress(data, max_length=-1)` ; attributs `eof`, `needs_input`, `unused_data` |
| `bz2.compress` / `bz2.decompress` | `compress(data, compresslevel=9)` / `decompress(data)` (multi-flux 3.3) |

#### `lzma`

| API | Signature |
|---|---|
| `lzma.open` | `open(filename, mode="rb", *, format=None, check=-1, preset=None, filters=None, encoding=None, errors=None, newline=None)` |
| `LZMAFile` | `LZMAFile(filename=None, mode="r", *, format=None, check=-1, preset=None, filters=None)` |
| `LZMACompressor` | `LZMACompressor(format=FORMAT_XZ, check=-1, preset=None, filters=None)` ; `compress(data)`, `flush()` |
| `LZMADecompressor` | `LZMADecompressor(format=FORMAT_AUTO, memlimit=None, filters=None)` ; `decompress(data, max_length=-1)` ; `check`, `eof`, `needs_input`, `unused_data` |
| `lzma.compress` / `lzma.decompress` | `compress(data, format=FORMAT_XZ, check=-1, preset=None, filters=None)` / `decompress(data, format=FORMAT_AUTO, memlimit=None, filters=None)` |
| `lzma.is_check_supported(check)` | Somme de contrôle supportée ? |
| Constantes de format | `FORMAT_AUTO`, `FORMAT_XZ`, `FORMAT_ALONE`, `FORMAT_RAW` |
| Sommes de contrôle | `CHECK_NONE`, `CHECK_CRC32`, `CHECK_CRC64`, `CHECK_SHA256`, `CHECK_ID_MAX`, `CHECK_UNKNOWN` |
| Préréglages | `PRESET_DEFAULT`, `PRESET_EXTREME` |
| Filtres | `FILTER_LZMA1`, `FILTER_LZMA2`, `FILTER_DELTA`, `FILTER_X86`, `FILTER_IA64`, `FILTER_ARM`, `FILTER_ARMTHUMB`, `FILTER_POWERPC`, `FILTER_SPARC` |
| Options de filtre | `MF_HC3`, `MF_HC4`, `MF_BT2`, `MF_BT3`, `MF_BT4`, `MODE_FAST`, `MODE_NORMAL` |
| Exception | `lzma.LZMAError` |

### Explication individuelle de chaque API {#explication-individuelle-de-chaque-api-zlib}

#### `zlib`

##### `zlib.compress(data, /, level=-1, wbits=15)` / `zlib.decompress(data, /, wbits=15, bufsize=16384)`

- `data` : `bytes`-like (**pas** `str` : `TypeError`). Retour : `bytes`. `zlib.error` si flux invalide/tronqué.
- `bufsize` n'est que la taille **initiale** du tampon de sortie.

```python
import zlib
raw = ("bonjour " * 1000).encode("utf-8")
packed = zlib.compress(raw, level=9)
print(len(raw), "->", len(packed))
assert zlib.decompress(packed) == raw
print(zlib.decompress(zlib.compress(b"x", wbits=31), wbits=31 | 0))   # format gzip (compress wbits : 3.11)
```

##### `zlib.compressobj(...)` et objet compresseur

| Paramètre | Rôle |
|---|---|
| `level` | 0–9 ou `-1` |
| `method` | Seule valeur supportée : `zlib.DEFLATED` |
| `wbits` | Format/fenêtre ([Paramètre `wbits` de zlib (format du flux)](#paramètre-wbits-de-zlib-format-du-flux)) |
| `memLevel` | 1–9 : mémoire interne (défaut 8) |
| `strategy` | `Z_DEFAULT_STRATEGY`, `Z_FILTERED` (données « filtrées »), `Z_HUFFMAN_ONLY`, `Z_RLE` (séquences répétées), `Z_FIXED` |
| `zdict` | Dictionnaire prédéfini (octets) — même dictionnaire requis à la décompression |

Méthodes : `compress(data)` retourne des octets (parfois vides, tampon interne) ; **`flush(mode=Z_FINISH)`** termine (obligatoire !) ; `copy()` duplique l'état. Modes de `flush` : `Z_SYNC_FLUSH`/`Z_FULL_FLUSH` (points de resynchronisation pour des protocoles), `Z_FINISH` (fin).

```python
import zlib

def compress_stream(source, destination, level: int = 6, chunk_size: int = 64 * 1024) -> None:
    compressor = zlib.compressobj(level)
    while block := source.read(chunk_size):
        destination.write(compressor.compress(block))
    destination.write(compressor.flush())            # sans flush(), la fin du flux est perdue
```

##### `zlib.decompressobj(wbits=MAX_WBITS[, zdict])` et objet décompresseur

- `decompress(data, max_length=0)` : `max_length > 0` **plafonne la sortie** ; l'entrée non traitée est placée dans `unconsumed_tail` (à renvoyer à l'appel suivant).
- `unused_data` : octets **après** la fin du flux (ex. flux suivant concaténé).
- `eof` (3.3) : `True` quand la fin du flux a été atteinte.
- `flush([length])`, `copy()`.

```python
import zlib

def bounded_zlib_decompress(data: bytes, max_output: int, wbits: int = zlib.MAX_WBITS | 32) -> bytes:
    """Décompresse zlib/gzip en refusant de dépasser `max_output` octets (anti-bombe)."""
    decompressor = zlib.decompressobj(wbits)
    output = bytearray()
    pending = data
    while not decompressor.eof:
        chunk = decompressor.decompress(pending, 64 * 1024)
        output += chunk
        if len(output) > max_output:
            raise ValueError("sortie décompressée trop volumineuse")
        pending = decompressor.unconsumed_tail
        if not chunk and not pending:
            break                                       # plus rien à produire
    if not decompressor.eof:
        raise ValueError("flux tronqué")
    return bytes(output)
```

##### `zlib.crc32(data[, value])` et `zlib.adler32(data[, value])`

Somme de contrôle (entier **non signé** 32 bits). `value` = valeur initiale pour un calcul **incrémental** (défaut : 0 pour `crc32`, 1 pour `adler32`).

```python
import zlib
checksum = 0
with open("gros.bin", "rb") as handle:
    while block := handle.read(1 << 20):
        checksum = zlib.crc32(block, checksum)            # incrémental
print(f"{checksum:08x}")
```

 CRC/Adler détectent les **erreurs accidentelles**, pas les altérations malveillantes (voir `hashlib`).

##### Constantes

`Z_BEST_SPEED` (1), `Z_BEST_COMPRESSION` (9), `Z_DEFAULT_COMPRESSION` (-1), `Z_NO_COMPRESSION` (0) ; `ZLIB_VERSION` (version à la compilation), `ZLIB_RUNTIME_VERSION` (version chargée).

#### `gzip`

##### `gzip.open(filename, mode='rb', compresslevel=9, encoding=None, errors=None, newline=None)`

- `mode` : binaire `'r'`, `'rb'`, `'a'`, `'ab'`, `'w'`, `'wb'`, `'x'`, `'xb'` ; **texte** `'rt'`, `'at'`, `'wt'`, `'xt'` (alors `encoding`, `errors`, `newline` s'appliquent).
- `filename` : chemin (`str`/`PathLike`) **ou objet fichier** binaire.
- `compresslevel` par défaut **9** : lent ; 6 est souvent un meilleur compromis.

```python
import gzip

with gzip.open("journal.log.gz", "wt", encoding="utf-8", compresslevel=6) as output:
    for number in range(1000):
        output.write(f"ligne {number}\n")

with gzip.open("journal.log.gz", "rt", encoding="utf-8") as source:   # lecture ligne à ligne en flux
    for line in source:
        if line.endswith("999\n"):
            print(line.strip())
```

**Erreurs fréquentes.** Oublier `'t'` (on obtient des `bytes`) ; omettre `encoding` en mode texte (défaut = locale) ; ajouter (`'ab'`) à un `.gz` : **crée un nouveau membre** (valide mais le ratio global baisse) ; `BadGzipFile` sur un fichier qui n'est pas du gzip ; `EOFError: Compressed file ended before the end-of-stream marker` si tronqué.

##### `gzip.GzipFile(filename=None, mode=None, compresslevel=9, fileobj=None, mtime=None)`

Classe de base de `gzip.open` (objet fichier binaire). `fileobj` : fichier/flux **sous-jacent** (alors `filename` ne sert qu'à l'en-tête). `mtime` : date écrite dans l'en-tête (défaut : maintenant ; **`0` pour la reproductibilité**). Méthodes : `peek(n)` (lit sans avancer), `rewind()` (retour au début, lecture), `fileno()`, `seek`, etc. Attributs : `mtime` (de l'en-tête, lecture), `name`, `mode`.

```python
import gzip, io

buffer = io.BytesIO()
with gzip.GzipFile(filename="", mode="wb", fileobj=buffer, mtime=0, compresslevel=6) as compressed:
    compressed.write(b"contenu reproductible")
print(buffer.getvalue()[:10].hex())              # en-tête : 1f8b08 00 00000000 ...  (mtime = 0)
```

##### `gzip.compress(data, compresslevel=9, *, mtime=None)` / `gzip.decompress(data)`

One-shot ; `decompress` traite plusieurs **membres concaténés**. `mtime=0` rend la sortie déterministe. Exceptions : `BadGzipFile`, `EOFError`, `zlib.error`.

```python
import gzip
data = b"a" * 10_000
packed = gzip.compress(data, compresslevel=6, mtime=0)
assert gzip.decompress(packed) == data
```

#### `bz2`

##### `bz2.open`, `bz2.BZ2File`

`bz2.open(filename, mode='rb', compresslevel=9, encoding=None, errors=None, newline=None)` ; modes comme gzip. `BZ2File(filename, mode='r', *, compresslevel=9)` : `filename` chemin ou objet fichier ; supporte `peek`, `read1`, `readinto`, `seek` (lent : relit depuis le début), `readable/seekable/writable`. Le **multi-flux** (fichiers `.bz2` concaténés) est supporté en lecture.

```python
import bz2

with bz2.open("donnees.txt.bz2", "wt", encoding="utf-8", compresslevel=9) as output:
    output.write("texte répétitif " * 10_000)
with bz2.open("donnees.txt.bz2", "rt", encoding="utf-8") as source:
    print(len(source.read()))
```

##### `bz2.compress(data, compresslevel=9)` / `bz2.decompress(data)`

One-shot ; `ValueError` (niveau hors 1–9), `OSError` (flux invalide), `EOFError` (flux incomplet).

##### `bz2.BZ2Compressor(compresslevel=9)` / `bz2.BZ2Decompressor`

```python
import bz2

compressor = bz2.BZ2Compressor(9)
parts = [compressor.compress(block) for block in (b"un ", b"deux ", b"trois")]
parts.append(compressor.flush())                  # obligatoire
packed = b"".join(parts)

decompressor = bz2.BZ2Decompressor()
print(decompressor.decompress(packed), decompressor.eof, decompressor.unused_data)
```

`BZ2Decompressor.decompress(data, max_length=-1)` : `max_length ≥ 0` plafonne la sortie ; `needs_input` indique s'il faut fournir plus de données ; `eof`, `unused_data` (données **après** le flux ; un `BZ2Decompressor` ne gère **qu'un** flux — itérer pour le suivant).

#### `lzma`

##### `lzma.open`, `lzma.LZMAFile`

`lzma.open(filename, mode="rb", *, format=None, check=-1, preset=None, filters=None, encoding=None, errors=None, newline=None)`.
- **Lecture** : `format` (défaut `FORMAT_AUTO`), `filters` (seulement pour `FORMAT_RAW`), `memlimit` non exposé ici.
- **Écriture** : `format` (défaut `FORMAT_XZ`), `check`, `preset`, `filters`.
- `check=-1` : défaut du format (**CRC64** pour `.xz`).

```python
import lzma

with lzma.open("donnees.xz", "wb", preset=6, check=lzma.CHECK_CRC64) as output:
    output.write(b"donnees " * 100_000)
with lzma.open("donnees.xz", "rb") as source:
    print(len(source.read()))
```

##### `lzma.compress(...)`, `lzma.decompress(...)`

```python
import lzma
packed = lzma.compress(b"hello" * 1000, preset=9 | lzma.PRESET_EXTREME)     # lent, mémoire élevée
print(len(packed))
print(lzma.decompress(packed, memlimit=64 * 1024 * 1024)[:5])               # limite mémoire de décompression
```

`memlimit` (octets) : dépassé → `LZMAError` (limite la mémoire utilisée par une archive hostile). `format=FORMAT_AUTO` détecte `.xz` ou `.lzma`.

##### `LZMACompressor` / `LZMADecompressor`

```python
import lzma

compressor = lzma.LZMACompressor(format=lzma.FORMAT_XZ, check=lzma.CHECK_SHA256, preset=6)
packed = compressor.compress(b"morceau 1 ") + compressor.compress(b"morceau 2") + compressor.flush()

decompressor = lzma.LZMADecompressor()
print(decompressor.decompress(packed), decompressor.check == lzma.CHECK_SHA256, decompressor.eof)
```

`LZMADecompressor.decompress(data, max_length=-1)` ; attributs `check` (somme de contrôle détectée), `eof`, `needs_input`, `unused_data`.

##### Chaînes de filtres personnalisées

Une chaîne est une **liste de dictionnaires** (le dernier doit être `FILTER_LZMA1`/`LZMA2`) :

```python
import lzma

filters = [
    {"id": lzma.FILTER_DELTA, "dist": 4},                                   # utile pour données numériques régulières
    {"id": lzma.FILTER_LZMA2, "preset": 7 | lzma.PRESET_EXTREME, "dict_size": 16 * 1024 * 1024},
]
packed = lzma.compress(bytes(range(256)) * 400, format=lzma.FORMAT_XZ, filters=filters)
```

Clés LZMA : `preset`, `dict_size`, `lc`, `lp`, `pb`, `mode` (`MODE_FAST`/`MODE_NORMAL`), `nice_len`, `mf` (`MF_HC3`…`MF_BT4`), `depth`. Filtres BCJ (`FILTER_X86`, `FILTER_ARM`, `FILTER_ARMTHUMB`, `FILTER_IA64`, `FILTER_POWERPC`, `FILTER_SPARC`) : améliorent la compression d'**exécutables** par architecture. `FILTER_DELTA` : clé `dist` (1–256).

##### `lzma.is_check_supported(check)`

`True` si la somme de contrôle est disponible dans la liblzma utilisée (`CHECK_NONE`, `CHECK_CRC32`, `CHECK_CRC64`, `CHECK_SHA256`) ; `CHECK_CRC32` et `CHECK_NONE` sont toujours supportés.

#### Décompression bornée **générique** (bz2 / lzma)

```python
import bz2
import lzma


def bounded_decompress(decompressor, data: bytes, max_output: int) -> bytes:
    """Fonctionne avec BZ2Decompressor et LZMADecompressor (un seul flux)."""
    output = bytearray()
    chunk = decompressor.decompress(data, 64 * 1024)
    while True:
        output += chunk
        if len(output) > max_output:
            raise ValueError("sortie décompressée trop volumineuse")
        if decompressor.eof:
            break
        if decompressor.needs_input:
            raise ValueError("flux tronqué")
        chunk = decompressor.decompress(b"", 64 * 1024)      # demander la suite sans nouvelle entrée
    return bytes(output)

bomb_safe = bounded_decompress(lzma.LZMADecompressor(memlimit=64 * 1024 * 1024),
                               lzma.compress(b"x" * 1_000_000), max_output=10_000_000)
print(len(bomb_safe))
```

#### Lecture **bornée** d'un fichier compressé

```python
import gzip

def read_limited(path: str, limit: int = 100 * 1024 * 1024) -> bytes:
    with gzip.open(path, "rb") as source:
        data = source.read(limit + 1)                        # lit au plus limit+1 octets
    if len(data) > limit:
        raise ValueError("fichier décompressé trop volumineux")
    return data
```

### Exemples pratiques

#### Compresser un fichier en flux (mémoire constante)

```python
import gzip
import shutil
from pathlib import Path

def gzip_file(source: Path, level: int = 6) -> Path:
    destination = source.with_name(source.name + ".gz")
    with source.open("rb") as raw, gzip.open(destination, "wb", compresslevel=level) as packed:
        shutil.copyfileobj(raw, packed, length=1024 * 1024)
    return destination
```

#### Comparatif empirique de trois algorithmes

```python
"""bench_compress.py — compare ratio et temps de gzip/bz2/xz sur un fichier."""
import bz2
import gzip
import lzma
import sys
import time
from pathlib import Path

data = Path(sys.argv[1]).read_bytes()
candidates = {
    "gzip -6": lambda d: gzip.compress(d, compresslevel=6, mtime=0),
    "gzip -9": lambda d: gzip.compress(d, compresslevel=9, mtime=0),
    "bz2 -9": lambda d: bz2.compress(d, 9),
    "xz  -6": lambda d: lzma.compress(d, preset=6),
}
print(f"original : {len(data):,} octets")
for name, compress in candidates.items():
    start = time.perf_counter()
    packed = compress(data)
    elapsed = time.perf_counter() - start
    print(f"{name:8} {len(packed):>12,} octets  ratio={len(packed)/len(data):6.1%}  {elapsed:6.2f} s")
```

Lancement : `python bench_compress.py fichier.txt`. Résultats dépendent du **type de données** (texte vs binaire déjà compressé).

#### Lire un fichier `.gz` concaténé et compter les membres

```python
import gzip, io

blob = gzip.compress(b"A", mtime=0) + gzip.compress(b"B", mtime=0)
print(gzip.decompress(blob))                       # b'AB' : les membres concaténés sont lus à la suite
```

### Cas d'utilisation réels

Rotation de logs (`.gz`), transferts réseau (HTTP `Content-Encoding: gzip`/`deflate`), sauvegardes (`.tar.xz`), caches disque, paquets (`.whl` = ZIP/deflate), sérialisation compressée (`pickle`/`json` + gzip), CRC-32 dans des protocoles.

### Spécificités Windows

Comportement identique ; points d'attention : **mode texte** (fins de ligne, `newline`), encodage par défaut (cp1252) → `encoding="utf-8"` ; fichiers verrouillés pendant la lecture ; chemins longs ; `bz2`/`lzma` normalement présents dans les distributions officielles.

### Spécificités Linux

`bz2`/`lzma` peuvent manquer sur des builds personnalisés (`libbz2-dev`, `liblzma-dev` à installer **avant** de compiler Python) ; outils externes équivalents (`gzip`, `bzip2`, `xz`, `zstd`) accessibles via `subprocess` ; `xz -T0` pour le multi-thread (non disponible nativement en Python).

### Sécurité

1. **Bombes de décompression** : un petit fichier peut produire des gigaoctets (DEFLATE ≈ 1000:1, bzip2/xz bien plus). Toujours **borner** la sortie (`max_length`, `read(limit+1)`, [Décompression bornée générique (bz2 / lzma)](#décompression-bornée-générique-bz2--lzma)–[Lecture bornée d'un fichier compressé](#lecture-bornée-dun-fichier-compressé)) pour toute donnée non fiable.
2. **Mémoire LZMA** : `memlimit` côté décompression ; des archives `preset 9` exigent beaucoup de mémoire.
3. **CRC/Adler ≠ authenticité** : un attaquant recalcule le CRC ; utiliser `hashlib`/`hmac`/signatures.
4. **Attaques par compression** (CRIME/BREACH) : ne jamais compresser des secrets mélangés à des données contrôlées par un attaquant avant chiffrement.
5. **Métadonnées gzip** : nom de fichier et `mtime` fuient dans l'en-tête → `filename=""`, `mtime=0` en publication.
6. Fichiers **tronqués/corrompus** : gérer `EOFError`, `BadGzipFile`, `zlib.error`, `OSError`, `LZMAError`.
7. Ne pas décompresser en mémoire des flux illimités reçus du réseau.

### Performance

- `gzip -1…-6` : rapide ; `-9` : gain marginal, coût élevé. `bz2` : lent (compression **et** décompression). `xz` : compression lente, décompression raisonnable, mémoire élevée.
- Lire/écrire par gros blocs (≥ 64 Ko, idéalement 1 Mio).
- `zlib` > `gzip` pour de petites données en mémoire (pas d'en-tête de fichier).
- Pas de multithreading natif de la compression : paralléliser **par fichier** (`concurrent.futures.ProcessPoolExecutor`).
- Le GIL est libéré pendant la (dé)compression de gros blocs (zlib/bz2/lzma) : les threads peuvent aider en E/S + compression de fichiers distincts.
- Dictionnaires (`zdict`) : meilleurs ratios sur de nombreux petits messages similaires.

### Alternatives

`zstandard`/`pyzstd` (tiers ; `compression.zstd` en 3.14 *(à vérifier)*) — excellent compromis vitesse/ratio ; `lz4` (tiers, très rapide) ; `brotli` (tiers, Web) ; `snappy` ; `py7zr` ; outils système (`pigz` multi-thread, `xz -T`, `zstd`).

### Comparaisons

| Critère | gzip/zlib | bz2 | xz/lzma |
|---|---|---|---|
| Vitesse de compression | ++ | − | −− |
| Vitesse de décompression | ++ | − | + |
| Ratio (texte) | moyen | bon | **le meilleur** |
| Mémoire | faible | moyenne | **élevée** (preset 9) |
| Accès aléatoire | non | non (blocs) | non (sauf blocs xz multiples) |
| Universalité | **maximale** | bonne | bonne |
| Somme de contrôle intégrée | CRC-32 | CRC-32 | CRC-64/32/SHA-256 |

| Besoin | Choix |
|---|---|
| Logs, HTTP, compatibilité | **gzip** |
| Distribution de sources, archives longue durée | **xz** |
| Données déjà compressées | aucune compression |
| Débit maximal | lz4/zstd (tiers) |

### Références officielles

**Références** : https://docs.python.org/3/library/zlib.html · https://docs.python.org/3/library/gzip.html · https://docs.python.org/3/library/bz2.html · https://docs.python.org/3/library/lzma.html

## Module `zipfile` : archives ZIP

> **Note de vérification.** Rédigé à partir de la documentation officielle telle que je la connais, sans relecture en ligne pendant la rédaction. Pages de référence : https://docs.python.org/3/library/zipfile.html et https://docs.python.org/3/library/tarfile.html. Les nouveautés récentes (3.12–3.14) sont marquées *(à vérifier)* lorsque je ne suis pas certain.

### Présentation

`zipfile` lit, écrit, liste et teste des archives **ZIP** (format PKWARE). Un ZIP est un **conteneur à accès aléatoire** : un **répertoire central** (en fin de fichier) liste les entrées, chacune étant compressée **individuellement**.

```
[ en-tête local 1 | données 1 ][ en-tête local 2 | données 2 ] ... [ répertoire central ][ fin de répertoire (EOCD) ]
```

Conséquences : on peut lire une entrée sans décompresser les autres ; on peut **ajouter** des entrées (mode `'a'`) ; la sécurité repose sur le contrôle des **noms** d'entrées et des **tailles**.

### Objectif

Créer/extraire des archives ; manipuler les métadonnées (`ZipInfo`) ; naviguer avec `zipfile.Path` ; **extraire de façon sûre** (Zip Slip, zip bombs) ; connaître les limites (chiffrement, liens symboliques, Zip64, encodages).

### Installation

Aucune. La compression `ZIP_DEFLATED` exige `zlib`, `ZIP_BZIP2` exige `bz2`, `ZIP_LZMA` exige `lzma` (présents dans une installation standard ; modules compilés optionnels).

### Importation

```python
import zipfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED, BadZipFile
```

### Architecture et fonctionnement

#### Méthodes de compression

| Constante | Méthode | Prérequis | Niveau (`compresslevel`) |
|---|---|---|---|
| `ZIP_STORED` | Aucune (stockage) | — | — |
| `ZIP_DEFLATED` | Deflate | `zlib` | 0–9 (défaut zlib) |
| `ZIP_BZIP2` | bzip2 | `bz2` | 1–9 |
| `ZIP_LZMA` | LZMA | `lzma` | ignoré |
| `ZIP_ZSTANDARD` | Zstandard | Python 3.14+ *(à vérifier)* | — |

Le défaut du constructeur est **`ZIP_STORED`** : sans argument, **rien n'est compressé** (piège fréquent).

#### Limites du format et de l'implémentation

| Sujet | Comportement |
|---|---|
| **Zip64** | Archives > 4 Gio ou > 65 535 entrées : géré (`allowZip64=True` par défaut depuis 3.4) ; `LargeZipFile` si désactivé et dépassement |
| **Dates** | Format DOS : précision **2 s**, années **1980–2107** ; `ValueError` si < 1980 (sauf `strict_timestamps=False`) |
| **Chiffrement** | **Lecture seule** de l'ancien chiffrement *ZipCrypto* (faible) ; **pas** de création chiffrée, **pas** d'AES |
| **Liens symboliques** | Non créés à l'extraction : une entrée « lien » est écrite comme **fichier régulier** contenant la cible |
| **Permissions** | Stockées dans `external_attr >> 16` ; **non restaurées** par `extract` |
| **Noms** | Séparateur `/` ; encodage UTF-8 si le bit 11 (`flag_bits & 0x800`) est positionné, sinon **cp437** ; `metadata_encoding` (3.11) pour relire d'autres encodages |
| **Doublons** | Écrire deux fois le même nom émet un `UserWarning` ; la lecture retourne la **dernière** entrée |
| **Commentaire** | `bytes`, ≤ 65 535 octets |

#### Exceptions

| Exception | Cas |
|---|---|
| `zipfile.BadZipFile` (alias historique `BadZipfile`) | Fichier non-ZIP/corrompu, CRC invalide |
| `zipfile.LargeZipFile` | Dépassement de limite avec `allowZip64=False` |
| `KeyError` | Membre inexistant (`getinfo`, `read`, `open`) |
| `RuntimeError` | Fichier chiffré sans mot de passe / mot de passe incorrect ; méthode de compression non implémentée |
| `NotImplementedError` | Méthode de compression/chiffrement non supportée |
| `ValueError` | Archive fermée, date < 1980, mode invalide |
| `OSError`, `FileNotFoundError`, `PermissionError` | E/S |

### API complète et inventaire

#### Niveau module

| API | Rôle |
|---|---|
| `zipfile.is_zipfile(filename)` | `bool` : signature ZIP présente (accepte chemin ou objet fichier) |
| `zipfile.ZipFile` | Classe principale |
| `zipfile.ZipInfo` | Métadonnées d'une entrée |
| `zipfile.Path` (3.8) | Navigation façon `pathlib` |
| `zipfile.PyZipFile` | Spécialisation pour archiver des modules Python (`writepy`) |
| `zipfile.ZipExtFile` | Flux retourné par `ZipFile.open` (lecture) |
| Constantes | `ZIP_STORED`, `ZIP_DEFLATED`, `ZIP_BZIP2`, `ZIP_LZMA` (+ zstd 3.14) |
| Exceptions | `BadZipFile`, `LargeZipFile` |
| Ligne de commande | `python -m zipfile -l|-e|-c|-t` |

#### `ZipFile`

Constructeur : `ZipFile(file, mode='r', compression=ZIP_STORED, allowZip64=True, compresslevel=None, *, strict_timestamps=True, metadata_encoding=None)`

Méthodes : `close`, `getinfo`, `infolist`, `namelist`, `open`, `extract`, `extractall`, `printdir`, `setpassword`, `read`, `testzip`, `write`, `writestr`, `mkdir` (3.11).
Attributs : `filename`, `debug`, `comment`.

#### `ZipInfo`

Constructeur : `ZipInfo(filename='NoName', date_time=(1980, 1, 1, 0, 0, 0))`.
Attributs : `filename`, `date_time`, `compress_type`, `comment`, `extra`, `create_system`, `create_version`, `extract_version`, `reserved`, `flag_bits`, `volume`, `internal_attr`, `external_attr`, `header_offset`, `CRC`, `compress_size`, `file_size`.
Méthodes : `from_file(filename, arcname=None, *, strict_timestamps=True)` (classe, 3.6), `is_dir()` (3.6), `FileHeader(zip64=None)`.

#### `zipfile.Path`

`Path(root, at='')` ; membres : `name`, `stem`, `suffix`, `suffixes` (3.11), `filename`, `parent`, `open()`, `iterdir()`, `is_dir()`, `is_file()`, `exists()`, `read_text()`, `read_bytes()`, `joinpath()`, `/`. Méthodes `glob`/`rglob` ajoutées dans des versions récentes (3.12) *(à vérifier)*.

### Explication individuelle de chaque API

#### Constructeur `ZipFile(...)`

| Paramètre | Type | Défaut | Rôle |
|---|---|---|---|
| `file` | `str`/`PathLike`/objet fichier binaire | — | Archive (un objet fichier doit être binaire ; **`seekable`** requis pour `'r'`/`'a'`) |
| `mode` | `str` | `'r'` | `'r'` lecture ; `'w'` **crée/écrase** ; `'x'` crée **exclusivement** (`FileExistsError`) ; `'a'` ajoute (crée si absent) |
| `compression` | constante | `ZIP_STORED` | Méthode **par défaut** des nouvelles entrées |
| `allowZip64` | `bool` | `True` | Autorise Zip64 |
| `compresslevel` | `int | None` | `None` | Niveau pour `ZIP_DEFLATED` (0–9) / `ZIP_BZIP2` (1–9) |
| `strict_timestamps` | `bool` | `True` | `False` : ramène les dates hors plage à 1980/2107 |
| `metadata_encoding` | `str | None` | `None` | (3.11, **lecture seule**) encodage des noms/commentaires non-UTF-8 |

Toujours utiliser comme **gestionnaire de contexte** (l'archive en écriture est **finalisée à la fermeture** : sans `close()`, le répertoire central n'est pas écrit → archive illisible).

```python
import zipfile

with zipfile.ZipFile("sauvegarde.zip", "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
    archive.write("rapport.txt")
```

**Erreurs fréquentes.** Oublier `compression=ZIP_DEFLATED` (aucune compression) ; ouvrir en `'w'` et écraser une archive existante ; ne pas fermer l'archive ; passer un fichier texte au lieu de binaire.

#### `ZipFile.write(filename, arcname=None, compress_type=None, compresslevel=None)`

- Ajoute un **fichier du disque**. `arcname` : nom dans l'archive (défaut : `filename` **sans lecteur ni séparateurs initiaux**).
- Conserve `mtime` et les **permissions** (dans `external_attr`).
- Sur un **dossier**, crée seulement l'**entrée de dossier**, **pas** son contenu (parcourir soi-même).
- Retour : `None`. Exceptions : `ValueError` (archive en lecture, date < 1980), `FileNotFoundError`.

```python
import zipfile
from pathlib import Path

def zip_directory(source: Path, output: Path) -> None:
    """Archive récursivement `source` en conservant l'arborescence relative."""
    source = source.resolve()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_symlink():
                continue                                   # éviter d'embarquer des liens
            archive.write(path, arcname=path.relative_to(source).as_posix())

zip_directory(Path("projet"), Path("projet.zip"))
```

 Si `output` est **dans** `source`, l'archive s'inclut elle-même : l'exclure.

#### `ZipFile.writestr(zinfo_or_arcname, data, compress_type=None, compresslevel=None)`

- Écrit des **données en mémoire** (`str` encodée UTF-8, ou `bytes`).
- Avec un **nom** : date = maintenant, permissions `0o600`, compression = celle de l'archive.
- Avec un **`ZipInfo`** : c'est son `compress_type` qui s'applique (**défaut `ZIP_STORED`**) → le définir explicitement.

```python
import zipfile

with zipfile.ZipFile("demo.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    archive.writestr("lisez-moi.txt", "Bonjour\n")

    info = zipfile.ZipInfo("run.sh", date_time=(2025, 1, 1, 0, 0, 0))   # date fixe : reproductible
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o755 << 16                                    # permissions Unix (rwxr-xr-x)
    archive.writestr(info, "#!/bin/sh\necho hello\n")
```

#### `ZipFile.mkdir(zinfo_or_directory_name, mode=511)` (3.11)

Crée une **entrée de dossier** (utile pour les dossiers vides). `mode` : permissions Unix (`511` = `0o777`).

#### `ZipFile.namelist()`, `infolist()`, `getinfo(name)`, `printdir(file=None)`

| Méthode | Retour |
|---|---|
| `namelist()` | `list[str]` des noms |
| `infolist()` | `list[ZipInfo]` dans l'ordre de l'archive |
| `getinfo(name)` | `ZipInfo` (`KeyError` si absent) |
| `printdir(file=None)` | Affiche nom/date/taille sur `stdout` (le paramètre `file` : 3.14 *(à vérifier)*) |

```python
with zipfile.ZipFile("demo.zip") as archive:
    archive.printdir()
    for info in archive.infolist():
        ratio = info.compress_size / info.file_size if info.file_size else 0
        print(f"{info.filename:30} {info.file_size:>10} -> {info.compress_size:>10}  ({ratio:.0%})")
```

#### `ZipFile.read(name, pwd=None)`

Retourne le contenu décompressé (**`bytes`**) en mémoire ; `name` : `str` ou `ZipInfo` ; `pwd` : `bytes` (ZipCrypto). `KeyError`, `RuntimeError` (mot de passe), `BadZipFile` (CRC). charge tout en mémoire : pour de gros fichiers, utiliser `open`.

```python
text = archive.read("lisez-moi.txt").decode("utf-8")
```

#### `ZipFile.open(name, mode='r', pwd=None, *, force_zip64=False)`

- `mode='r'` : flux binaire (`ZipExtFile` : `read`, `readline`, `peek`, itération, `seek` 3.7+ avec coût).
- `mode='w'` (3.6) : **écrit** une entrée en flux (taille inconnue à l'avance) ; `force_zip64=True` si elle pourrait dépasser 2 Gio.
- Un seul flux d'écriture à la fois.

```python
import io, zipfile

with zipfile.ZipFile("demo.zip") as archive, archive.open("lisez-moi.txt") as member:
    for line in io.TextIOWrapper(member, encoding="utf-8"):      # lecture texte en flux
        print(line.rstrip())
```

#### `ZipFile.extract(member, path=None, pwd=None)` / `ZipFile.extractall(path=None, members=None, pwd=None)`

- Retournent le **chemin normalisé** extrait (`extract`) ou le dossier cible (`extractall`).
- `members` : sous-liste de noms/`ZipInfo`.
- **Assainissement automatique** du nom : lecteur/UNC et séparateurs initiaux retirés, composants `..` supprimés, caractères invalides remplacés (Windows).
- **Ne restaure pas** les permissions (ni le bit exécutable) ni les dates ; les « liens » deviennent des fichiers.
- **Écrase** silencieusement les fichiers existants.

> **La documentation officielle avertit** de ne jamais extraire d'archives non fiables sans inspection préalable. L'assainissement des noms **ne suffit pas** : voir [Extraction sûre (recommandé pour toute archive non fiable)](#extraction-sûre-recommandé-pour-toute-archive-non-fiable) pour une extraction contrôlée (taille, nombre, ratio).

#### `ZipFile.testzip()`

Lit toutes les entrées et vérifie les **CRC** ; retourne le nom du **premier fichier corrompu** ou `None`. Ne détecte pas une altération intentionnelle cohérente (CRC recalculable) : pas une preuve d'intégrité cryptographique.

#### `ZipFile.setpassword(pwd)`, `ZipFile.comment`, `ZipFile.filename`, `ZipFile.debug`

- `setpassword(pwd)` : mot de passe **par défaut** (`bytes`) pour la lecture ; chiffrement ZipCrypto **faible** (cassable).
- `comment` : `bytes` ; modifiable en mode `'w'`/`'a'` ; écrit à la fermeture ; tronqué à 65 535 octets avec avertissement.
- `filename` : chemin de l'archive (ou `None`) ; `debug` : verbosité 0–3.

```python
with zipfile.ZipFile("demo.zip", "a") as archive:
    archive.comment = "créé par monoutil v1".encode("utf-8")
```

#### `ZipFile.close()`

Termine l'archive (écrit le répertoire central). Idempotent. Préférer `with`.

#### `zipfile.ZipInfo` — attributs et méthodes

| Attribut | Sens |
|---|---|
| `filename` | Nom dans l'archive (séparateur `/`) |
| `date_time` | `(année, mois, jour, heure, minute, seconde)` (secondes paires) |
| `compress_type` | Méthode de compression |
| `comment`, `extra` | `bytes` : commentaire, champs étendus |
| `create_system` | `0` = DOS/Windows, `3` = Unix |
| `create_version`, `extract_version`, `reserved` | Versions du format |
| `flag_bits` | Drapeaux (bit 0 = chiffré, bit 11 = noms UTF-8) |
| `volume`, `internal_attr` | Divers (volume ; texte/binaire) |
| `external_attr` | Attributs système : Linux `st_mode << 16` ; Windows bits bas = attributs MS-DOS |
| `header_offset` | Position de l'en-tête local |
| `CRC` | CRC-32 des données |
| `compress_size`, `file_size` | Tailles compressée / d'origine |

Méthodes : `ZipInfo.from_file(filename, arcname=None, *, strict_timestamps=True)` (construit depuis un fichier disque), `is_dir()` (nom terminé par `/`), `FileHeader(zip64=None)` (en-tête local en `bytes`).

```python
import stat, zipfile

with zipfile.ZipFile("demo.zip") as archive:
    for info in archive.infolist():
        unix_mode = info.external_attr >> 16
        print(info.filename, "dir" if info.is_dir() else "file",
              stat.filemode(unix_mode) if unix_mode else "(pas de mode Unix)",
              "chiffré" if info.flag_bits & 0x1 else "")
        if stat.S_ISLNK(unix_mode):
            print("   entrée de type lien symbolique")
```

#### `zipfile.is_zipfile(filename)`

`True` si la **signature** de fin de répertoire est trouvée. Test rapide, mais un fichier « ZIP valide » peut être un `.docx`, `.jar`, `.apk`, `.whl`… (ce sont des ZIP). Ne valide ni le contenu ni la sécurité.

#### `zipfile.Path(root, at='')`

```python
import zipfile

root = zipfile.Path("demo.zip")
for item in root.iterdir():
    print(item.name, "dossier" if item.is_dir() else "fichier")
print((root / "lisez-moi.txt").read_text(encoding="utf-8"))
print((root / "lisez-moi.txt").suffix, (root / "lisez-moi.txt").stem)
```

Pas d'extraction ni d'écriture : navigation et lecture seulement. `root` peut être un objet `ZipFile` ouvert ou un chemin.

#### `zipfile.PyZipFile`

Sous-classe de `ZipFile` avec `writepy(pathname, basename='', filterfunc=None)` pour archiver des modules/paquets Python (compilés ou sources) ; utilisation marginale (préférer `zipapp`, `pip wheel`, `python -m build`).

#### Ligne de commande

```bash
python -m zipfile -l archive.zip                 # lister
python -m zipfile -e archive.zip destination/    # extraire (mêmes risques que extractall)
python -m zipfile -c archive.zip fichier1 dossier2
python -m zipfile -t archive.zip                 # tester les CRC
```

#### Extraction **sûre** (recommandé pour toute archive non fiable)

```python
"""safe_unzip.py — extraction ZIP avec garde-fous : chemins, nombre, taille, ratio, liens, chiffrement."""
from __future__ import annotations

import stat
import zipfile
from pathlib import Path

MAX_FILES = 10_000                 # nombre maximal d'entrées
MAX_TOTAL_BYTES = 1 * 1024**3      # 1 Gio décompressés au total
MAX_RATIO = 200                    # ratio de compression maximal (anti zip-bomb)


class UnsafeArchiveError(Exception):
    """Archive refusée car potentiellement dangereuse."""


def safe_extract_zip(archive_path: Path, destination: Path) -> int:
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    total = 0

    with zipfile.ZipFile(archive_path) as archive:
        infos = archive.infolist()
        if len(infos) > MAX_FILES:
            raise UnsafeArchiveError(f"trop d'entrées : {len(infos)}")

        # 1) Validation de TOUTES les entrées avant toute écriture
        for info in infos:
            target = (destination / info.filename).resolve()
            if not target.is_relative_to(destination):
                raise UnsafeArchiveError(f"chemin hors destination : {info.filename!r}")
            if info.flag_bits & 0x1:
                raise UnsafeArchiveError(f"entrée chiffrée : {info.filename!r}")
            if stat.S_ISLNK(info.external_attr >> 16):
                raise UnsafeArchiveError(f"lien symbolique : {info.filename!r}")
            if info.compress_size and info.file_size / info.compress_size > MAX_RATIO:
                raise UnsafeArchiveError(f"ratio suspect : {info.filename!r}")
            total += info.file_size
            if total > MAX_TOTAL_BYTES:
                raise UnsafeArchiveError("taille décompressée totale excessive")

        # 2) Extraction en flux, avec compteur d'octets RÉELLEMENT écrits
        written_total = 0
        for info in infos:
            target = (destination / info.filename).resolve()
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(info) as source, open(target, "xb") as output:   # "x" : refuse d'écraser
                while chunk := source.read(64 * 1024):
                    written_total += len(chunk)
                    if written_total > MAX_TOTAL_BYTES:
                        raise UnsafeArchiveError("limite d'octets écrits dépassée")
                    output.write(chunk)
    return len(infos)


if __name__ == "__main__":
    import sys
    print(safe_extract_zip(Path(sys.argv[1]), Path(sys.argv[2])), "entrées extraites")
```

Limites : en cas d'exception, des fichiers **déjà extraits** restent (extraire dans un `TemporaryDirectory` puis déplacer, voir module [`tempfile`](#module-tempfile--fichiers-et-répertoires-temporaires)) ; les dossiers préexistants de `destination` pouvant contenir des liens symboliques ne sont pas audités.

### Exemples pratiques

#### Archive en mémoire (sans fichier disque)

```python
import io, zipfile

buffer = io.BytesIO()
with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
    archive.writestr("a.txt", "contenu A")
    archive.writestr("dossier/b.txt", "contenu B")
payload = buffer.getvalue()                      # bytes à envoyer (HTTP, e-mail, base de données)

with zipfile.ZipFile(io.BytesIO(payload)) as archive:
    print(archive.namelist())
```

#### Lire un ZIP dont les noms ne sont pas en UTF-8 (3.11+)

```python
import zipfile
with zipfile.ZipFile("ancien.zip", metadata_encoding="cp932") as archive:   # ex. archive japonaise
    print(archive.namelist())
```

(Avant 3.11 : corriger `info.filename.encode("cp437").decode("cp932")` manuellement.)

#### Mettre à jour un seul fichier dans un ZIP

Le format ne permet pas de **remplacer** une entrée en place. Écrire une nouvelle archive :

```python
import shutil, zipfile
from pathlib import Path

def replace_member(archive_path: Path, member: str, new_data: bytes) -> None:
    temporary = archive_path.with_suffix(".tmp")
    with zipfile.ZipFile(archive_path) as source, zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as target:
        for info in source.infolist():
            data = new_data if info.filename == member else source.read(info.filename)
            target.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
    temporary.replace(archive_path)                  # remplacement atomique
```

### Cas d'utilisation réels

Packaging (`.whl`, `.jar`, `.docx` sont des ZIP), sauvegardes portables, téléversements/téléchargements, distribution de jeux de données, lecture de gros fichiers contenus sans tout extraire (`open`/`Path`).

### Spécificités Windows

Noms réservés (`CON`, `NUL`…), caractères interdits (remplacés à l'extraction), chemins > 260 caractères, casse insensible (deux entrées `A.txt`/`a.txt` s'écrasent) ; permissions Unix ignorées ; `external_attr` bas = attributs DOS (lecture seule, caché) ; fichiers verrouillés.

### Spécificités Linux

Les permissions sont **écrites** à la création mais **non restaurées** à l'extraction : appliquer `os.chmod(path, info.external_attr >> 16)` après validation (en masquant setuid/setgid/sticky) ; les liens symboliques ne sont pas recréés ; casse sensible ; encodage des noms : UTF-8 attendu.

```python
mode = (info.external_attr >> 16) & 0o777        # retirer setuid/setgid/sticky
if mode:
    os.chmod(target, mode)
```

### Sécurité

1. **Zip Slip** : noms `../..` ou absolus ; `extract*` assainit, mais valider via `resolve()` + `is_relative_to`.
2. **Zip bomb** (ex. archives imbriquées, ratios extrêmes) : limiter nombre d'entrées, taille totale, ratio, **profondeur d'imbrication**.
3. **Chiffrement ZipCrypto** : obsolète et cassable ; pour la confidentialité, chiffrer avec `cryptography` (volet « Cryptographie et sécurité » (à venir)) ou utiliser un format moderne (7z/AES via outils externes).
4. **Liens symboliques** : jamais recréés à l'extraction par `zipfile`, mais détecter et refuser ceux déclarés (`S_ISLNK`).
5. **Collisions de noms** (casse, normalisation Unicode, doublons) : refuser les doublons.
6. **`testzip()`** ne prouve pas l'authenticité : signer/hacher (`hashlib`, `hmac`).
7. Archives provenant du réseau : extraire dans un dossier isolé temporaire, avec droits minimaux, sans exécuter le contenu.
8. **Ne pas** s'appuyer sur `info.file_size` seul (l'en-tête peut mentir) : compter les octets lus.

### Performance

- `ZIP_STORED` pour des données déjà compressées (JPEG, MP4, ZIP imbriqués) ; `ZIP_DEFLATED` niveau 1–6 pour un bon compromis ; `ZIP_LZMA`/`ZIP_BZIP2` : meilleure compression, plus lent.
- Lire par **flux** (`open`) plutôt que `read` pour de gros fichiers.
- L'écriture/lecture d'une archive est **séquentielle par entrée** ; paralléliser en créant plusieurs archives.
- `extractall` sur de nombreux petits fichiers : coût dominé par le système de fichiers.
- Éviter `ZipFile(..., "a")` répétitif en boucle (réécrit le répertoire central à chaque fermeture) : regrouper les ajouts.

### Alternatives

`tarfile` (+ compression de flux), `shutil.make_archive`/`unpack_archive`, `zipapp` (applications exécutables), `py7zr` (7z, tiers), `pyzipper` (AES, tiers), `zipfile-deflate64`, outils système (`7z`, `zip`, `unzip`) via `subprocess`.

### Comparaisons

| Critère | ZIP | TAR (+ gz/xz) |
|---|---|---|
| Accès aléatoire à une entrée | **oui** | non (séquentiel) |
| Compression | **par entrée** | **globale** (meilleur ratio global) |
| Permissions/propriétaires/liens | partiel | **complets** |
| Ajout d'entrées | oui (`'a'`) | non compressé seulement |
| Chiffrement natif | ZipCrypto faible | aucun |
| Portabilité Windows | **excellente** | moyenne |

### Références officielles

**Références** : https://docs.python.org/3/library/zipfile.html

## Module `tarfile` : archives tar

### Présentation

`tarfile` lit et écrit des archives **tar** (*tape archive*), avec compression de **flux** optionnelle (`gzip`, `bzip2`, `xz`, et `zstd` en 3.14 *(à vérifier)*). Un tar est une **suite séquentielle** d'en-têtes (512 octets) suivis de données : pas d'index central. Il conserve **permissions, propriétaires, dates, liens (symboliques et durs), fichiers spéciaux** — d'où une surface d'attaque plus large que ZIP.

### Objectif

Créer/lire/extraire des archives tar ; maîtriser les **modes d'ouverture** ; utiliser les **filtres d'extraction** (3.12+) ; construire des archives reproductibles ; comprendre le streaming.

### Installation

Aucune. Les compressions utilisent `gzip`/`zlib`, `bz2`, `lzma` (modules de la stdlib, optionnels à la compilation).

### Importation

```python
import tarfile
from tarfile import TarFile, TarInfo
```

### Architecture et fonctionnement

#### Modes d'ouverture de `tarfile.open`

| Mode | Signification |
|---|---|
| `'r'` ou `'r:*'` | Lecture, **détection automatique** de la compression (accès aléatoire) |
| `'r:'` | Lecture sans compression |
| `'r:gz'`, `'r:bz2'`, `'r:xz'` (+ `'r:zst'` 3.14 *(à vérifier)*) | Lecture avec compression précise |
| `'w'` ou `'w:'` | Écriture sans compression (écrase) |
| `'w:gz'`, `'w:bz2'`, `'w:xz'` | Écriture compressée |
| `'x'`, `'x:gz'`… | Création **exclusive** (`FileExistsError`) |
| `'a'` ou `'a:'` | **Ajout**, uniquement **sans compression** |
| `'r\|*'`, `'r\|gz'`, `'w\|gz'`… | Mode **flux** (`\|`) : lecture/écriture **séquentielle** sur un fichier **non seekable** (tube, socket) |

Paramètres de compression passés à `open` : `compresslevel` (gz, bz2), `preset` (xz).

#### Formats

`tarfile.USTAR_FORMAT` (noms ≤ 256 caractères, fichiers ≤ 8 Gio), `tarfile.GNU_FORMAT`, `tarfile.PAX_FORMAT` (**défaut depuis 3.8** : noms Unicode, grandes tailles), `tarfile.DEFAULT_FORMAT`. `tarfile.ENCODING` : encodage par défaut des noms (encodage du système de fichiers).

#### Lecture : séquentielle vs accès aléatoire

- Itérer `for member in tar:` lit les en-têtes **à la demande** (efficace).
- `getmembers()`/`getnames()` lisent **toute** l'archive (coûteux sur de gros tar compressés).
- Dans un `.tar.gz`, « se déplacer » en arrière **recommence la décompression** depuis le début.

#### Exceptions {#exceptions-tarfile}

| Exception | Cas |
|---|---|
| `tarfile.TarError` | Base |
| `ReadError` | Archive illisible / non-tar |
| `CompressionError` | Méthode de compression non supportée |
| `StreamError` | Opération interdite en mode flux |
| `ExtractError` | Erreur d'extraction non fatale (selon `errorlevel`) |
| `HeaderError` | En-tête invalide |
| `FilterError` (3.12) et sous-classes | **Rejet par un filtre d'extraction** : `AbsolutePathError`, `OutsideDestinationError`, `SpecialFileError`, `AbsoluteLinkError`, `LinkOutsideDestinationError` |
| `KeyError` | `getmember`/`extractfile` : membre absent |

### API complète et inventaire

#### Niveau module

| API | Rôle |
|---|---|
| `tarfile.open(name=None, mode='r', fileobj=None, bufsize=10240, **kwargs)` | Ouvre une archive (alias de `TarFile.open`) |
| `tarfile.is_tarfile(name)` | Lisible comme tar ? |
| `tarfile.TarFile`, `tarfile.TarInfo` | Classes principales |
| `tarfile.fully_trusted_filter`, `tar_filter`, `data_filter` | Filtres d'extraction (3.12 et correctifs de sécurité des branches antérieures) |
| Constantes de format | `USTAR_FORMAT`, `GNU_FORMAT`, `PAX_FORMAT`, `DEFAULT_FORMAT`, `ENCODING` |
| Constantes de type | `REGTYPE`, `AREGTYPE`, `LNKTYPE`, `SYMTYPE`, `DIRTYPE`, `FIFOTYPE`, `CONTTYPE`, `CHRTYPE`, `BLKTYPE`, `GNUTYPE_SPARSE` |
| Exceptions | voir [Exceptions](#exceptions-tarfile) |
| Ligne de commande | `python -m tarfile -l|-e|-c|-t` |

#### `TarFile`

Méthodes : `open` (classe), `getmember`, `getmembers`, `getnames`, `list`, `next`, `extractall`, `extract`, `extractfile`, `add`, `addfile`, `gettarinfo`, `close`.
Attributs : `pax_headers`, `errorlevel`, `format`, `encoding`, `errors`, `tarinfo`, `dereference`, `ignore_zeros`, `debug`, `fileobject`, `extraction_filter` (3.12).

#### `TarInfo`

Attributs : `name`, `size`, `mtime`, `mode`, `type`, `linkname`, `uid`, `gid`, `uname`, `gname`, `pax_headers`, `chksum`, `devmajor`, `devminor`, `offset`, `offset_data`, `sparse`.
Méthodes : `frombuf`, `fromtarfile`, `tobuf`, `isfile`/`isreg`, `isdir`, `issym`, `islnk`, `ischr`, `isblk`, `isfifo`, `isdev`, `replace(...)` (3.12).

### Explication individuelle de chaque API

#### `tarfile.open(name=None, mode='r', fileobj=None, bufsize=10240, **kwargs)`

| Paramètre | Rôle |
|---|---|
| `name` | Chemin (ignoré si `fileobj` est fourni) |
| `mode` | Voir [Modes d'ouverture de `tarfile.open`](#modes-douverture-de-tarfileopen) |
| `fileobj` | Objet fichier **binaire** déjà ouvert (ex. `io.BytesIO`) — non fermé par `tar.close()` |
| `bufsize` | Taille de bloc |
| `**kwargs` | `format`, `encoding`, `errors`, `dereference`, `ignore_zeros`, `errorlevel`, `pax_headers`, `debug`, `compresslevel`, `preset`… |

Toujours en gestionnaire de contexte. Retourne un `TarFile`.

```python
import tarfile

with tarfile.open("sauvegarde.tar.gz", "w:gz", compresslevel=6) as tar:
    tar.add("projet", arcname="projet")           # ajoute récursivement
with tarfile.open("sauvegarde.tar.gz") as tar:     # 'r:*' : compression détectée
    print(tar.getnames()[:5])
```

**Erreurs fréquentes.** `'a:gz'` (ajout à une archive compressée : impossible) ; oublier `with` (archive tronquée : blocs de fin non écrits) ; mode flux + `getmembers`/`seek`.

#### `TarFile.add(name, arcname=None, recursive=True, *, filter=None)`

- Ajoute un fichier/dossier/lien (récursif par défaut). `arcname` : nom dans l'archive.
- `filter` : **fonction** `f(tarinfo) -> tarinfo | None` ; retourner `None` **exclut** l'entrée ; permet de normaliser uid/gid/mtime.
- Les liens symboliques sont archivés **comme liens** (sauf `dereference=True` à l'ouverture).

```python
import tarfile

def exclude_and_normalize(info: tarfile.TarInfo):
    if info.name.endswith((".pyc", ".tmp")) or "/__pycache__" in info.name or "/.git" in info.name:
        return None                                  # exclure
    info.uid = info.gid = 0
    info.uname = info.gname = ""                     # ne pas fuiter les noms d'utilisateurs locaux
    return info

with tarfile.open("projet.tar.gz", "w:gz") as tar:
    tar.add("projet", filter=exclude_and_normalize)
```

 Dans `add`, `filter` agit sur **la création**, pas sur l'extraction (filtres d'extraction : [Filtres d'extraction (3.12 ; correctifs de sécurité des branches antérieures)](#filtres-dextraction-312--correctifs-de-sécurité-des-branches-antérieures)).

#### `TarFile.addfile(tarinfo, fileobj=None)` et `TarFile.gettarinfo(name=None, arcname=None, fileobj=None)`

- `gettarinfo` construit un `TarInfo` depuis un fichier disque (ou un objet fichier).
- `addfile` écrit l'entrée ; pour un fichier régulier il faut fournir `fileobj` et `tarinfo.size` **exact** (ne lit que `size` octets).

```python
import io, tarfile, time

data = "contenu généré\n".encode("utf-8")
info = tarfile.TarInfo(name="docs/note.txt")
info.size = len(data)                                # obligatoire et exact
info.mtime = time.time()
info.mode = 0o644
with tarfile.open("mem.tar", "w") as tar:
    tar.addfile(info, io.BytesIO(data))
```

#### Lecture : `getmember`, `getmembers`, `getnames`, `list`, `next`, itération

| Méthode | Retour / effet |
|---|---|
| `getmember(name)` | `TarInfo` (`KeyError` si absent ; en cas de doublons : le **dernier**) |
| `getmembers()` | `list[TarInfo]` — lit **tout** |
| `getnames()` | `list[str]` |
| `list(verbose=True, *, members=None)` | Affiche façon `tar -tv` |
| `next()` | Prochain `TarInfo` ou `None` |
| `for m in tar:` | Itération paresseuse |

```python
with tarfile.open("projet.tar.gz") as tar:
    tar.list(verbose=True)
    for member in tar:                               # préférable à getmembers() pour les grosses archives
        kind = "d" if member.isdir() else "l" if member.issym() else "-" if member.isfile() else "?"
        print(kind, oct(member.mode), member.size, member.name)
```

#### `TarFile.extractfile(member)`

Retourne un flux **binaire** (`io.BufferedReader`) pour un **fichier régulier** (ou un lien dur) ; `None` pour les autres types ; `KeyError` si absent. Lecture **sans écrire sur le disque**.

```python
with tarfile.open("projet.tar.gz") as tar:
    stream = tar.extractfile("projet/README.md")
    if stream is not None:
        print(stream.read().decode("utf-8")[:200])
```

#### `TarFile.extract(member, path='', set_attrs=True, *, numeric_owner=False, filter=None)` / `extractall(path='.', members=None, *, numeric_owner=False, filter=None)`

| Paramètre | Rôle |
|---|---|
| `member` / `members` | Nom, `TarInfo`, ou sous-liste (`extractall`) |
| `path` | Dossier cible |
| `set_attrs` | Appliquer propriétaire/droits/dates (`extract`) |
| `numeric_owner` | Utiliser uid/gid numériques plutôt que les noms |
| `filter` | **Filtre d'extraction** (voir [Filtres d'extraction (3.12 ; correctifs de sécurité des branches antérieures)](#filtres-dextraction-312--correctifs-de-sécurité-des-branches-antérieures)) |

> **CVE-2007-4559** : sans filtre, un tar peut écrire hors du dossier cible (chemins `..`, absolus, liens symboliques piégés), créer des fichiers spéciaux, ou poser des bits setuid. **N'extraire une archive non fiable qu'avec `filter="data"`.**

#### Filtres d'extraction (3.12 ; correctifs de sécurité des branches antérieures)

Passer `filter="fully_trusted"`, `"tar"`, `"data"`, ou un **callable** `f(member, dest_path) -> TarInfo | None` (retourner `None` ignore le membre, lever `FilterError` l'interrompt).

| Filtre | Fonction | Effet |
|---|---|---|
| `fully_trusted` | `tarfile.fully_trusted_filter` | **Aucune** protection (archives dont vous contrôlez la source) |
| `tar` | `tarfile.tar_filter` | Retire les `/` initiaux ; **refuse** les chemins sortant de la destination ; supprime les bits **setuid/setgid/sticky** et l'**écriture groupe/autres** |
| `data` | `tarfile.data_filter` | Tout `tar` **+** refuse liens absolus/sortants, **fichiers spéciaux** (périphériques, FIFO), normalise les droits (fichiers : lecture/écriture propriétaire, retire l'exécution groupe/autres si absente du propriétaire), ignore `uid/gid/uname/gname` |

**Comportement par défaut** : 3.12–3.13 → `DeprecationWarning` et filtre `fully_trusted` si `filter` est omis ; **3.14 → `data` par défaut** *(à vérifier)*. Définir explicitement `filter=` dans tout code.
Attribut `TarFile.extraction_filter` : filtre par défaut de l'objet.

```python
import tarfile

with tarfile.open("recu.tar.gz") as tar:
    try:
        tar.extractall("destination", filter="data")
    except tarfile.FilterError as exc:                # AbsolutePathError, OutsideDestinationError, ...
        print("archive refusée :", type(exc).__name__, exc)
```

**Filtre personnalisé** (limiter tailles et noms) :

```python
import tarfile

MAX_MEMBER_SIZE = 100 * 1024 * 1024

def strict_filter(member: tarfile.TarInfo, dest_path: str):
    member = tarfile.data_filter(member, dest_path)       # d'abord le filtre de sécurité standard
    if member is None:
        return None
    if member.isfile() and member.size > MAX_MEMBER_SIZE:
        raise tarfile.FilterError(member)                 # refuse l'archive entière
    return member

with tarfile.open("recu.tar") as tar:
    tar.extractall("destination", filter=strict_filter)
```

Le filtre `data` **ne limite pas** la taille totale (bombe de décompression) : à gérer soi-même (voir [Extraction contrôlée avec limites](#extraction-contrôlée-avec-limites)).

#### `TarInfo` — attributs et méthodes

| Attribut | Sens |
|---|---|
| `name` | Chemin dans l'archive |
| `size` | Taille en octets (0 pour dossiers/liens) |
| `mtime` | Date de modification (secondes epoch) |
| `mode` | Permissions (bits `S_I*`) |
| `type` | Constante `REGTYPE`, `DIRTYPE`, `SYMTYPE`, `LNKTYPE`, `CHRTYPE`, `BLKTYPE`, `FIFOTYPE`… |
| `linkname` | Cible (liens) |
| `uid`, `gid`, `uname`, `gname` | Propriétaire/groupe |
| `pax_headers` | En-têtes PAX (dict) |
| `chksum`, `devmajor`, `devminor`, `offset`, `offset_data`, `sparse` | Détails techniques |

Méthodes de test : `isfile()`/`isreg()`, `isdir()`, `issym()`, `islnk()`, `ischr()`, `isblk()`, `isfifo()`, `isdev()` (vrai pour chr/blk/fifo). `replace(name=..., mtime=..., mode=..., linkname=..., uid=..., gid=..., uname=..., gname=..., deep=True)` (3.12) : copie modifiée (préférable à muter un objet partagé). `frombuf`, `fromtarfile`, `tobuf(format, encoding, errors)` : bas niveau.

```python
info = tarfile.TarInfo("a.txt")
clean = info.replace(uid=0, gid=0, uname="", gname="", mtime=0)    # 3.12+
```

#### `TarFile.close()`, attributs de configuration

- `close()` : écrit les **deux blocs nuls de fin** (mode écriture). Idempotent.
- `errorlevel` : `0` (défaut, erreurs d'extraction → messages de debug, **silencieuses**), `1` (erreurs fatales → `OSError`), `2` (non fatales → `ExtractError`). avec `0`, des échecs d'extraction passent inaperçus : `errorlevel=1` ou `2` pour des scripts rigoureux.
- `dereference` : suivre les liens à l'archivage ; `ignore_zeros` : ignorer les blocs nuls (concaténations de tar).
- `format`, `encoding`, `errors`, `pax_headers`, `tarinfo` (classe de `TarInfo` utilisée), `fileobject`, `debug`.

#### `tarfile.is_tarfile(name)`

`True` si lisible par `tarfile.open('r:*')` (déduit par tentative d'ouverture) ; **ne valide pas** la sécurité.

#### Mode flux (`'r|gz'`, `'w|xz'`…)

Pour les **sources non seekables** (sortie de `curl`, socket, `sys.stdin.buffer`) :

```python
import sys, tarfile

with tarfile.open(fileobj=sys.stdin.buffer, mode="r|*") as tar:    # lecture séquentielle
    for member in tar:
        print(member.name, member.size)                           # extractfile utilisable pour le membre courant
```

Restrictions : pas de `getmembers`, pas de retour arrière, un membre doit être traité **avant** de passer au suivant.

#### Extraction contrôlée avec limites

```python
"""safe_untar.py — extraction tar avec filtre 'data' + limites de nombre et de taille."""
from __future__ import annotations

import tarfile
from pathlib import Path

MAX_FILES = 10_000
MAX_TOTAL_BYTES = 1 * 1024**3


def safe_extract_tar(archive_path: Path, destination: Path) -> int:
    if not hasattr(tarfile, "data_filter"):
        raise RuntimeError("Python trop ancien : mettre à jour (filtres d'extraction requis)")
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)

    selected: list[tarfile.TarInfo] = []
    total = 0
    with tarfile.open(archive_path, "r:*", errorlevel=1) as tar:
        for member in tar:                                    # lecture séquentielle des en-têtes
            if len(selected) >= MAX_FILES:
                raise ValueError("trop d'entrées")
            total += max(member.size, 0)
            if total > MAX_TOTAL_BYTES:
                raise ValueError("taille totale déclarée excessive")
            selected.append(member)
        tar.extractall(destination, members=selected, filter="data")
    return len(selected)
```

Limites : `size` des en-têtes est **déclarée** par l'archive ; pour une défense stricte, limiter aussi l'espace disque (quota, dossier dédié) et le temps.

### Exemples pratiques

#### Archive tar.gz reproductible (octet par octet)

```python
import gzip
import tarfile
from pathlib import Path


def normalize(info: tarfile.TarInfo) -> tarfile.TarInfo:
    info.uid = info.gid = 0
    info.uname = info.gname = ""
    info.mtime = 0
    info.mode = 0o755 if info.isdir() or info.mode & 0o111 else 0o644
    return info


def write_reproducible(root: Path, output: Path) -> None:
    root = root.resolve()
    with open(output, "wb") as raw, \
         gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as compressed, \
         tarfile.open(fileobj=compressed, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for path in sorted(root.rglob("*")):
            tar.add(path, arcname=path.relative_to(root).as_posix(), recursive=False, filter=normalize)
```

`GzipFile(mtime=0, filename="")` évite que l'en-tête gzip contienne la date/le nom ; `recursive=False` + tri garantissent l'ordre.

#### Lire un fichier précis dans un `.tar.gz` distant (flux)

```python
import tarfile, urllib.request

with urllib.request.urlopen("https://example.com/data.tar.gz") as response:
    with tarfile.open(fileobj=response, mode="r|gz") as tar:        # flux : pas de seek
        for member in tar:
            if member.name.endswith("manifest.json"):
                print(tar.extractfile(member).read().decode("utf-8"))
                break
```

### Cas d'utilisation réels

Sauvegardes système (permissions et propriétaires conservés), images de conteneurs (couches tar), distribution de sources (`sdist` = tar.gz), échanges Unix, transferts par tube (`ssh host tar c | ...`).

### Spécificités Windows

- Création de **liens symboliques** à l'extraction : `OSError`/privilège (mode développeur) ; certains membres échouent.
- Permissions/propriétaires non appliqués ; caractères interdits et **noms réservés** ; chemins longs ; **casse insensible** (collisions).
- Séparateur d'archive `/` ; `arcname` doit être normalisé (`as_posix()`).
- `uname`/`gname` sans équivalent.

### Spécificités Linux

Pleine fidélité (droits, uid/gid, liens, FIFO, périphériques, attributs PAX) ; extraire en root avec `fully_trusted` est dangereux (propriétaires, setuid, périphériques) ; xattrs/ACL non portés par `tarfile` (utiliser `tar --xattrs --acls`) ; `numeric_owner=True` pour des archives inter-systèmes.

### Sécurité

1. **Toujours** `filter="data"` pour une archive non fiable (3.12+, ou correctifs de sécurité) ; définir `filter=` explicitement.
2. Ne jamais extraire en **root** une archive non fiable.
3. **Bombes** : limiter nombre, taille totale, **profondeur** ; surveiller l'espace disque.
4. **Liens piégés** : lien symbolique vers `/etc` puis fichier écrit « à travers » ; le filtre `data` les rejette.
5. **Fichiers spéciaux** (`/dev/*`, FIFO) : refusés par `data`.
6. **setuid/setgid** : retirés par `tar`/`data`.
7. Dossier de destination **vide et dédié**, sans liens préexistants.
8. `errorlevel` ≥ 1 : ne pas ignorer silencieusement les échecs.
9. Les `uname`/`gname` d'une archive créée localement **fuient** des noms d'utilisateurs : les normaliser en publication.
10. Ne pas utiliser `extractall` sans `filter` sur Python 3.12/3.13 (avertissement, comportement permissif).

### Performance

- Itérer plutôt que `getmembers()` sur de gros tar.
- `.tar.gz`/`.tar.xz` : **flux unique** → meilleure compression globale que ZIP, mais pas d'accès aléatoire rapide.
- `compresslevel`/`preset` adaptés ; `xz` lent mais compact ; `gz` rapide.
- Mode flux pour éviter le stockage intermédiaire.
- `bufsize` plus grand pour gros volumes ; E/S séquentielles privilégiées.

### Alternatives

`zipfile`, `shutil.make_archive`/`unpack_archive`, `py7zr`, outils système `tar`/`bsdtar` via `subprocess` (xattrs/ACL), `libarchive-c` (tiers, multi-formats), `zstandard` (tiers).

### Comparaisons

| Critère | `tarfile` | `zipfile` | `shutil.make_archive` |
|---|---|---|---|
| Contrôle fin | élevé | élevé | faible |
| Sécurité d'extraction intégrée | **filtres** (3.12) | assainissement des noms | délègue (`filter` 3.12) |
| Flux/pipe | **oui** | non | non |
| Métadonnées Unix | **complètes** | partielles | selon format |

### Références officielles

**Références** : https://docs.python.org/3/library/tarfile.html · https://docs.python.org/3/library/tarfile.html#tarfile-extraction-filter

## Module `hashlib` : empreintes et hachage

### Présentation

`hashlib` fournit des **fonctions de hachage cryptographiques** (empreintes de taille fixe) — SHA-2, SHA-3, BLAKE2, SHAKE, MD5, SHA-1 — ainsi que deux **fonctions de dérivation de clé pour mots de passe** : `pbkdf2_hmac` et `scrypt`. Il s'appuie généralement sur **OpenSSL**.

Propriétés d'une bonne fonction de hachage : **déterministe**, **résistante aux préimages**, **résistante aux collisions**, **effet d'avalanche**.

### Objectif

Calculer des empreintes (chaînes, fichiers volumineux) ; vérifier l'intégrité ; dériver des clés/hacher des mots de passe de façon appropriée ; **choisir** l'algorithme selon l'usage (sécurité vs non-sécurité) ; éviter les erreurs cryptographiques classiques.

### Installation

Aucune (stdlib). La disponibilité de certains algorithmes dépend d'OpenSSL (`hashlib.algorithms_available`).

### Importation

```python
import hashlib
import hmac        # comparaison en temps constant, HMAC (Partie 18)
```

### Architecture et fonctionnement

#### Objet de hachage

```mermaid
flowchart LR
    C[hashlib.sha256 ou new] --> O[Objet hash]
    O -->|update bytes| O
    O --> D[digest bytes]
    O --> H[hexdigest str]
```

- On crée l'objet, on appelle `update()` autant de fois que nécessaire (**données = `bytes`**, jamais `str`), puis `digest()`/`hexdigest()`.
- Les appels `update(a); update(b)` équivalent à `update(a + b)`.
- Le GIL est **libéré** pendant le calcul sur de grandes données (> 2047 octets) : le hachage multi-thread est efficace.

#### Algorithmes

| Famille | Noms | Taille (bits) | Statut sécurité |
|---|---|---|---|
| **SHA-2** | `sha224`, `sha256`, `sha384`, `sha512` (+ `sha512_224`, `sha512_256` selon OpenSSL) | 224/256/384/512 | Oui sûrs |
| **SHA-3** | `sha3_224`, `sha3_256`, `sha3_384`, `sha3_512` | 224–512 | Oui sûrs |
| **SHAKE** | `shake_128`, `shake_256` | **variable** (XOF) | Oui (longueur choisie à `digest(length)`) |
| **BLAKE2** | `blake2b` (≤ 512), `blake2s` (≤ 256) | variable | Oui rapides, MAC/sel/personnalisation intégrés |
| **SHA-1** | `sha1` | 160 | Attention **collisions pratiques** (usage non sécurisé seulement) |
| **MD5** | `md5` | 128 | Non **cassé** (collisions triviales) |

#### Exceptions

`ValueError` (algorithme inconnu/indisponible, paramètres invalides, `scrypt` : limite mémoire), `TypeError` (`str` au lieu de `bytes`), `OSError` (lecture fichier).

### API complète et inventaire

| API | Rôle | Depuis |
|---|---|---|
| `hashlib.new(name, data=b'', *, usedforsecurity=True)` | Constructeur générique | `usedforsecurity` : 3.9 |
| `hashlib.md5`, `sha1`, `sha224`, `sha256`, `sha384`, `sha512` | Constructeurs nommés | |
| `hashlib.sha3_224`, `sha3_256`, `sha3_384`, `sha3_512` | SHA-3 | 3.6 |
| `hashlib.shake_128`, `shake_256` | XOF | 3.6 |
| `hashlib.blake2b`, `hashlib.blake2s` | BLAKE2 | 3.6 |
| `hashlib.algorithms_guaranteed` / `algorithms_available` | Ensembles de noms | |
| `hashlib.file_digest(fileobj, digest, /, *, _bufsize=2**18)` | Hache un fichier ouvert (binaire) | **3.11** |
| `hashlib.pbkdf2_hmac(hash_name, password, salt, iterations, dklen=None)` | PBKDF2 | |
| `hashlib.scrypt(password, *, salt, n, r, p, maxmem=0, dklen=64)` | scrypt | 3.6 (OpenSSL ≥ 1.1) |
| Objet hash — méthodes | `update(data)`, `digest()`, `hexdigest()`, `copy()` | |
| Objet hash — attributs | `name`, `digest_size`, `block_size` | |
| SHAKE | `digest(length)`, `hexdigest(length)` (longueur **obligatoire**) | |
| BLAKE2 — constructeur | `blake2b(data=b'', *, digest_size=64, key=b'', salt=b'', person=b'', fanout=1, depth=1, leaf_size=0, node_offset=0, node_depth=0, inner_size=0, last_node=False, usedforsecurity=True)` | |
| BLAKE2 — constantes | `SALT_SIZE`, `PERSON_SIZE`, `MAX_KEY_SIZE`, `MAX_DIGEST_SIZE` (attributs de `blake2b`/`blake2s`) | |

### Explication individuelle de chaque API

#### Constructeurs et objet hash

**Syntaxe.** `hashlib.sha256(data=b'', *, usedforsecurity=True)` ; `hashlib.new("sha256", data=b'')`.

| Membre | Description |
|---|---|
| `update(data)` | Ajoute des `bytes`-like ; `TypeError` si `str` |
| `digest()` | Empreinte en **`bytes`** |
| `hexdigest()` | Empreinte en **`str`** hexadécimale (minuscules) |
| `copy()` | Clone l'état (calculer des empreintes de préfixes communs) |
| `name` | Nom de l'algorithme (`'sha256'`) |
| `digest_size` | Taille de l'empreinte en **octets** |
| `block_size` | Taille de bloc interne (octets) |

```python
import hashlib

message = "abc".encode("utf-8")                       # TOUJOURS encoder : le hachage porte sur des octets
digest = hashlib.sha256(message)
print(digest.hexdigest())    # ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
print(digest.name, digest.digest_size, digest.block_size)    # sha256 32 64

# update incrémental ≡ hachage de la concaténation
h = hashlib.sha256()
h.update(b"a"); h.update(b"bc")
assert h.hexdigest() == digest.hexdigest()

# copy() : préfixe commun
base = hashlib.sha256(b"prefixe-")
one, two = base.copy(), base.copy()
one.update(b"A"); two.update(b"B")
print(one.hexdigest()[:8], two.hexdigest()[:8])
```

**Erreurs fréquentes.** Hacher une `str` (`TypeError: Strings must be encoded before hashing`) ; **encodages différents** donnant des empreintes différentes (toujours UTF-8 explicite) ; comparer deux empreintes avec `==` pour des secrets (utiliser `hmac.compare_digest`) ; oublier que `hexdigest()` est en minuscules lors de comparaisons.

#### `hashlib.new(name, data=b'', *, usedforsecurity=True)`

Construit un hash à partir d'un **nom** (utile quand l'algorithme est configurable). `ValueError: unsupported hash type` si indisponible.

`usedforsecurity=False` (3.9) : déclare un usage **non cryptographique** (somme de contrôle, clé de cache). Sur des systèmes en **mode FIPS**, cela permet d'utiliser MD5 pour des usages non sécuritaires sans erreur.

```python
algorithm = "sha256"
if algorithm not in hashlib.algorithms_available:
    raise SystemExit(f"{algorithm} indisponible")
print(hashlib.new(algorithm, b"donnees").hexdigest())
print(hashlib.md5(b"cle-de-cache", usedforsecurity=False).hexdigest())     # non sécuritaire : OK
```

#### `algorithms_guaranteed` / `algorithms_available`

- `algorithms_guaranteed` : ensemble de noms disponibles sur **toutes** les plateformes (md5, sha1, sha2, sha3, shake, blake2b/s).
- `algorithms_available` : noms accessibles via `new()` sur **cette** installation (inclut des noms OpenSSL, parfois en doublon de casse ; ex. `ripemd160`, `sm3`, selon OpenSSL — non garantis).

```python
print(sorted(hashlib.algorithms_guaranteed))
print(len(hashlib.algorithms_available), "algorithmes disponibles ici")
```

#### SHAKE (`shake_128`, `shake_256`)

Fonctions à **sortie extensible** : la longueur est choisie à l'appel.

```python
import hashlib
xof = hashlib.shake_256(b"entree")
print(xof.hexdigest(16))      # 16 octets → 32 caractères hexadécimaux
print(xof.hexdigest(64))      # 64 octets ; le préfixe est identique entre longueurs
```

`digest()` **sans argument** → `TypeError` (longueur obligatoire). Usage : dérivation de valeurs de longueur arbitraire, identifiants.

#### BLAKE2 : `blake2b`, `blake2s`

| Paramètre | Rôle |
|---|---|
| `digest_size` | Taille de l'empreinte (octets) : blake2b 1–64 (défaut 64) ; blake2s 1–32 (défaut 32) |
| `key` | Clé secrète → **MAC** intégré (blake2b ≤ 64 octets ; blake2s ≤ 32) |
| `salt` | Sel (blake2b ≤ 16 octets ; blake2s ≤ 8) |
| `person` | Personnalisation / séparation de domaines (≤ 16 / ≤ 8 octets) |
| `fanout`, `depth`, `leaf_size`, `node_offset`, `node_depth`, `inner_size`, `last_node` | Mode **arbre** (hachage parallèle ; usage avancé) |

```python
import hashlib

# Empreinte courte
print(hashlib.blake2b(b"donnees", digest_size=16).hexdigest())

# MAC (authentification de message) avec clé : plus simple qu'HMAC
tag = hashlib.blake2b(b"message", key=b"secret-32-octets-aleatoires......", digest_size=32).hexdigest()

# Séparation de domaines : empreintes différentes pour le même contenu selon le contexte
a = hashlib.blake2b(b"x", person=b"session").hexdigest()
b = hashlib.blake2b(b"x", person=b"cache").hexdigest()
assert a != b
print(hashlib.blake2b.MAX_KEY_SIZE, hashlib.blake2b.SALT_SIZE, hashlib.blake2b.PERSON_SIZE, hashlib.blake2b.MAX_DIGEST_SIZE)
```

`blake2b` est optimisé 64 bits, `blake2s` 8–32 bits. Plus rapide que SHA-2/SHA-3 en logiciel.

#### `hashlib.file_digest(fileobj, digest, /, *, _bufsize=2**18)` (3.11)

- `fileobj` : fichier ouvert en **binaire** (`'rb'`) ; `digest` : nom d'algorithme (`str`) ou constructeur (`hashlib.sha256`) ou callable retournant un objet hash.
- Lit par blocs, optimisé (`readinto`, libération du GIL).
- Retourne l'objet hash.

```python
import hashlib

with open("image.iso", "rb") as handle:
    print(hashlib.file_digest(handle, "sha256").hexdigest())
```

**Avant 3.11** :

```python
def file_hash(path: str, algorithm: str = "sha256", chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.new(algorithm)
    with open(path, "rb") as handle:
        while block := handle.read(chunk_size):
            digest.update(block)
    return digest.hexdigest()
```

#### `hashlib.pbkdf2_hmac(hash_name, password, salt, iterations, dklen=None)`

| Paramètre | Type | Rôle |
|---|---|---|
| `hash_name` | `str` | Algorithme (`"sha256"`, `"sha512"`) |
| `password` | `bytes` | Mot de passe **encodé** |
| `salt` | `bytes` | Sel **aléatoire unique** (≥ 16 octets, `os.urandom`/`secrets`) |
| `iterations` | `int` | Nombre d'itérations (coût) |
| `dklen` | `int | None` | Longueur de la clé dérivée (défaut : taille du hash) |

Retourne la clé dérivée (`bytes`). Itérations : suivre les recommandations en vigueur (par exemple **OWASP** : de l'ordre de **600 000** pour PBKDF2-HMAC-SHA256 et 210 000 pour SHA-512 — chiffres à **réévaluer régulièrement**).

```python
import hashlib
import hmac
import os


def hash_password(password: str, iterations: int = 600_000) -> str:
    salt = os.urandom(16)
    derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return f"pbkdf2_sha256${iterations}${salt.hex()}${derived.hex()}"


def verify_password(password: str, stored: str) -> bool:
    scheme, iterations, salt_hex, hash_hex = stored.split("$")
    if scheme != "pbkdf2_sha256":
        raise ValueError("schéma inconnu")
    candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), int(iterations))
    return hmac.compare_digest(candidate, bytes.fromhex(hash_hex))          # temps constant


stored = hash_password("mot de passe solide")
print(verify_password("mot de passe solide", stored), verify_password("autre", stored))
```

 PBKDF2 n'est **pas résistant aux GPU/ASIC** (peu gourmand en mémoire) : préférer **Argon2id** ou **scrypt**/**bcrypt** (bibliothèques tierces, volet « Cryptographie et sécurité » (à venir)) pour de nouveaux systèmes.

#### `hashlib.scrypt(password, *, salt, n, r, p, maxmem=0, dklen=64)`

| Paramètre | Rôle |
|---|---|
| `password`, `salt` | `bytes` |
| `n` | Coût CPU/mémoire (**puissance de 2**, > 1), ex. `2**14`–`2**17` |
| `r` | Taille de bloc (typiquement 8) |
| `p` | Parallélisation (typiquement 1) |
| `maxmem` | Plafond mémoire en octets (0 = **32 Mio** par défaut ; ≈ `128 * n * r` octets requis) |
| `dklen` | Longueur de sortie (défaut 64) |

```python
import hashlib, os

salt = os.urandom(16)
key = hashlib.scrypt(b"mot de passe", salt=salt, n=2**15, r=8, p=1, maxmem=128 * 1024 * 1024, dklen=32)
print(key.hex())
```

`ValueError: memory limit exceeded` si `maxmem` est insuffisant (ex. `n=2**17, r=8` ≈ 128 Mio → `maxmem` ≥ 256 Mio). `AttributeError` si OpenSSL < 1.1 (fonction absente).

#### Comparaison en temps constant

Ne jamais comparer des empreintes/MAC avec `==` (fuite temporelle) :

```python
import hmac
assert hmac.compare_digest(b"abc", b"abc")           # bytes ou str ASCII ; temps constant
```

#### HMAC (rappel — détaillé en volet « Cryptographie et sécurité »)

`H(clé || message)` est **vulnérable** à l'extension de longueur pour SHA-2 : utiliser **HMAC** (`hmac.new(key, msg, "sha256")`) ou BLAKE2 avec `key=`.

```python
import hmac, hashlib
tag = hmac.new(b"cle-secrete", b"message", hashlib.sha256).hexdigest()
```

### Exemples pratiques

#### `hashsum.py` : équivalent de `sha256sum` (calcul et vérification)

```python
#!/usr/bin/env python3
"""hashsum.py — calcule ou vérifie des empreintes de fichiers.

Calcul    : python hashsum.py fichier1 fichier2 [-a sha256]
Vérifier  : python hashsum.py -c sommes.sha256
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import sys
from pathlib import Path


def file_hash(path: Path, algorithm: str, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.new(algorithm)
    with path.open("rb") as handle:
        while block := handle.read(chunk_size):
            digest.update(block)
    return digest.hexdigest()


def compute(paths: list[Path], algorithm: str) -> int:
    status = 0
    for path in paths:
        try:
            print(f"{file_hash(path, algorithm)}  {path}")
        except OSError as exc:
            print(f"{path}: {exc.strerror}", file=sys.stderr)
            status = 1
    return status


def verify(listing: Path, algorithm: str) -> int:
    failures = 0
    for line in listing.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected, _, name = line.partition("  ")
        try:
            actual = file_hash(Path(name), algorithm)
        except OSError as exc:
            print(f"{name}: ERREUR ({exc.strerror})")
            failures += 1
            continue
        ok = hmac.compare_digest(actual, expected.lower())
        print(f"{name}: {'OK' if ok else 'ÉCHEC'}")
        failures += not ok
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*", type=Path)
    parser.add_argument("-a", "--algorithm", default="sha256", choices=sorted(hashlib.algorithms_guaranteed - {"shake_128", "shake_256"}))
    parser.add_argument("-c", "--check", type=Path)
    args = parser.parse_args()
    if args.check:
        return verify(args.check, args.algorithm)
    if not args.paths:
        parser.error("aucun fichier fourni")
    return compute(args.paths, args.algorithm)


if __name__ == "__main__":
    raise SystemExit(main())
```

Lancement : `python hashsum.py *.iso > sommes.sha256` puis `python hashsum.py -c sommes.sha256`. Format compatible avec `sha256sum -c` (deux espaces).

#### Détection de doublons (taille → préfixe → empreinte complète)

```python
import hashlib
import os
from collections import defaultdict
from pathlib import Path

def quick_hash(path: Path, size: int = 64 * 1024) -> str:
    with path.open("rb") as handle:
        return hashlib.blake2b(handle.read(size), digest_size=16).hexdigest()

def full_hash(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()      # 3.11+

def find_duplicates(root: Path) -> list[list[Path]]:
    by_size: dict[int, list[Path]] = defaultdict(list)
    for directory, _, names in os.walk(root):
        for name in names:
            path = Path(directory, name)
            if path.is_symlink():
                continue
            try:
                by_size[path.stat().st_size].append(path)
            except OSError:
                continue
    groups: list[list[Path]] = []
    for size, paths in by_size.items():
        if len(paths) < 2 or size == 0:
            continue
        by_prefix: dict[str, list[Path]] = defaultdict(list)
        for path in paths:
            by_prefix[quick_hash(path)].append(path)
        for candidates in by_prefix.values():
            if len(candidates) < 2:
                continue
            by_full: dict[str, list[Path]] = defaultdict(list)
            for path in candidates:
                by_full[full_hash(path)].append(path)
            groups.extend(g for g in by_full.values() if len(g) > 1)
    return groups
```

Stratégie : l'empreinte complète (coûteuse) n'est calculée que pour les candidats très probables.

### Cas d'utilisation réels

Vérification de téléchargements/sauvegardes, déduplication, clés de cache et identifiants de contenu (*content-addressable storage*, Git/Docker), signatures numériques (hachage avant signature), dérivation de clés, jetons dérivés (HMAC), détection de modifications (monitoring d'intégrité).

### Spécificités Windows

Comportement identique ; ouvrir toujours en **binaire** (`'rb'`) (le mode texte altère les fins de ligne → empreintes différentes) ; mode **FIPS** possible (MD5 bloqué sauf `usedforsecurity=False`) ; fichiers verrouillés.

### Spécificités Linux

Dépend d'OpenSSL du système (`algorithms_available` varie) ; mode FIPS sur certaines distributions ; `/dev/urandom` via `os.urandom` pour les sels ; outils équivalents `sha256sum`, `b2sum`, `shasum`.

### Sécurité

1. **MD5 et SHA-1** : collisions pratiques → interdits pour signatures, certificats, intégrité adverse ; tolérés seulement pour des usages **non sécuritaires** (`usedforsecurity=False`).
2. **Mots de passe** : jamais `sha256(mot_de_passe)` (trop rapide) ; utiliser `scrypt`, `pbkdf2_hmac` avec un grand nombre d'itérations, ou mieux **Argon2id/bcrypt** (volet « Cryptographie et sécurité » (à venir)) ; **sel unique par mot de passe**.
3. **Sel/poivre** : sel stocké avec l'empreinte ; poivre (secret global) hors base de données.
4. **MAC** : HMAC ou BLAKE2 avec clé ; jamais `H(clé || message)`.
5. **Comparaison** : `hmac.compare_digest` (temps constant).
6. **Intégrité de téléchargements** : l'empreinte doit venir d'un **canal distinct et authentifié** (sinon l'attaquant remplace fichier **et** empreinte) ; mieux : signatures.
7. Empreinte d'un fichier ≠ preuve d'**authenticité** ; ajouter une signature (volet « Cryptographie et sécurité » (à venir)).
8. Éviter le hachage **de données à faible entropie** (numéros, e-mails) sans clé : attaque par dictionnaire/*rainbow tables* ; utiliser HMAC avec clé secrète.
9. SHAKE/XOF : ne pas tronquer arbitrairement sans analyser la résistance recherchée.
10. Encodage : normaliser (UTF-8, normalisation Unicode NFC) avant hachage d'identifiants textuels.

### Performance

- BLAKE2 est généralement le plus rapide en logiciel ; SHA-256/512 bénéficient de l'accélération matérielle (instructions SHA) selon CPU/OpenSSL ; SHA-3 plus lent en logiciel.
- Lire par **gros blocs** (≥ 1 Mio) ; `file_digest` (3.11) est optimisé.
- Le GIL est libéré (> 2047 octets) : paralléliser par **threads** pour plusieurs fichiers.
- `copy()` évite de rehacher un préfixe commun.
- KDF (`pbkdf2_hmac`, `scrypt`) : **lents par conception** ; ne pas les exécuter dans une boucle d'événements asynchrone sans `run_in_executor`.

### Alternatives

`hmac` (MAC), `secrets` (jetons), `cryptography` (hazmat : hachage, KDF HKDF/Scrypt/Argon2id), `argon2-cffi`, `bcrypt` (mots de passe), `zlib.crc32` (somme non cryptographique), `xxhash`/`mmh3` (hachage rapide non cryptographique, tiers), `pynacl` (BLAKE2, signatures).

### Comparaisons

| Critère | MD5 | SHA-1 | SHA-256 | SHA-3-256 | BLAKE2b |
|---|---|---|---|---|---|
| Taille | 128 | 160 | 256 | 256 | ≤ 512 |
| Sécurité collisions | Non | Non | Oui | Oui | Oui |
| Vitesse (logiciel) | +++ | +++ | ++ | + | +++ |
| Extension de longueur | oui | oui | **oui** | non | non |
| MAC intégré | non | non | non | (KMAC hors stdlib) | **oui (`key`)** |

| Besoin | Choix |
|---|---|
| Intégrité générale | **SHA-256** ou **BLAKE2b** |
| MAC rapide | **BLAKE2b(key=)** ou **HMAC-SHA256** |
| Mot de passe | **Argon2id / scrypt / bcrypt** (PBKDF2 si contrainte FIPS) |
| Clé de cache non sécurisée | `blake2b(digest_size=16)` ou `md5(usedforsecurity=False)` |
| Somme anti-erreur de transmission | CRC-32 (`zlib`) |

### Références officielles

**Références** : https://docs.python.org/3/library/hashlib.html · https://cryptography.io/ · https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

---

# Formats de données, sérialisation et identifiants

Après avoir appris à identifier le type d'un fichier (`mimetypes`, `filetype`, `python-magic`), cette catégorie présente les formats de données texte (`csv`, `json`, `xml.*`), la sérialisation d'objets Python (`pickle`), puis la représentation binaire (`struct`) et les identifiants uniques (`uuid`).

## Identifier le type d'un fichier : `mimetypes`, `filetype`, `python-magic`

> **Note de vérification.** Rédigé à partir de la documentation officielle (`mimetypes`, `csv`) et de la documentation publique des projets `filetype` et `python-magic` telles que je les connais, **sans relecture en ligne pendant la rédaction**. Pour les deux bibliothèques tierces, l'API évolue selon les versions : le module indique comment **inventorier l'API réellement installée** (`dir()`, `help()`) plutôt que de la supposer. Références : https://docs.python.org/3/library/mimetypes.html, https://docs.python.org/3/library/csv.html, https://github.com/h2non/filetype.py, https://github.com/ahupp/python-magic. Points incertains marqués *(à vérifier)*.

> **Choix de structure.** Les trois modules de cette partie répondent à la même question (« de quel type est ce fichier ? ») par trois méthodes différentes (extension, signature en pur Python, libmagic). Ils sont traités **ensemble** avec les rubriques communes ; la rubrique « [Explication individuelle de chaque API](#explication-individuelle-de-chaque-api-mimetypes) » explique chaque API **individuellement**. [`csv`](#module-csv--fichiers-tabulaires) a son propre module.

### Présentation

| Module | Méthode | Dépendances | Fiabilité face à un fichier hostile |
|---|---|---|---|
| `mimetypes` (stdlib) | **Extension** du nom/URL → type MIME | aucune | Non **aucune** (l'extension est un simple libellé) |
| `filetype` (tiers) | **Signature** (octets d'en-tête, *magic numbers*), pur Python | aucune | Attention moyenne (en-tête seulement) |
| `python-magic` (tiers) | **libmagic** (base de signatures de la commande `file`) | bibliothèque C `libmagic` | Attention meilleure couverture, mais surface d'attaque C |

```mermaid
flowchart TD
    F[Fichier ou flux d'octets] --> E{Extension fiable ?}
    E -- oui, confort --> M[mimetypes.guess_type]
    E -- non, contenu à valider --> S{Dépendance C acceptable ?}
    S -- non --> T[filetype.guess]
    S -- oui --> L[magic.from_buffer / from_file]
    T --> V[Comparer au type attendu + valider le format]
    L --> V
    M --> V
```

Règle d'or : **l'extension et le `Content-Type` fournis par un client sont des déclarations non fiables** ; une détection par signature est une **indication**, pas une validation du format.

### Objectif

Deviner le type MIME/extension d'un nom ou d'un contenu ; détecter les **incohérences** (extension ≠ contenu) ; construire un **validateur d'envoi de fichiers** (liste blanche) ; connaître les limites de chaque approche.

### Installation

```bash
# mimetypes : rien (stdlib)
python -m pip install filetype          # pur Python, sans dépendance
python -m pip install python-magic      # wrapper ; nécessite la bibliothèque C libmagic
```

`python-magic` — installation de libmagic :

| OS | Commande |
|---|---|
| Linux Debian/Ubuntu | `sudo apt install libmagic1` |
| Linux Fedora/RHEL | `sudo dnf install file-libs` |
| macOS | `brew install libmagic` |
| Windows | pas de paquet officiel : `python -m pip install python-magic-bin` (embarque une DLL ; paquet communautaire, souvent ancien) ou installer vous-même une DLL libmagic *(à vérifier selon version)* |

> **Conflit de noms PyPI.** Deux paquets exposent un module `magic` : **`python-magic`** (celui de ce module) et **`file-magic`** (liaison fournie avec le projet `file`). Les installer ensemble casse l'un des deux (API différentes). Vérifier : `python -m pip show python-magic file-magic`.

> Retiré de la stdlib : `imghdr` et `sndhdr` (module « morts », PEP 594) ont été **supprimés en 3.13** ; `filetype` ou `python-magic` les remplacent.

### Importation

```python
import mimetypes
import filetype          # pip install filetype
import magic             # pip install python-magic  (pas file-magic)
```

### Architecture et fonctionnement

#### `mimetypes` : tables en mémoire

`mimetypes` maintient quatre tables : `types_map` (extension → type), `suffix_map` (alias d'extensions composées, ex. `.tgz` → `.tar.gz`), `encodings_map` (extension → encodage, ex. `.gz` → `gzip`), `common_types` (types courants **non standard**). Elles sont initialisées **paresseusement** au premier appel (`init()`), qui **lit aussi** des fichiers système : Linux `/etc/mime.types` et variantes Apache ; Windows le **registre** (`HKEY_CLASSES_ROOT`). Conséquence : **les résultats peuvent varier d'une machine à l'autre** pour les extensions peu communes.

Mode **strict** (`strict=True`, défaut) : seuls les types enregistrés à l'IANA ; `strict=False` : ajoute des types courants non officiels.

#### Détection par signature

Les formats binaires commencent par un **nombre magique** :

| Format | Octets d'en-tête (hex) | Type MIME |
|---|---|---|
| PNG | `89 50 4E 47 0D 0A 1A 0A` | `image/png` |
| JPEG | `FF D8 FF` | `image/jpeg` |
| GIF | `47 49 46 38 37 61` / `...39 61` (`GIF87a`/`GIF89a`) | `image/gif` |
| WebP | `RIFF` + 4 octets + `WEBP` | `image/webp` |
| PDF | `25 50 44 46 2D` (`%PDF-`) | `application/pdf` |
| ZIP (et DOCX, XLSX, JAR, APK, EPUB…) | `50 4B 03 04` | `application/zip` |
| gzip | `1F 8B` | `application/gzip` |
| bzip2 | `42 5A 68` (`BZh`) | `application/x-bzip2` |
| xz | `FD 37 7A 58 5A 00` | `application/x-xz` |
| 7-Zip | `37 7A BC AF 27 1C` | `application/x-7z-compressed` |
| RAR | `52 61 72 21 1A 07` | `application/vnd.rar` |
| ELF (Linux) | `7F 45 4C 46` | exécutable ELF |
| PE/MZ (Windows) | `4D 5A` | exécutable Windows |
| SQLite | `"SQLite format 3\0"` | `application/vnd.sqlite3` |

Limites structurelles : **les formats texte** (CSV, JSON, HTML, SVG, scripts) n'ont pas de signature fiable ; les formats **basés sur ZIP** nécessitent d'inspecter le contenu ; un fichier peut être un **polyglotte** (valide dans deux formats : ex. GIF + JavaScript).

#### `python-magic` : fonctionnement

`python-magic` charge `libmagic` via `ctypes` et interroge sa base (fichier `magic.mgc`). Il peut retourner une **description** (`"PNG image data, 100 x 100, 8-bit/color RGBA"`), un **type MIME** (`mime=True`), un **encodage** (`mime_encoding=True`) ou une **extension** (`extension=True`, selon version de libmagic).

#### Exceptions

| Module | Exceptions |
|---|---|
| `mimetypes` | Aucune propre (retourne `None`) ; `OSError` à la lecture de fichiers de types |
| `filetype` | `TypeError` pour un objet non supporté ; retourne `None` si inconnu |
| `python-magic` | `magic.MagicException` (erreur libmagic) ; `ImportError`/`ctypes`-erreur si libmagic absente ; `FileNotFoundError`/`IOError` pour un chemin inexistant |

### API complète et inventaire

#### `mimetypes` (stdlib)

| API | Rôle | Depuis |
|---|---|---|
| `guess_type(url, strict=True)` | `(type, encoding)` d'un nom/URL | `PathLike` : 3.8 |
| `guess_file_type(path, *, strict=True)` | Idem pour un **chemin** de fichier | **3.13** |
| `guess_all_extensions(type, strict=True)` | Toutes les extensions d'un type | |
| `guess_extension(type, strict=True)` | **Une** extension (la préférée) | |
| `init(files=None)` | (Ré)initialise les tables | |
| `read_mime_types(filename)` | Lit un fichier `mime.types` → dict (ou `None`) | |
| `add_type(type, ext, strict=True)` | Ajoute une association | |
| `mimetypes.inited` | `bool` : initialisé ? | |
| `mimetypes.knownfiles` | Liste des fichiers système lus par `init()` | |
| `mimetypes.suffix_map`, `encodings_map`, `types_map`, `common_types` | Tables (dictionnaires) | |
| `MimeTypes(filenames=(), strict=True)` | Classe : base **indépendante** du système | |
| Méthodes de `MimeTypes` | `guess_type`, `guess_file_type` (3.13), `guess_all_extensions`, `guess_extension`, `read(filename, strict=True)`, `readfp(fp, strict=True)`, `read_windows_registry(strict=True)` Windows, `add_type` | |
| Attributs de `MimeTypes` | `suffix_map`, `encodings_map`, `types_map` (**tuple de deux dicts** : strict et non strict), `types_map_inv` | |
| CLI | `python -m mimetypes [-e] [-l] type…` | |

#### `filetype` (tiers) — inventaire à confirmer sur votre version

Fonctions principales documentées par le projet :

| API | Rôle |
|---|---|
| `filetype.guess(obj)` | Retourne un objet `Type` (attributs `.mime`, `.extension`) ou `None` |
| `filetype.guess_mime(obj)` / `guess_extension(obj)` | Raccourcis (`str` ou `None`) |
| `filetype.is_image(obj)`, `is_video`, `is_audio`, `is_archive`, `is_document`, `is_font` (et `is_application` selon version) | Tests par catégorie |
| `filetype.is_extension(obj, ext)`, `filetype.is_mime(obj, mime)` | Tests précis |
| `filetype.get_type(mime=None, ext=None)` | Retrouve un type enregistré |
| `filetype.match(obj, matchers=None)` / `image_match`, `video_match`, `audio_match`, `archive_match`, `document_match`, `font_match` | Recherche dans une catégorie |
| `filetype.add_type(instance)` | Enregistre un type personnalisé (sous-classe de `filetype.Type`) |
| `filetype.types` | Liste des types enregistrés |
| `filetype.Type` | Classe de base : `MIME`, `EXTENSION`, `match(buf)`, `is_extension`, `is_mime` |

Objets acceptés : chemin (`str`), `bytes`, `bytearray`, objet de type fichier (lecture binaire), `memoryview` *(selon version)*. Seuls les **premiers octets** (≈ 8 Ko) sont examinés.

> Inventorier votre version : `print(sorted(n for n in dir(filetype) if not n.startswith("_")))`.

#### `python-magic` (tiers) — inventaire à confirmer sur votre version

| API | Rôle |
|---|---|
| `magic.from_file(filename, mime=False)` | Type d'un **fichier** (description ou MIME) |
| `magic.from_buffer(buffer, mime=False)` | Type d'un **contenu** (`bytes`) |
| `magic.from_descriptor(fd, mime=False)` | Type d'un descripteur ouvert (versions récentes) |
| `magic.Magic(mime=False, magic_file=None, mime_encoding=False, keep_going=False, uncompress=False, raw=False, extension=False)` | Objet réutilisable ; méthodes `from_file`, `from_buffer`, `from_descriptor` |
| `magic.version()` | Version de libmagic |
| `magic.MagicException` | Exception |
| `magic.detect_from_filename`, `detect_from_fobj`, `detect_from_content` | Compatibilité avec l'API de `file-magic` → tuple nommé `(mime_type, encoding, name)` |

> Inventorier : `help(magic.Magic)` et `print(dir(magic))`.

### Explication individuelle de chaque API {#explication-individuelle-de-chaque-api-mimetypes}

#### `mimetypes.guess_type(url, strict=True)`

- **Paramètres.** `url` : nom de fichier, chemin, URL, `PathLike` (3.8), ou URL `data:` ; `strict` : types IANA seulement.
- **Retour.** Tuple `(type, encoding)` ; `type` est `None` si inconnu ; `encoding` est `None` ou `'gzip'`, `'bzip2'`, `'xz'`, `'compress'`, `'br'`.
- La comparaison d'extension essaie la **casse exacte** puis la **minuscule**.

```python
import mimetypes

for name in ("rapport.pdf", "photo.JPG", "archive.tar.gz", "page.html", "script.js", "inconnu.xyz123"):
    print(f"{name:18} -> {mimetypes.guess_type(name)}")
# rapport.pdf        -> ('application/pdf', None)
# photo.JPG          -> ('image/jpeg', None)
# archive.tar.gz     -> ('application/x-tar', 'gzip')     ← type = tar, encodage = gzip
# inconnu.xyz123     -> (None, None)
```

 Certains résultats (`.js`, `.mjs`, `.wav`…) **ont changé entre versions** et **diffèrent selon les fichiers système lus** : ne jamais coder en dur une comparaison sur ces valeurs sans les fixer ([`mimetypes.MimeTypes` — résultats reproductibles](#mimetypesmimetypes--résultats-reproductibles)).

**Erreurs fréquentes.** Croire que `type` décrit le contenu ; oublier l'`encoding` (`.gz`) ; passer un chemin Windows avec `\` (supporté) ; s'attendre à un résultat identique sur tous les OS.

#### `mimetypes.guess_file_type(path, *, strict=True)` (3.13)

Comme `guess_type` mais **pour un chemin local** (n'interprète pas les URL ni `data:`). Depuis 3.13, passer des chemins à `guess_type` est déconseillé *(à vérifier)*.

```python
import mimetypes
if hasattr(mimetypes, "guess_file_type"):
    print(mimetypes.guess_file_type("C:\\docs\\rapport.docx"))
```

#### `guess_extension(type, strict=True)` et `guess_all_extensions(type, strict=True)`

- `guess_all_extensions` → `list[str]` (avec point), liste vide si inconnu.
- `guess_extension` → première extension (`str`) ou `None`.
- L'**ordre** peut dépendre des fichiers système (ex. `image/jpeg` → `.jpg`, `.jpe`, `.jpeg`) ; selon versions, `guess_extension` retournait une valeur imprévisible : choisir explicitement.

```python
print(mimetypes.guess_all_extensions("image/jpeg"))
print(mimetypes.guess_extension("application/pdf"))        # '.pdf'
print(mimetypes.guess_extension("application/x-inconnu"))  # None
```

#### `mimetypes.add_type(type, ext, strict=True)`

Ajoute une association (**globalement**, dans la base du module). `ext` doit commencer par un point. `strict=True` l'ajoute à la table officielle.

```python
mimetypes.add_type("application/x-monformat", ".mfx")
print(mimetypes.guess_type("donnees.mfx"))
```

#### `mimetypes.init(files=None)` / `read_mime_types(filename)` / `knownfiles` / `inited`

- `init(files)` : (ré)initialise ; si `files` est donné, **seuls** ces fichiers sont lus en plus des tables internes (pas `knownfiles`).
- `read_mime_types(filename)` : dict `{extension: type}` (ou `None` si illisible).
- `knownfiles` : fichiers de types habituels (`/etc/mime.types`, `/etc/httpd/mime.types`, `/etc/apache2/mime.types`, …).
- `inited` : `True` après initialisation.

#### Tables module : `types_map`, `suffix_map`, `encodings_map`, `common_types`

```python
import mimetypes
mimetypes.init()
print(mimetypes.encodings_map)      # {'.gz': 'gzip', '.Z': 'compress', '.bz2': 'bzip2', '.xz': 'xz', ...}
print(mimetypes.suffix_map)         # {'.tgz': '.tar.gz', '.tbz2': '.tar.bz2', ...}
print(mimetypes.types_map[".png"])
print(mimetypes.common_types)       # types usuels non officiels (strict=False)
```

#### `mimetypes.MimeTypes` — résultats **reproductibles**

Une instance **n'utilise pas** les fichiers système ni le registre, sauf si vous les lui donnez : idéal pour un comportement identique sur Windows et Linux.

```python
import mimetypes

database = mimetypes.MimeTypes()                      # tables internes seulement
database.add_type("application/x-monformat", ".mfx")
print(database.guess_type("a.mfx"), database.guess_type("a.json"))
database.read("mes_types.mime")                       # fichier au format mime.types (optionnel)
# database.read_windows_registry()                    # Windows uniquement, si on le souhaite
```

Méthodes : `guess_type`, `guess_file_type` (3.13), `guess_all_extensions`, `guess_extension`, `read(filename, strict=True)`, `readfp(fp, strict=True)` (fichier ouvert), `read_windows_registry(strict=True)` (Windows ; `AttributeError`/inopérant ailleurs), `add_type`. Attributs : `suffix_map`, `encodings_map`, `types_map` (**tuple** `(strict_map, non_strict_map)`), `types_map_inv`.

#### Ligne de commande de `mimetypes`

```bash
python -m mimetypes document.pdf image.png        # type par nom
python -m mimetypes -e application/pdf            # extension pour un type
python -m mimetypes -l ...                        # mode non strict
```

#### `filetype.guess(obj)` et dérivés

- **Retour.** Objet `Type` avec `.mime` (`str`) et `.extension` (`str`, sans point) ; `None` si non reconnu.
- `guess_mime(obj)` / `guess_extension(obj)` : `str | None`.

```python
import filetype

kind = filetype.guess("photo.bin")                    # chemin
if kind is None:
    print("Type non reconnu")
else:
    print(kind.mime, kind.extension)                  # ex. image/png png

with open("photo.bin", "rb") as handle:
    print(filetype.guess_mime(handle))                # objet fichier binaire

header = open("photo.bin", "rb").read(8192)
print(filetype.guess_extension(header))               # octets
```

#### `filetype.is_*`, `is_extension`, `is_mime`, `get_type`

```python
import filetype

path = "photo.bin"
print(filetype.is_image(path), filetype.is_video(path), filetype.is_archive(path),
      filetype.is_audio(path), filetype.is_document(path), filetype.is_font(path))
print(filetype.is_extension(path, "png"), filetype.is_mime(path, "image/png"))
print(filetype.get_type(ext="png").mime)              # retrouve un type enregistré
```

#### Types personnalisés : `filetype.Type` et `add_type`

```python
import filetype
from filetype.types.base import Type          # emplacement du module de base *(à vérifier selon version)*


class MyFormat(Type):
    """Format maison : commence par les octets 'MYFMT'."""
    MIME = "application/x-myformat"
    EXTENSION = "myf"

    def __init__(self):
        super().__init__(mime=MyFormat.MIME, extension=MyFormat.EXTENSION)

    def match(self, buf):
        return len(buf) >= 5 and buf[:5] == b"MYFMT"


filetype.add_type(MyFormat())
print(filetype.guess(b"MYFMT-contenu").mime)
```

#### `magic.from_file`, `magic.from_buffer`, `magic.from_descriptor`

| Paramètre | Rôle |
|---|---|
| `filename` / `buffer` / `fd` | Cible (`str`, `bytes`, entier) |
| `mime` (`bool`, défaut `False`) | `True` → type MIME (`image/png`) au lieu d'une description |

```python
import magic

print(magic.from_file("photo.bin"))                    # 'PNG image data, 64 x 64, 8-bit/color RGBA, non-interlaced'
print(magic.from_file("photo.bin", mime=True))         # 'image/png'

with open("photo.bin", "rb") as handle:
    sample = handle.read(2048)                         # quelques Ko suffisent
print(magic.from_buffer(sample, mime=True))
print(magic.version())                                 # version de libmagic (entier, ex. 545)
```

**Erreurs fréquentes.** `ImportError: failed to find libmagic` (libmagic absente) ; confusion avec `file-magic` (API différente) ; lire **tout** un gros fichier en mémoire pour `from_buffer` (2–8 Ko suffisent généralement, certains formats exigent davantage) ; considérer `text/plain` comme « sûr ».

#### `magic.Magic(...)` — instance réutilisable

| Paramètre | Effet |
|---|---|
| `mime` | Retourne un type MIME |
| `mime_encoding` | Retourne l'**encodage** (`utf-8`, `us-ascii`, `binary`…) |
| `extension` | Extensions suggérées (libmagic ≥ 5.37 environ) *(à vérifier)* |
| `uncompress` | Regarde **à l'intérieur** de fichiers compressés (gzip, bzip2…) |
| `keep_going` | Retourne toutes les correspondances (séparées par `\012- `) |
| `raw` | Pas de traitement des séquences d'échappement dans le texte |
| `magic_file` | Chemin d'une base de signatures personnalisée (`.mgc`) |

```python
import magic

detector_type = magic.Magic(mime=True)
detector_encoding = magic.Magic(mime_encoding=True)
for path in ("rapport.pdf", "notes.txt", "archive.tar.gz"):
    print(path, detector_type.from_file(path), detector_encoding.from_file(path))

peek_inside = magic.Magic(uncompress=True)             # 'ASCII text (gzip compressed ...)'
```

Créer **une** instance et la réutiliser est plus efficace que d'appeler les fonctions de module en boucle ; l'instance est protégée par un verrou interne (utilisable depuis plusieurs threads) *(à vérifier selon version)*.

#### `magic.detect_from_*` (compatibilité `file-magic`)

```python
result = magic.detect_from_content(b"%PDF-1.7\n...")
print(result.mime_type, result.encoding, result.name)
```

*(API de compatibilité : vérifier sa présence avec `hasattr(magic, "detect_from_content")`.)*

### Exemples pratiques

#### Détecteur d'extension trompeuse (extension vs signature)

```python
#!/usr/bin/env python3
"""sniff.py — compare le type d'après l'extension et d'après la signature (pur Python, sans dépendance)."""
from __future__ import annotations

import mimetypes
import sys
from pathlib import Path

# (préfixe, type MIME)
SIGNATURES: list[tuple[bytes, str]] = [
    (b"\x89PNG\r\n\x1a\n", "image/png"),
    (b"\xff\xd8\xff", "image/jpeg"),
    (b"GIF87a", "image/gif"),
    (b"GIF89a", "image/gif"),
    (b"%PDF-", "application/pdf"),
    (b"PK\x03\x04", "application/zip"),
    (b"\x1f\x8b", "application/gzip"),
    (b"BZh", "application/x-bzip2"),
    (b"\xfd7zXZ\x00", "application/x-xz"),
    (b"7z\xbc\xaf\x27\x1c", "application/x-7z-compressed"),
    (b"Rar!\x1a\x07", "application/vnd.rar"),
    (b"\x7fELF", "application/x-executable"),
    (b"SQLite format 3\x00", "application/vnd.sqlite3"),
    (b"MZ", "application/vnd.microsoft.portable-executable"),     # 2 octets seulement : risque de faux positifs
]


def sniff(header: bytes) -> str | None:
    if header[:4] == b"RIFF" and header[8:12] == b"WEBP":
        return "image/webp"
    for prefix, mime in SIGNATURES:
        if header.startswith(prefix):
            return mime
    return None


def main(paths: list[str]) -> int:
    database = mimetypes.MimeTypes()                         # résultats identiques sur tous les OS
    suspicious = 0
    for name in paths:
        path = Path(name)
        try:
            with path.open("rb") as handle:
                header = handle.read(32)
        except OSError as exc:
            print(f"{name}: {exc.strerror}")
            continue
        by_extension = database.guess_type(path.name)[0]
        by_content = sniff(header)
        flag = ""
        if by_content and by_extension and by_content != by_extension:
            flag = "  INCOHÉRENT"
            suspicious += 1
        print(f"{name:30} extension={by_extension!s:28} contenu={by_content!s:28}{flag}")
    return 1 if suspicious else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

Lancement : `python sniff.py *`. Limite : un `.docx` est un ZIP (`application/zip` d'après le contenu) : **incohérence attendue**, pas une alerte réelle.

#### Validateur d'envoi de fichiers (liste blanche)

```python
from __future__ import annotations

from pathlib import PurePath

# type MIME autorisé -> extensions autorisées
ALLOWED: dict[str, set[str]] = {
    "image/png": {".png"},
    "image/jpeg": {".jpg", ".jpeg"},
    "application/pdf": {".pdf"},
}
MAX_SIZE = 5 * 1024 * 1024


class UploadRejected(ValueError):
    pass


def validate_upload(filename: str, data: bytes, detect) -> str:
    """`detect(header_bytes) -> mime | None` : sniff() ci-dessus, filetype ou python-magic."""
    if len(data) > MAX_SIZE:
        raise UploadRejected("fichier trop volumineux")
    extension = PurePath(filename).suffix.lower()
    detected = detect(data[:2048])
    if detected not in ALLOWED:
        raise UploadRejected(f"type refusé : {detected!r}")
    if extension not in ALLOWED[detected]:
        raise UploadRejected(f"extension {extension!r} incohérente avec {detected}")
    return detected                      # à stocker sous un NOM ALÉATOIRE généré par le serveur (jamais `filename`)

# détecteurs interchangeables :
#   detect = sniff
#   detect = filetype.guess_mime
#   detect = magic.Magic(mime=True).from_buffer
```

Ce garde-fou **ne suffit pas** : voir la rubrique [Sécurité](#securite-mimetypes) (reconversion des images, antivirus, stockage hors racine Web).

#### Choisir le bon en-tête `Content-Type` à servir

```python
import mimetypes
from pathlib import Path

def content_type_for(path: Path) -> str:
    mime, encoding = mimetypes.MimeTypes().guess_type(path.name)
    return mime or "application/octet-stream"          # défaut sûr pour un téléchargement
```

### Cas d'utilisation réels

Serveurs Web (en-têtes `Content-Type`), gestionnaires de fichiers (icônes), validation d'envois, tri de fichiers téléchargés, analyse forensique légère, outils de sauvegarde (exclusion de types), pipelines de données (aiguillage par format).

### Spécificités Windows

- `mimetypes` lit le **registre** : les types dépendent des logiciels installés ; utiliser `MimeTypes()` pour de la reproductibilité.
- `python-magic` : libmagic absente par défaut → `python-magic-bin` ou DLL manuelle ; vérifier la fiabilité de la version embarquée.
- `filetype` : fonctionne sans configuration.
- Noms de fichiers insensibles à la casse ; extensions trompeuses fréquentes (`.exe` caché derrière « document.pdf.exe », extensions masquées par l'Explorateur).

### Spécificités Linux

- `mimetypes` lit `/etc/mime.types` (selon le paquet `mime-support`/`media-types`) ; résultats variables entre distributions.
- libmagic : `file` en ligne de commande est le meilleur outil de comparaison (`file --mime-type fichier`).
- Les types dépendent de la **version de libmagic** (base `magic.mgc`) : tester sur la version de production.
- Fichiers sans extension courants : la détection par contenu est donc indispensable.

### Sécurité {#securite-mimetypes}

1. **Ne jamais se fier** à l'extension ni au `Content-Type` envoyé par le client.
2. **Liste blanche** de types autorisés (et non liste noire).
3. La signature atteste d'un **en-tête**, pas d'un fichier sain : un **polyglotte** (image valide + code) passe. **Reconvertir** les images (ré-encodage avec une bibliothèque d'image) supprime les charges cachées.
4. Formats actifs (**SVG, HTML, XML, PDF avec JavaScript, Office avec macros**) : risque de XSS/exécution même avec un type « inoffensif » ; servir avec `Content-Disposition: attachment`, `X-Content-Type-Options: nosniff`, et un domaine séparé.
5. Formats **ZIP-based** : ouvrir (`zipfile`) pour distinguer DOCX/XLSX/JAR/APK et appliquer les protections anti-bombes (le modules [`zipfile`](#module-zipfile--archives-zip) et [`tarfile`](#module-tarfile--archives-tar)).
6. **Libmagic = analyse de contenu hostile en C** : historique de vulnérabilités ; isoler (conteneur/processus dédié, droits minimaux), limiter la taille/temps, mettre à jour.
7. Stockage : **nom aléatoire** côté serveur, **hors** de la racine Web, droits restreints ; ne pas exécuter ; analyser avec un antivirus.
8. **Double extension** (`image.png.exe`), caractères Unicode de contrôle (inversion droite-gauche) : normaliser/valider le nom.
9. Limiter la taille **avant** lecture complète ; ne lire que l'en-tête pour la détection.
10. Défaut sûr pour un type inconnu : `application/octet-stream` + téléchargement forcé.

### Performance

- `mimetypes` : recherche dans un dictionnaire (quasi instantanée) ; première utilisation : `init()` lit des fichiers (léger coût).
- `filetype` : lit au plus ≈ 8 Ko ; pur Python → rapide pour des fichiers isolés, moins pour des millions.
- `python-magic` : réutiliser **une** instance `Magic` ; appels C rapides ; `from_buffer` sur 2–8 Ko évite des lectures disque ; `from_file` ouvre le fichier à chaque appel.
- Pour du traitement massif : multiprocessing (une instance par processus).

### Alternatives

Commande `file --mime-type` (via `subprocess`), `puremagic` (pur Python), `python-magika` (Google, détection par apprentissage automatique ; tiers *(à vérifier)*), `imghdr`/`sndhdr` (supprimés en 3.13), bibliothèques de format (`Pillow.Image.open(...).format`, `pypdf`) pour **valider réellement** le format, `chardet`/`charset-normalizer` (détection d'encodage de texte).

### Comparaisons

| Critère | `mimetypes` | `filetype` | `python-magic` |
|---|---|---|---|
| Base de décision | Extension | Signatures codées | Base libmagic (milliers de règles) |
| Dépendance native | non | non | **oui (libmagic)** |
| Fonctionne sur un nom seul | **oui** | non (contenu requis) | non (contenu requis) |
| Détecte du texte (JSON, CSV…) | par extension | non | **oui (heuristiques)** |
| Reproductibilité inter-OS | moyenne (registre/fichiers) | **élevée** | moyenne (version libmagic) |
| Description détaillée | non | non | **oui** |
| Surface d'attaque | nulle | faible | **plus large** |

| Besoin | Choix |
|---|---|
| En-tête `Content-Type` d'un fichier statique | `mimetypes` (`MimeTypes()`) |
| Validation d'images/archives sans dépendance C | `filetype` |
| Classification large (texte, formats exotiques) | `python-magic` |
| Garantir qu'une image est valide | **la bibliothèque du format** (Pillow…) |

### Références officielles

**Références** : https://docs.python.org/3/library/mimetypes.html · https://github.com/h2non/filetype.py · https://github.com/ahupp/python-magic

## Module `csv` : fichiers tabulaires

### Présentation

`csv` lit et écrit des données **tabulaires délimitées** (valeurs séparées par un caractère, souvent la virgule). Il implémente le « dialecte » courant de **Microsoft Excel** et permet de décrire d'autres variantes. Il gère les **champs entre guillemets**, les **guillemets échappés** et les **sauts de ligne dans un champ**.

Il ne fait **aucune interprétation de type** : tout est lu en **`str`** (sauf options particulières).

### Objectif

Lire/écrire des CSV robustes (encodage, fins de ligne, dialectes) ; utiliser `reader`/`writer` et `DictReader`/`DictWriter` ; détecter un format avec `Sniffer` ; **éviter les erreurs** (`newline=''`, BOM Excel, injection de formules).

### Installation

Aucune (stdlib).

### Importation

```python
import csv
from csv import DictReader, DictWriter
```

### Architecture et fonctionnement

#### Règle d'or : ouvrir les fichiers avec `newline=''`

Les objets `reader`/`writer` gèrent eux-mêmes les fins de ligne (y compris à l'intérieur de champs entre guillemets). Sans `newline=''`, le mode texte de Python **traduit** les fins de ligne : lignes vides parasites sous Windows (`\r\r\n`), champs multilignes altérés.

```python
open("fichier.csv", newline="", encoding="utf-8")          # lecture ET écriture
```

#### Dialectes et paramètres de formatage

| Paramètre | Défaut (`excel`) | Rôle |
|---|---|---|
| `delimiter` | `','` | Séparateur de champs (1 caractère) |
| `quotechar` | `'"'` | Caractère de citation |
| `doublequote` | `True` | `""` représente un guillemet dans un champ cité |
| `escapechar` | `None` | Caractère d'échappement (si `doublequote=False` ou `QUOTE_NONE`) |
| `skipinitialspace` | `False` | Ignore les espaces suivant le séparateur |
| `lineterminator` | `'\r\n'` | Fin de ligne **à l'écriture** (la lecture reconnaît `\r`, `\n`, `\r\n`) |
| `quoting` | `QUOTE_MINIMAL` | Politique de citation ([Constantes de citation](#constantes-de-citation)) |
| `strict` | `False` | `True` : lève `csv.Error` sur une entrée mal formée |

Dialectes enregistrés : **`'excel'`** (défaut), **`'excel-tab'`** (tabulation), **`'unix'`** (tout cité, fin de ligne `\n`).

#### Constantes de citation

| Constante | Comportement à l'**écriture** | À la **lecture** |
|---|---|---|
| `QUOTE_MINIMAL` | Cite seulement si nécessaire | — |
| `QUOTE_ALL` | Cite **tous** les champs | — |
| `QUOTE_NONNUMERIC` | Cite tout sauf les nombres | Convertit les champs **non cités** en `float` |
| `QUOTE_NONE` | Ne cite jamais (nécessite `escapechar`) | Pas de traitement spécial des guillemets |
| `QUOTE_STRINGS` (3.12) | Cite les chaînes ; `None` écrit sans guillemets | Champs non cités → `None` si vides *(à vérifier)* |
| `QUOTE_NOTNULL` (3.12) | Cite tout sauf `None` | Champs vides non cités → `None` *(à vérifier)* |

#### Exceptions

`csv.Error` (erreur de format : mauvais dialecte, `strict`, champ trop grand, `Could not determine delimiter` du `Sniffer`…). `UnicodeDecodeError`/`UnicodeEncodeError` (encodage du fichier). `ValueError` (`DictWriter` : clé absente de `fieldnames` avec `extrasaction='raise'`). `TypeError` (objet non itérable/mauvais type).

### API complète et inventaire

| API | Signature | Rôle |
|---|---|---|
| `csv.reader` | `reader(csvfile, dialect='excel', **fmtparams)` | Itérateur de **listes** de `str` |
| `csv.writer` | `writer(csvfile, dialect='excel', **fmtparams)` | Écrit des lignes |
| `csv.DictReader` | `DictReader(f, fieldnames=None, restkey=None, restval=None, dialect='excel', *args, **kwds)` | Lignes en **dictionnaires** |
| `csv.DictWriter` | `DictWriter(f, fieldnames, restval='', extrasaction='raise', dialect='excel', *args, **kwds)` | Écrit des dictionnaires |
| `csv.Sniffer` | `Sniffer()` ; `sniff(sample, delimiters=None)`, `has_header(sample)` | Détection de format |
| `csv.register_dialect` | `(name[, dialect[, **fmtparams]])` | Enregistre un dialecte |
| `csv.unregister_dialect` | `(name)` | Supprime |
| `csv.get_dialect` | `(name)` | Retourne un dialecte |
| `csv.list_dialects` | `()` | Noms enregistrés |
| `csv.field_size_limit` | `([new_limit])` | Taille maximale d'un champ (défaut **131 072**) |
| Classes de dialecte | `csv.Dialect`, `csv.excel`, `csv.excel_tab`, `csv.unix_dialect` | |
| Constantes | `QUOTE_MINIMAL`, `QUOTE_ALL`, `QUOTE_NONNUMERIC`, `QUOTE_NONE`, `QUOTE_STRINGS` (3.12), `QUOTE_NOTNULL` (3.12) | |
| Exception | `csv.Error` | |
| Objets `reader` | attributs `dialect`, `line_num` ; itération | |
| Objets `writer` | méthodes `writerow(row)`, `writerows(rows)` ; attribut `dialect` | |
| `DictReader` | attribut `fieldnames` (propriété), `line_num` | |
| `DictWriter` | méthodes `writeheader()`, `writerow(rowdict)`, `writerows(rowdicts)` | |

### Explication individuelle de chaque API

#### `csv.reader(csvfile, dialect='excel', **fmtparams)`

- **`csvfile`** : tout objet **itérable** produisant des `str` (fichier texte, liste de lignes, `io.StringIO`).
- **Retour.** Objet `reader` : chaque itération donne une **`list[str]`**. Attributs : `dialect`, `line_num` (nombre de **lignes physiques** lues — ≠ numéro d'enregistrement si des champs contiennent des sauts de ligne).
- **Exceptions.** `csv.Error`, `UnicodeDecodeError`.

```python
import csv

with open("clients.csv", newline="", encoding="utf-8") as handle:
    reader = csv.reader(handle)                        # dialecte excel : ','
    header = next(reader)                              # première ligne : en-têtes
    for row in reader:
        print(reader.line_num, dict(zip(header, row)))
```

Variantes :

```python
csv.reader(handle, delimiter=";")                      # Excel en locale française
csv.reader(handle, delimiter="\t")                     # TSV  (ou dialect="excel-tab")
csv.reader(handle, delimiter="|", quotechar="'")
csv.reader(handle, skipinitialspace=True)              # "a, b, c" → ['a', 'b', 'c']
csv.reader(["a,b", '"x,y",z'])                         # liste de chaînes : OK
```

**Erreurs fréquentes.** `newline=''` oublié ; mauvais `delimiter` (une seule colonne obtenue) ; **BOM** (`'\ufeffid'` dans le premier en-tête) → `encoding="utf-8-sig"` ; croire que les nombres sont convertis (tout est `str`) ; lire en `"rb"` (`_csv.Error: iterator should return strings, not bytes`).

#### `csv.writer(csvfile, dialect='excel', **fmtparams)`

- **`csvfile`** : objet avec méthode `write()` (fichier texte ouvert avec `newline=''`).
- **`writerow(row)`** : `row` = itérable ; les valeurs sont converties : `None` → `''`, `float` via `repr`, autres via `str()`.
- **`writerows(rows)`** : itérable de lignes.
- La fin de ligne par défaut est **`\r\n`** (RFC 4180) ; `lineterminator="\n"` pour du style Unix.

```python
import csv

rows = [
    ["id", "nom", "note"],
    [1, "Ada Lovelace", 19.5],
    [2, 'Alan "Enigma" Turing', None],                 # guillemets doublés automatiquement
    [3, "Dupont, Jean", 12],                           # virgule → champ cité
    [4, "ligne1\nligne2", 15],                         # saut de ligne dans un champ → cité
]
with open("sortie.csv", "w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle)
    writer.writerows(rows)
```

Contenu produit (extrait) : `2,"Alan ""Enigma"" Turing",` puis `3,"Dupont, Jean",12`.

**Pour Excel** (reconnaître l'UTF-8 sans configuration) : `encoding="utf-8-sig"` (écrit un BOM).

**Erreurs fréquentes.** Oublier `newline=''` (Windows : lignes vides) ; écrire en `"wb"` ; supposer que `None` et `''` sont distinguables à la relecture ; compter sur `str(float)` pour la précision.

#### `csv.DictReader(f, fieldnames=None, restkey=None, restval=None, dialect='excel', *args, **kwds)`

| Paramètre | Rôle |
|---|---|
| `fieldnames` | Noms de colonnes ; si `None` : **première ligne** du fichier |
| `restkey` | Clé sous laquelle placer les **champs excédentaires** (liste) ; défaut `None` (la clé est littéralement `None`) |
| `restval` | Valeur des champs **manquants** (défaut `None`) |

- Retourne un **dictionnaire ordonné** par ligne (type `dict` depuis 3.8 ; `OrderedDict` en 3.6–3.7 ; `list`-like avant).
- Les **lignes entièrement vides** sont ignorées.
- Attribut `fieldnames` (lit l'en-tête à la demande), `line_num`.
- En-têtes **dupliqués** : la dernière colonne écrase les précédentes (utiliser `reader` dans ce cas).

```python
import csv

with open("clients.csv", newline="", encoding="utf-8-sig") as handle:
    reader = csv.DictReader(handle, delimiter=";")
    print(reader.fieldnames)
    for record in reader:
        note = float(record["note"]) if record["note"] else None       # conversion explicite
        print(record["nom"], note)
        if None in record:                                              # colonnes en trop (restkey=None)
            print("champs excédentaires :", record[None])
```

#### `csv.DictWriter(f, fieldnames, restval='', extrasaction='raise', dialect='excel', *args, **kwds)`

| Paramètre | Rôle |
|---|---|
| `fieldnames` | **Obligatoire** : séquence **ordonnée** des colonnes |
| `restval` | Valeur écrite pour une clé absente du dictionnaire |
| `extrasaction` | `'raise'` (défaut) : `ValueError` si le dictionnaire contient des clés inconnues ; `'ignore'` : les ignore |

Méthodes : `writeheader()` (écrit les noms de colonnes ; **à appeler explicitement**), `writerow(rowdict)`, `writerows(rowdicts)`.

```python
import csv

people = [
    {"id": 1, "nom": "Ada", "ville": "Londres"},
    {"id": 2, "nom": "Alan"},                                     # 'ville' manquante → restval
    {"id": 3, "nom": "Grace", "ville": "New York", "extra": 1},   # clé inconnue
]
with open("people.csv", "w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=["id", "nom", "ville"], restval="", extrasaction="ignore")
    writer.writeheader()
    writer.writerows(people)
```

#### `csv.Sniffer`

- `sniff(sample, delimiters=None)` : analyse un **échantillon** (`str`) et retourne une **classe de dialecte** ; `delimiters` limite les candidats. `csv.Error("Could not determine delimiter")` en cas d'échec.
- `has_header(sample)` : **heuristique** (compare le type des colonnes) → `bool` ; peut se tromper (notamment si tout est texte).

```python
import csv

with open("inconnu.csv", newline="", encoding="utf-8-sig") as handle:
    sample = handle.read(4096)
    handle.seek(0)
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
    except csv.Error:
        dialect = csv.excel                                       # repli
    has_header = csv.Sniffer().has_header(sample)
    rows = list(csv.reader(handle, dialect))
print(repr(dialect.delimiter), has_header, len(rows))
```

 Le Sniffer est une **aide**, pas une garantie : valider le résultat (nombre de colonnes constant).

#### Dialectes : `Dialect`, `excel`, `excel_tab`, `unix_dialect`, `register_dialect`, `unregister_dialect`, `get_dialect`, `list_dialects`

```python
import csv

class SemicolonDialect(csv.Dialect):
    delimiter = ";"
    quotechar = '"'
    doublequote = True
    skipinitialspace = False
    lineterminator = "\n"
    quoting = csv.QUOTE_MINIMAL

csv.register_dialect("fr", SemicolonDialect)                      # ou register_dialect("fr", delimiter=";", lineterminator="\n")
print(csv.list_dialects())                                        # ['excel', 'excel-tab', 'unix', 'fr']
print(csv.get_dialect("fr").delimiter)
with open("fr.csv", newline="", encoding="utf-8") as handle:
    data = list(csv.reader(handle, dialect="fr"))
csv.unregister_dialect("fr")
```

Règles : un `Dialect` **valide** ses attributs à l'instanciation (`csv.Error` si incohérent : ex. `delimiter` de plus d'un caractère). `get_dialect` → `Error` si inconnu. Les paramètres nommés (`**fmtparams`) **surchargent** le dialecte.

#### `csv.field_size_limit([new_limit])`

Retourne la limite actuelle (défaut **131 072** caractères) ; avec argument, la **modifie** et retourne l'ancienne. Une valeur trop petite → `csv.Error: field larger than field limit`. Ne pas mettre `sys.maxsize` sans réflexion sur des données non fiables.

```python
import csv
previous = csv.field_size_limit(10 * 1024 * 1024)            # 10 Mo max par champ
```

#### Citation : `QUOTE_*`

```python
import csv, io

buffer = io.StringIO()
csv.writer(buffer, quoting=csv.QUOTE_ALL).writerow(["a", 1, 2.5, None])
print(buffer.getvalue())                                      # "a","1","2.5",""

buffer = io.StringIO()
csv.writer(buffer, quoting=csv.QUOTE_NONNUMERIC).writerow(["a", 1, 2.5])
print(buffer.getvalue())                                      # "a",1,2.5

# Lecture avec conversion automatique en float des champs non cités
for row in csv.reader(['"a",1,2.5'], quoting=csv.QUOTE_NONNUMERIC):
    print(row)                                                # ['a', 1.0, 2.5]

buffer = io.StringIO()
csv.writer(buffer, quoting=csv.QUOTE_NONE, escapechar="\\").writerow(["a,b", "c"])
print(buffer.getvalue())                                      # a\,b,c
```

`QUOTE_NONNUMERIC` en lecture lève `ValueError` si un champ non cité n'est pas numérique.

#### Attributs des objets `reader`/`writer`

`reader.line_num` (lignes physiques lues), `reader.dialect`, `writer.dialect`. `DictReader.line_num`, `DictReader.fieldnames` (**propriété** ; affectable pour imposer les noms).

### Exemples pratiques

#### Lecture **validée** en flux

```python
from __future__ import annotations

import csv
from collections.abc import Iterator
from pathlib import Path

REQUIRED = ["id", "nom", "note"]


class CsvFormatError(ValueError):
    pass


def read_rows(path: Path, delimiter: str = ",") -> Iterator[dict[str, str]]:
    """Itère sur les lignes en vérifiant en-têtes et nombre de colonnes (mémoire constante)."""
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, delimiter=delimiter, strict=True)
        missing = set(REQUIRED) - set(reader.fieldnames or [])
        if missing:
            raise CsvFormatError(f"colonnes manquantes : {sorted(missing)}")
        for record in reader:
            if None in record:
                raise CsvFormatError(f"ligne {reader.line_num} : trop de colonnes")
            if any(value is None for value in record.values()):
                raise CsvFormatError(f"ligne {reader.line_num} : colonnes manquantes")
            yield record


total = 0.0
for row in read_rows(Path("clients.csv")):
    total += float(row["note"] or 0)
print(total)
```

#### Écriture **sûre** pour Excel (anti-injection de formules)

```python
import csv
from collections.abc import Iterable

FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def neutralize(value):
    """Préfixe d'une apostrophe les chaînes que Excel/LibreOffice interpréteraient comme formule."""
    if isinstance(value, str) and value.startswith(FORMULA_PREFIXES):
        return "'" + value
    return value                                                   # nombres : inchangés


def write_safe(path: str, header: list[str], rows: Iterable[Iterable]) -> None:
    with open(path, "w", newline="", encoding="utf-8-sig") as handle:   # BOM : Excel reconnaît l'UTF-8
        writer = csv.writer(handle, delimiter=";")                      # Excel (locale FR) attend ';'
        writer.writerow(header)
        for row in rows:
            writer.writerow([neutralize(cell) for cell in row])

write_safe("export.csv", ["nom", "commentaire"], [["Ada", "=HYPERLINK(\"http://x\")"], ["Alan", "ok"]])
```

#### Convertir encodage/délimiteur sans tout charger

```python
import csv

def convert(source: str, destination: str, source_encoding: str = "cp1252",
            source_delimiter: str = ";", target_delimiter: str = ",") -> int:
    count = 0
    with open(source, newline="", encoding=source_encoding) as src, \
         open(destination, "w", newline="", encoding="utf-8") as dst:
        reader = csv.reader(src, delimiter=source_delimiter)
        writer = csv.writer(dst, delimiter=target_delimiter, lineterminator="\n")
        for row in reader:
            writer.writerow(row)
            count += 1
    return count
```

#### Grouper et agréger (sans pandas)

```python
import csv
from collections import defaultdict

totals: dict[str, float] = defaultdict(float)
with open("ventes.csv", newline="", encoding="utf-8") as handle:
    for row in csv.DictReader(handle):
        totals[row["region"]] += float(row["montant"])
for region, amount in sorted(totals.items(), key=lambda item: -item[1]):
    print(f"{region:15} {amount:12.2f}")
```

### Cas d'utilisation réels

Import/export Excel, exports de bases de données, journaux d'événements en CSV, jeux de données ouverts, échanges inter-applications, rapports générés, ETL légers, analyse de logs réseau/système (volet « Analyse de données » (à venir)).

### Spécificités Windows

- `newline=''` **indispensable** (sinon lignes vides).
- Excel en locale française attend **`;`** et un encodage reconnu : `utf-8-sig` (UTF-8 + BOM) ou `cp1252`.
- L'encodage par défaut de `open()` est la **page de code locale** (souvent cp1252) : toujours préciser `encoding`.
- Ouvrir un CSV déjà ouvert dans Excel → `PermissionError` (verrou).
- Fin de ligne par défaut `\r\n` : cohérente avec Excel.

### Spécificités Linux

Encodage par défaut UTF-8 (selon la locale) ; fins de ligne `\n` souvent préférées (`lineterminator="\n"`) ; compatibilité avec `cut`, `awk`, `csvkit` ; lire des exports Windows : `encoding="cp1252"` ou `utf-8-sig`.

### Sécurité

1. **Injection CSV / formules** (`=`, `+`, `-`, `@`, tabulation, retour chariot en début de cellule) : exécution de formules dans Excel/LibreOffice (exfiltration, commandes DDE) → neutraliser ([Écriture sûre pour Excel (anti-injection de formules)](#écriture-sûre-pour-excel-anti-injection-de-formules)) ou exporter en format sans formules.
2. **Champs gigantesques** : `field_size_limit` borné ; limiter la taille de fichier et le nombre de lignes.
3. **Bombes** : lire en flux, jamais `list(reader)` sur des entrées non fiables.
4. **Encodage** : décoder explicitement ; `errors="strict"` pour détecter la corruption.
5. **Validation** : ne pas faire confiance aux types, longueurs, valeurs ; contrôler les colonnes obligatoires ; refuser les lignes mal formées (`strict=True`).
6. Ne **jamais** construire du SQL par concaténation avec des valeurs CSV (requêtes paramétrées, volet « Bases de données » (à venir)).
7. Données personnelles : minimiser, chiffrer au repos, journaliser sans contenu sensible.
8. Chemins de fichiers fournis par l'utilisateur : valider (le modules [`os`](#module-os--interagir-avec-le-système-dexploitation) et [`pathlib`](#module-pathlib--manipuler-les-chemins-comme-des-objets)).

### Performance

- `csv` est implémenté en C : lecture/écriture rapides ; privilégier les **itérateurs** (pas de `list()`) ; `writer.writerows` avec un générateur.
- Éviter `DictReader` pour des dizaines de millions de lignes (surcoût de création de dictionnaires) : `reader` + indices.
- Gros fichiers analytiques : **`pandas.read_csv`**, **`polars.scan_csv`** ou **DuckDB** (`read_csv_auto`) sont bien plus efficaces (typage, colonnes, parallélisme) — voir volet « Bases de données » (à venir) et volet « Analyse de données » (à venir).
- Pas de conversion de types gratuite : convertir une fois, au bon endroit.

### Alternatives

`pandas.read_csv`/`to_csv`, `polars`, `duckdb`, `csvkit` (outils CLI), `pyarrow.csv`, JSON Lines (`.jsonl`), Parquet (stockage typé), `openpyxl` (vrais fichiers Excel), `tablib`.

### Comparaisons

| Critère | `reader`/`writer` | `DictReader`/`DictWriter` | `pandas.read_csv` |
|---|---|---|---|
| Structure | listes | dictionnaires | DataFrame typé |
| Mémoire | constante (flux) | constante (flux) | tout en mémoire (sauf `chunksize`) |
| Typage | non | non | **inféré** |
| Vitesse (très gros) | bonne | moyenne | **très bonne** |
| Dépendances | aucune | aucune | pandas |

| Format | Typage | Lisibilité humaine | Taille | Schéma |
|---|---|---|---|---|
| CSV | non | oui | moyenne | non |
| JSON Lines | partiel | oui | plus grande | souple |
| Parquet | **oui** | non | **petite** | **oui** |

### Références officielles

**Références** : https://docs.python.org/3/library/csv.html · https://datatracker.ietf.org/doc/html/rfc4180

## Module `json` : sérialisation JSON

> **Note de vérification.** Rédigé à partir de la documentation officielle telle que je la connais, sans relecture en ligne pendant la rédaction. Références : https://docs.python.org/3/library/json.html et https://docs.python.org/3/library/pickle.html. Points incertains marqués *(à vérifier)*.

### Présentation

`json` encode et décode le format **JSON** (RFC 8259 / ECMA-404) : un format texte, indépendant du langage, pour échanger des données structurées (API Web, configuration, journaux, stockage léger).

Types JSON : **objet** `{}`, **tableau** `[]`, **chaîne**, **nombre**, `true`, `false`, `null`.

Contrairement à `pickle` (module [`pickle`](#module-pickle--sérialisation-dobjets-python)), **décoder du JSON n'exécute jamais de code** : c'est le format à privilégier pour des données **non fiables**.

### Objectif

Sérialiser/désérialiser proprement ; maîtriser `dumps`/`loads`, `dump`/`load` et leurs paramètres ; étendre l'encodage/décodage (types personnalisés, `Decimal`, dates) ; gérer les erreurs ; connaître les pièges (clés, `NaN`, grands entiers, encodage) ; manipuler **JSON Lines** et de gros volumes.

### Installation

Aucune (stdlib).

### Importation

```python
import json
from json import JSONEncoder, JSONDecoder, JSONDecodeError
```

### Architecture et fonctionnement

#### Correspondance Python ⇄ JSON

| Python → JSON | JSON → Python |
|---|---|
| `dict` | objet → `dict` |
| `list`, `tuple` | tableau → `list` |
| `str` | chaîne → `str` |
| `int`, `float` (et sous-classes, `Enum` d'`int`/`float`) | nombre → `int` (sans point/exposant) ou `float` |
| `True` / `False` | `true` / `false` → `True` / `False` |
| `None` | `null` → `None` |

Conséquences : **un `tuple` revient en `list`** ; une clé non-chaîne est **convertie** (voir [Clés d'objets](#clés-dobjets)) ; `set`, `bytes`, `datetime`, `Decimal`, `Path`, objets personnalisés → `TypeError` sauf `default=` ([`default=` et `JSONEncoder` : encoder des types personnalisés](#default-et-jsonencoder--encoder-des-types-personnalisés)).

#### Clés d'objets

JSON n'accepte que des **clés chaînes**. À l'encodage : `int`, `float`, `bool`, `None` sont **convertis** (`1` → `"1"`, `True` → `"true"`, `None` → `"null"`, `1.5` → `"1.5"`) ; toute autre clé → `TypeError` (ou ignorée avec `skipkeys=True`). **À la relecture les clés restent des `str`** : un dict `{1: "a"}` ne fait pas l'aller-retour.

#### Valeurs hors standard acceptées par Python

`NaN`, `Infinity`, `-Infinity` sont **encodés par défaut** (`allow_nan=True`) bien qu'**invalides en JSON strict** ; certains analyseurs (navigateurs, autres langages) les rejettent. `allow_nan=False` → `ValueError`.

#### Encodage

JSON doit être en **UTF-8** (RFC 8259). `loads` accepte `str`, `bytes`, `bytearray` ; pour des octets, l'encodage (UTF-8, UTF-16, UTF-32) est **détecté**. Une `str` commençant par un **BOM** lève `JSONDecodeError` (décoder avec `utf-8-sig`). Avec `ensure_ascii=True` (défaut) la sortie est **purement ASCII** (`"é"` → `"\u00e9"`).

#### Exceptions

| Exception | Cas |
|---|---|
| `json.JSONDecodeError` (sous-classe de `ValueError`) | Texte invalide ; attributs `msg`, `doc`, `pos`, `lineno`, `colno` |
| `TypeError` | Objet non sérialisable ; clé de type invalide |
| `ValueError` | `allow_nan=False` avec NaN/inf ; référence circulaire (`Circular reference detected`) ; entiers énormes (limite de conversion en chaîne, voir 12) |
| `RecursionError` | Imbrication très profonde |
| `UnicodeDecodeError` | Octets non décodables |

### API complète et inventaire

| API | Signature |
|---|---|
| `json.dumps` | `dumps(obj, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw)` → `str` |
| `json.dump` | `dump(obj, fp, *, <mêmes paramètres>)` → écrit dans `fp` (fichier **texte**) |
| `json.loads` | `loads(s, *, cls=None, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, object_pairs_hook=None, **kw)` — `s` : `str`/`bytes`/`bytearray` |
| `json.load` | `load(fp, *, <mêmes paramètres>)` — `fp.read()` doit retourner `str` ou `bytes` |
| `json.JSONEncoder` | `JSONEncoder(*, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, sort_keys=False, indent=None, separators=None, default=None)` ; méthodes `default(o)`, `encode(o)`, `iterencode(o, _one_shot=False)` ; attributs de classe `item_separator`, `key_separator` |
| `json.JSONDecoder` | `JSONDecoder(*, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, strict=True, object_pairs_hook=None)` ; méthodes `decode(s)`, `raw_decode(s)` |
| `json.JSONDecodeError` | Exception (attributs `msg`, `doc`, `pos`, `lineno`, `colno`) |
| CLI | `python -m json.tool` (options : `--sort-keys`, `--indent N`, `--tab`, `--no-indent`, `--compact`, `--no-ensure-ascii`, `--json-lines`) |
| Interne (non documenté) | `json.detect_encoding`, `json.scanner`, `json.encoder`, `json.decoder` : **ne pas utiliser** |

### Explication individuelle de chaque API

#### `json.dumps(obj, ...)` / `json.dump(obj, fp, ...)`

| Paramètre | Type | Défaut | Rôle |
|---|---|---|---|
| `skipkeys` | `bool` | `False` | `True` : ignore les clés de types non supportés (au lieu de `TypeError`) |
| `ensure_ascii` | `bool` | `True` | `False` : conserve les caractères Unicode tels quels |
| `check_circular` | `bool` | `True` | Détecte les références circulaires (`ValueError`) ; `False` → risque de `RecursionError` |
| `allow_nan` | `bool` | `True` | Autorise `NaN`/`Infinity` (hors standard) |
| `cls` | sous-classe de `JSONEncoder` | `None` | Encodeur personnalisé |
| `indent` | `int | str | None` | `None` | Indentation (nombre d'espaces ou chaîne, ex. `"\t"`) ; `None` = une seule ligne ; `0` = sauts de ligne sans indentation |
| `separators` | `(item_sep, key_sep)` | voir ci-dessous | Séparateurs |
| `default` | callable | `None` | Appelée pour les objets non sérialisables ; doit retourner un objet sérialisable ou lever `TypeError` |
| `sort_keys` | `bool` | `False` | Trie les clés (résultat déterministe) ; clés de types non comparables → `TypeError` |

**Séparateurs par défaut** : `(', ', ': ')` sans `indent`, `(',', ': ')` avec `indent`. **Compact** : `separators=(",", ":")`.

**Retour.** `dumps` : `str` ; `dump` : `None`. `dump` exige un fichier **ouvert en mode texte** (`"w"`), sinon `TypeError: a bytes-like object is required`/`write() argument must be str`.

```python
import json

data = {"nom": "Ada Lovelace", "naissance": 1815, "langues": ["fr", "en"], "actif": True, "adresse": None, "note": 19.5}

print(json.dumps(data))                                              # une ligne, ASCII
print(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True))
print(json.dumps(data, separators=(",", ":")))                       # compact (transmission réseau)

with open("ada.json", "w", encoding="utf-8") as handle:
    json.dump(data, handle, ensure_ascii=False, indent=2)
    handle.write("\n")                                               # fin de ligne finale (convention POSIX)
```

**Erreurs fréquentes.** Fichier non ouvert en texte ou **sans `encoding="utf-8"`** (Windows cp1252) ; `ensure_ascii=False` + fichier non UTF-8 ; tuples/clés entières non restitués ; `datetime`/`Decimal`/`set` sans `default` (`TypeError: Object of type datetime is not JSON serializable`) ; `NaN` dans la sortie envoyée à un client strict ; `sort_keys=True` avec clés mixtes (`int` et `str`).

#### `json.loads(s, ...)` / `json.load(fp, ...)`

| Paramètre | Rôle |
|---|---|
| `cls` | Décodeur personnalisé (`JSONDecoder`) |
| `object_hook` | `f(dict) -> objet` appliquée à **chaque objet JSON** décodé (le résultat remplace le dict) |
| `object_pairs_hook` | `f(list_of_pairs) -> objet` : reçoit les paires **dans l'ordre**, **prioritaire** sur `object_hook` ; permet de détecter les doublons |
| `parse_float` | Callable pour les nombres à virgule (`str` → objet) : `decimal.Decimal` pour l'exactitude |
| `parse_int` | Idem pour les entiers |
| `parse_constant` | Appelée pour `-Infinity`, `Infinity`, `NaN` : permet de les refuser (lever une exception) |

**Retour.** L'objet Python. **Exceptions.** `JSONDecodeError`, `TypeError` (type de `s` invalide), `UnicodeDecodeError`.

```python
import json
from decimal import Decimal

text = '{"prix": 19.99, "quantite": 3, "tags": ["a", "b"], "meta": null}'
obj = json.loads(text)
print(obj["prix"], type(obj["quantite"]))                       # 19.99 <class 'int'>

exact = json.loads(text, parse_float=Decimal)                    # 19.99 exact
print(exact["prix"] * 3)                                         # Decimal('59.97')

with open("ada.json", encoding="utf-8") as handle:
    profile = json.load(handle)

with open("avec_bom.json", encoding="utf-8-sig") as handle:      # fichier produit par un éditeur Windows
    config = json.load(handle)
```

**Gestion d'erreurs précise :**

```python
import json

try:
    json.loads('{"a": 1,}')                                      # virgule finale : interdite en JSON
except json.JSONDecodeError as exc:
    print(exc.msg, "| ligne", exc.lineno, "colonne", exc.colno, "| position", exc.pos)
    print(exc.doc[max(0, exc.pos - 10): exc.pos + 10])
```

Erreurs de syntaxe usuelles : guillemets **simples**, virgule finale, commentaires (`//`, `/* */`), clés non citées, `True`/`None` (Python) au lieu de `true`/`null`, `NaN` accepté mais non standard.

#### `object_hook` et `object_pairs_hook`

```python
import json
from types import SimpleNamespace

# 1) Accès par attributs
config = json.loads('{"db": {"host": "localhost", "port": 5432}}', object_hook=lambda d: SimpleNamespace(**d))
print(config.db.port)

# 2) Décodage typé selon une clé marqueur
import datetime
def decode(obj: dict):
    if obj.get("__type__") == "datetime":
        return datetime.datetime.fromisoformat(obj["value"])
    return obj

print(json.loads('{"debut": {"__type__": "datetime", "value": "2025-06-01T12:00:00"}}', object_hook=decode))

# 3) Rejeter les clés dupliquées (le comportement par défaut : la dernière l'emporte, silencieusement)
def reject_duplicates(pairs: list[tuple[str, object]]) -> dict:
    result: dict = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"clé dupliquée : {key!r}")
        result[key] = value
    return result

try:
    json.loads('{"a": 1, "a": 2}', object_pairs_hook=reject_duplicates)
except ValueError as exc:
    print(exc)
```

 Ne jamais utiliser `object_hook` pour **instancier des classes dont le nom est fourni par les données** (équivalent d'une désérialisation dangereuse) : utiliser une **liste blanche** de types.

#### `parse_float`, `parse_int`, `parse_constant`

```python
import json
from decimal import Decimal

def refuse_constants(name: str):
    raise ValueError(f"constante non standard refusée : {name}")

print(json.loads("[1.10, 2]", parse_float=Decimal, parse_int=int))
try:
    json.loads("[NaN]", parse_constant=refuse_constants)
except ValueError as exc:
    print(exc)
```

Points d'attention : les **grands entiers** (> 2⁵³) sont exacts en Python mais **perdent en précision** dans JavaScript ; les flottants sont ré-encodés via `repr` (aller-retour exact pour les `float` Python).

#### `default=` et `JSONEncoder` : encoder des types personnalisés

```python
import dataclasses
import datetime
import decimal
import json
import pathlib
import uuid


class ExtendedEncoder(json.JSONEncoder):
    """Encode datetime, Decimal, UUID, Path, set et dataclass."""

    def default(self, o):
        if isinstance(o, (datetime.datetime, datetime.date, datetime.time)):
            return o.isoformat()
        if isinstance(o, decimal.Decimal):
            return str(o)                                    # préserve l'exactitude (ou float(o) si accepté)
        if isinstance(o, uuid.UUID):
            return str(o)
        if isinstance(o, pathlib.PurePath):
            return o.as_posix()
        if isinstance(o, (set, frozenset)):
            return sorted(o)                                 # ordre déterministe (éléments comparables)
        if dataclasses.is_dataclass(o) and not isinstance(o, type):
            return dataclasses.asdict(o)
        return super().default(o)                            # lève TypeError pour les autres types


@dataclasses.dataclass
class Order:
    id: uuid.UUID
    created: datetime.datetime
    total: decimal.Decimal
    tags: set[str]


order = Order(uuid.uuid4(), datetime.datetime(2025, 6, 1, 12, 0), decimal.Decimal("19.90"), {"b", "a"})
print(json.dumps(order, cls=ExtendedEncoder, indent=2))
print(json.dumps({"p": pathlib.Path("a/b")}, default=lambda o: o.as_posix() if isinstance(o, pathlib.PurePath) else str(o)))
```

**Méthodes de `JSONEncoder`.**
- `default(o)` : appelée **uniquement** pour les types non natifs ; retourne un objet sérialisable.
- `encode(o)` : retourne la `str` JSON complète.
- `iterencode(o, _one_shot=False)` : **générateur** de morceaux de texte (écriture en flux de grosses structures).
- `item_separator`, `key_separator` : attributs de classe (séparateurs par défaut selon `indent`).

```python
encoder = json.JSONEncoder(indent=None, sort_keys=True)
with open("gros.json", "w", encoding="utf-8") as handle:
    for chunk in encoder.iterencode({"liste": list(range(100_000))}):
        handle.write(chunk)                                  # écriture progressive (limite l'allocation d'une grosse chaîne)
```

#### `json.JSONDecoder` : `decode`, `raw_decode`

- `decode(s)` : équivalent de `loads`, refuse tout texte **après** le document (`Extra data`).
- `raw_decode(s)` : décode **le premier document** et retourne `(objet, index_de_fin)` ; ne tolère **pas** d'espaces initiaux ; l'implémentation accepte aussi un paramètre `idx` de départ (hors signature documentée).
- Paramètre `strict=True` : interdit les **caractères de contrôle** (retours à la ligne, tabulations non échappés) dans les chaînes.

```python
import json

decoder = json.JSONDecoder()

def iter_json_documents(text: str):
    """Itère sur des documents JSON concaténés : '{"a":1} [2] "x"'."""
    index = 0
    while True:
        while index < len(text) and text[index].isspace():       # raw_decode n'ignore pas les espaces initiaux
            index += 1
        if index >= len(text):
            return
        document, index = decoder.raw_decode(text, index)
        yield document

print(list(iter_json_documents('{"a": 1} [2, 3]\n"fin"')))
```

#### JSON Lines (un document par ligne)

Format de **flux** pour journaux/exports volumineux : écriture/lecture ligne par ligne, mémoire constante.

```python
import json
from collections.abc import Iterable, Iterator

def write_jsonl(path: str, records: Iterable[dict]) -> int:
    count = 0
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
            count += 1
    return count

def read_jsonl(path: str) -> Iterator[dict]:
    with open(path, encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"ligne {line_number} invalide : {exc.msg}") from exc
```

#### `json.JSONDecodeError`

```python
try:
    json.loads("{'a': 1}")
except json.JSONDecodeError as exc:
    print(isinstance(exc, ValueError))                       # True : un `except ValueError` l'attrape aussi
    print(exc.msg, exc.pos, exc.lineno, exc.colno)           # Expecting property name enclosed in double quotes 1 2 2
```

#### Ligne de commande `python -m json.tool`

```bash
echo '{"b": 1, "a": [1,2]}' | python -m json.tool --sort-keys --indent 2
python -m json.tool entree.json sortie.json              # valider et reformater
python -m json.tool --compact entree.json                # minifier
python -m json.tool --json-lines lignes.jsonl            # traiter chaque ligne comme un document
```

Code de sortie ≠ 0 si le JSON est invalide : utile en CI pour **valider** des fichiers.

### Exemples pratiques

#### Lecture de configuration avec valeurs par défaut et validation

```python
from __future__ import annotations

import json
from pathlib import Path

DEFAULTS = {"host": "127.0.0.1", "port": 8000, "debug": False}


def load_config(path: Path) -> dict:
    try:
        with path.open(encoding="utf-8-sig") as handle:        # tolère un BOM
            user = json.load(handle)
    except FileNotFoundError:
        return dict(DEFAULTS)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"{path}: JSON invalide ligne {exc.lineno}, colonne {exc.colno} : {exc.msg}")
    if not isinstance(user, dict):
        raise SystemExit(f"{path}: un objet JSON est attendu")
    config = {**DEFAULTS, **user}
    if not (isinstance(config["port"], int) and 1 <= config["port"] <= 65535):
        raise SystemExit("port invalide")
    return config
```

#### Écriture atomique d'un fichier JSON

```python
import json
import os
import tempfile
from pathlib import Path


def save_json_atomically(path: Path, data, indent: int = 2) -> None:
    path = path.resolve()
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, prefix=f".{path.name}.",
                                     suffix=".tmp", delete=False) as handle:
        temporary = Path(handle.name)
        json.dump(data, handle, ensure_ascii=False, indent=indent)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    try:
        temporary.replace(path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise
```

#### Lecture **bornée** d'un JSON non fiable

```python
import json
from pathlib import Path

MAX_BYTES = 5 * 1024 * 1024


def load_untrusted_json(path: Path):
    with path.open("rb") as handle:
        raw = handle.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("fichier JSON trop volumineux")
    try:
        return json.loads(raw.decode("utf-8"), parse_constant=lambda name: (_ for _ in ()).throw(ValueError(name)))
    except RecursionError:
        raise ValueError("imbrication excessive") from None
```

(Puis **valider le schéma** : `pydantic`, `jsonschema`.)

#### Comparer deux fichiers JSON indépendamment de la mise en forme

```python
import json

def canonical(text: str) -> str:
    return json.dumps(json.loads(text), sort_keys=True, ensure_ascii=False, separators=(",", ":"))

print(canonical('{"b": 1, "a": 2}') == canonical('{ "a":2,\n "b":1 }'))   # True
```

### Cas d'utilisation réels

API REST (corps de requêtes/réponses), configuration d'applications (`package.json`, `settings.json`), journaux structurés (JSON Lines), échange entre services, stockage de documents légers, exports/imports, caches, messages de files d'attente.

### Spécificités Windows

Toujours préciser `encoding="utf-8"` (ou `utf-8-sig` pour relire un fichier avec BOM) ; l'encodage par défaut de `open()` (cp1252) corrompt les accents ; fins de ligne `\r\n` indifférentes pour JSON (sauf JSON Lines strict : `newline="\n"`) ; fichiers verrouillés par l'éditeur.

### Spécificités Linux

UTF-8 par défaut en général ; privilégier `newline="\n"` pour JSON Lines ; outils compagnons : `jq`, `python -m json.tool` ; locale `C` possible dans les conteneurs → **toujours** fixer l'encodage explicitement.

### Sécurité

1. **JSON n'exécute pas de code** (≠ `pickle`), mais le contenu reste **non fiable** : valider type, taille, bornes, schéma.
2. **Dénis de service** : fichiers énormes, imbrication profonde (`RecursionError`), très longs entiers (limite de conversion entier↔chaîne de Python, `ValueError` au-delà de ~4300 chiffres depuis les versions de sécurité récentes — réglable avec `sys.set_int_max_str_digits`) : **borner la taille** avant de décoder.
3. **Divergences entre analyseurs** (clés dupliquées, grands nombres, `NaN`, Unicode invalide) : utilisées dans des attaques de contournement → `object_pairs_hook` pour refuser les doublons, `parse_constant` pour refuser `NaN`.
4. **Injection dans du HTML** : insérer du JSON dans `<script>` exige d'échapper `<`, `>`, `&`, `U+2028/2029` (ex. `json.dumps(...).replace("<", "\\u003c")`) ; ne jamais utiliser `eval()` pour décoder.
5. **Sérialisation** de secrets : filtrer (mots de passe, jetons) avant `dumps`/journalisation.
6. **`object_hook`** : jamais d'instanciation de classe selon un nom reçu ; liste blanche.
7. **Contrôle de sortie** : `allow_nan=False` pour des clients stricts ; `ensure_ascii=True` pour des transports mal gérés.
8. Fichiers de configuration modifiables par des tiers : droits restrictifs, écriture atomique.

### Performance

- Le module est accéléré en C (`_json`) ; `indent`, `sort_keys`, `default`/`cls` Python et `object_hook` **ralentissent** sensiblement.
- `dumps` + écriture : `json.dump` évite une copie intermédiaire ; `iterencode` pour très gros objets.
- Chargement **intégral en mémoire** : pour des centaines de Mo, préférer **JSON Lines**, `ijson` (analyse en flux, tiers) ou un format binaire (Parquet, MessagePack).
- Bibliothèques plus rapides : **`orjson`**, **`msgspec`**, `ujson` (tiers) — surtout pour `dumps` de grosses structures ; `orjson` gère nativement `datetime`, `dataclass`, `UUID`.
- Éviter les analyses répétées : mettre en cache l'objet décodé.

### Alternatives

`orjson`, `msgspec`, `ujson`, `simplejson`, `ijson` (flux), `json5`/`jsonc` (commentaires), `tomllib`/TOML (configuration), `yaml` (PyYAML : utiliser `safe_load`), `MessagePack`, `CBOR`, `Protocol Buffers`, `pydantic` (`model_dump_json`, `model_validate_json`), `jsonschema` (validation), `pickle` (Python uniquement, **non sûr**).

### Comparaisons

| Critère | `json` | `pickle` | `yaml.safe_load` | `msgpack` |
|---|---|---|---|---|
| Sûr pour données non fiables | **oui** (avec validation) | Non **non** | oui (`safe_load`) | oui |
| Lisible par un humain | oui | non | **oui** | non |
| Interopérable (autres langages) | **oui** | non | oui | oui |
| Types Python riches | non | **oui** | partiel | non |
| Commentaires | non | n/a | **oui** | n/a |
| Vitesse | bonne | très bonne | lente | très bonne |

| Besoin | Choix |
|---|---|
| API et échanges | **JSON** |
| Journaux volumineux | **JSON Lines** |
| Configuration humaine commentée | TOML/YAML |
| Gros volumes analytiques | Parquet |
| Objets Python internes de confiance | pickle (avec précautions) |

### Références officielles

**Références** : https://docs.python.org/3/library/json.html · https://datatracker.ietf.org/doc/html/rfc8259 · https://json-schema.org/

## XML : `xml.etree.ElementTree`, `xml.dom` (minidom), `xml.sax`

> **Note de vérification.** Rédigé à partir de la documentation officielle telle que je la connais, sans relecture en ligne pendant la rédaction. Références : https://docs.python.org/3/library/xml.etree.elementtree.html, `.../xml.dom.minidom.html`, `.../xml.dom.html`, `.../xml.sax.html`, `.../xml.sax.handler.html`, `.../xml.sax.utils.html`, `.../xml.html` (tableau des vulnérabilités). Points incertains marqués *(à vérifier)*.

> **Choix de structure.** Les trois API XML de la bibliothèque standard répondent au même besoin avec trois modèles différents (arbre léger, DOM complet, événements). Elles sont traitées **ensemble** avec les rubriques communes ; la rubrique « [API complète et inventaire](#api-complete-et-inventaire-xml-etree-elementtree) » inventorie l'API **par module** et la rubrique « [Explication individuelle de chaque API](#explication-individuelle-de-chaque-api-xml-etree-elementtree) » explique chaque API **individuellement**.

### Présentation

**XML** (*eXtensible Markup Language*) est un format texte hiérarchique : **éléments**, **attributs**, **texte**, **commentaires**, **instructions de traitement**, **espaces de noms**, **CDATA**, **entités**, **DTD**. Encore omniprésent : flux RSS/Atom, SVG, Office (DOCX/XLSX = ZIP de XML), SOAP, configurations Java/.NET, Maven, Android, cartographie (GPX, KML), échanges administratifs.

| Module | Modèle | Mémoire | Quand l'utiliser |
|---|---|---|---|
| `xml.etree.ElementTree` | **Arbre léger** (éléments Python) | tout le document (sauf `iterparse`) | **Choix par défaut** : simple, rapide |
| `xml.dom.minidom` | **DOM** (W3C, Level 2 partiel) | tout le document, **volumineux** | Compatibilité DOM, manipulation de nœuds fine |
| `xml.dom.pulldom` | Événements + sous-arbres DOM | partiel | Cas rares (extraction de sous-arbres) |
| `xml.sax` | **Événements** (rappels) | **constante** | Très gros fichiers, extraction séquentielle |
| `xml.parsers.expat` | Analyseur bas niveau (Expat) | constante | Base des trois précédents |

```mermaid
flowchart LR
    X[Document XML] --> E[expat : analyseur C]
    E --> ET[ElementTree<br/>arbre léger]
    E --> DOM[minidom<br/>DOM complet]
    E --> SAX[SAX<br/>événements]
    ET -->|iterparse| STREAM[Flux + arbre partiel]
```

> **Avertissement officiel.** Les modules XML de la bibliothèque standard **ne sont pas sûrs face à des données malveillantes** (attaques par expansion d'entités). Pour toute entrée **non fiable** : bibliothèque **`defusedxml`** (tierce) et/ou limites strictes (voir la rubrique [Sécurité](#securite-xml-etree-elementtree)).

### Objectif

Lire/écrire/transformer du XML ; **interroger** par chemin (XPath limité) ; gérer les **espaces de noms** ; traiter de **gros fichiers en flux** ; choisir le bon modèle ; **sécuriser** l'analyse.

### Installation

Stdlib (aucune installation). Tiers utiles :

```bash
python -m pip install defusedxml     # analyse sécurisée (ElementTree, minidom, sax… avec protections)
python -m pip install lxml           # ElementTree complet : XPath 1.0 réel, XSLT, XSD, validation, performances
python -m pip install xmltodict      # conversion XML ⇄ dict
```

> `xml.etree.cElementTree` (version C historique) a été **supprimé en 3.9** : `ElementTree` utilise automatiquement l'accélérateur C.

### Importation

```python
import xml.etree.ElementTree as ET                      # arbre
from xml.dom import minidom                              # DOM
import xml.sax                                           # SAX
import xml.sax.handler
from xml.sax.saxutils import escape, unescape, quoteattr, XMLGenerator
```

### Architecture et fonctionnement

#### Anatomie d'un élément (ElementTree)

```xml
<livre id="1">Texte avant <b>gras</b> texte après (tail)</livre>
```

| Attribut `Element` | Contenu |
|---|---|
| `tag` | `"livre"` (avec espace de noms : `"{uri}livre"`) |
| `attrib` | `{"id": "1"}` (dict) |
| `text` | `"Texte avant "` : texte **avant le premier enfant** |
| `tail` | texte **après la balise fermante** de l'élément, dans le parent : pour `<b>` : `" texte après (tail)"` |
| enfants | `[<b>]` (liste d'éléments) |

 Le modèle `text`/`tail` surprend : pas de nœud « texte » séparé.

#### Espaces de noms

`xmlns="http://www.w3.org/2005/Atom"` rattache les éléments à une **URI**. ElementTree représente les noms **expansés** : `{http://www.w3.org/2005/Atom}entry`. Les préfixes (`a:`) ne sont **pas conservés** : à l'écriture, des préfixes `ns0`, `ns1`… sont générés sauf si vous appelez `ET.register_namespace(prefix, uri)`.

#### Pièges de l'analyse

- Les **commentaires** et instructions de traitement sont **ignorés** par défaut (perdus à l'aller-retour) ; `insert_comments=True` dans `TreeBuilder` les conserve (3.8).
- Les **DOCTYPE** et entités personnalisées ne font pas l'aller-retour.
- Les caractères de contrôle invalides en XML 1.0 ne sont pas validés à l'écriture : sortie potentiellement **mal formée**.
- L'**ordre des attributs** est conservé (insertion) depuis 3.8.
- **Valeur de vérité d'un `Element`** : un élément **sans enfants est faux** ; `if element:` teste « a des enfants », **pas** « existe » (comportement **déprécié en 3.12**). Écrire `if element is not None`.

#### Exceptions {#exceptions-xml-etree-elementtree}

| Exception | Cas |
|---|---|
| `xml.etree.ElementTree.ParseError` (sous-classe de `SyntaxError`) | XML mal formé ; attributs `code`, `position` `(ligne, colonne)` |
| `xml.dom.minidom` / `xml.sax` | `xml.parsers.expat.ExpatError` (minidom) ; `xml.sax.SAXParseException` (SAX) |
| `xml.sax.SAXException`, `SAXNotRecognizedException`, `SAXNotSupportedException`, `SAXReaderNotAvailable` | Erreurs SAX |
| `xml.dom.DOMException` et sous-classes (`IndexSizeErr`, `HierarchyRequestErr`, `NotFoundErr`, `InvalidCharacterErr`, `NamespaceErr`, `NoModificationAllowedErr`, `NotSupportedErr`, `SyntaxErr`, `InuseAttributeErr`, `InvalidStateErr`, `InvalidModificationErr`, `InvalidAccessErr`, `WrongDocumentErr`, `NoDataAllowedErr`, `DomstringSizeErr`, `ValidationErr`) | Erreurs DOM |
| `KeyError`, `AttributeError` | Attribut/élément absent (selon l'API) |
| `UnicodeDecodeError`, `ValueError` | Encodage invalide ; caractères/noms invalides |

### API complète et inventaire {#api-complete-et-inventaire-xml-etree-elementtree}

#### `xml.etree.ElementTree` — niveau module

| API | Rôle | Depuis |
|---|---|---|
| `parse(source, parser=None)` | Fichier/flux → `ElementTree` | |
| `fromstring(text, parser=None)` (= `XML`) | Texte → `Element` racine | |
| `fromstringlist(sequence, parser=None)` | Liste de fragments → `Element` | |
| `XMLID(text, parser=None)` | `(racine, {id: élément})` | |
| `tostring(element, encoding="us-ascii", method="xml", *, xml_declaration=None, default_namespace=None, short_empty_elements=True)` | Sérialise → `bytes` (ou `str` si `encoding="unicode"`) | `xml_declaration`, `default_namespace` : 3.8 |
| `tostringlist(...)` | Idem → liste de morceaux | |
| `dump(elem)` | Écrit sur `sys.stdout` (débogage) | |
| `indent(tree, space="  ", level=0)` | **Indentation en place** (joli affichage) | **3.9** |
| `iterparse(source, events=None, parser=None)` | Analyse **incrémentale** | `close()` : 3.13 *(à vérifier)* |
| `canonicalize(xml_data=None, *, out=None, from_file=None, **options)` | XML canonique C14N 2.0 | 3.8 |
| `register_namespace(prefix, uri)` | Préfixe de sérialisation | |
| `SubElement(parent, tag, attrib={}, **extra)` | Crée et ajoute un enfant | |
| `Element(tag, attrib={}, **extra)` | Crée un élément | |
| `Comment(text=None)`, `ProcessingInstruction(target, text=None)` (= `PI`) | Fabriques de nœuds spéciaux | |
| `QName(text_or_uri, tag=None)` | Nom qualifié (`.text`) | |
| `iselement(element)` | Test de type | |
| `XMLParser(*, target=None, encoding=None)` | Analyseur configurable ; `feed(data)`, `close()` | |
| `XMLPullParser(events=None)` | Analyse **non bloquante** : `feed`, `close`, `read_events()`, `flush()` (3.13) | 3.4 |
| `TreeBuilder(element_factory=None, *, comment_factory=None, pi_factory=None, insert_comments=False, insert_pis=False)` | Construit l'arbre depuis des événements | options : 3.8 |
| `C14NWriterTarget(write, *, with_comments=False, strip_text=False, rewrite_prefixes=False, qname_aware_tags=None, qname_aware_attrs=None, exclude_attrs=None, exclude_tags=None)` | Cible de canonicalisation | 3.8 |
| `ParseError` | Exception | |
| `xml.etree.ElementInclude` | Prise en charge de **XInclude** (`include(elem, loader=None)`) | |

#### `Element`

| Membre | Rôle |
|---|---|
| `tag`, `text`, `tail`, `attrib` | Attributs |
| `append(sub)`, `extend(subs)`, `insert(i, sub)`, `remove(sub)`, `clear()` | Structure |
| `get(key, default=None)`, `set(key, value)`, `keys()`, `items()` | Attributs XML |
| `find(match, namespaces=None)` | Premier enfant/descendant correspondant (ou `None`) |
| `findall(match, namespaces=None)` | Liste de correspondances |
| `findtext(match, default=None, namespaces=None)` | Texte du premier résultat |
| `iterfind(match, namespaces=None)` | Itérateur de correspondances |
| `iter(tag=None)` | Parcours en profondeur de **tous** les descendants (soi-même inclus) |
| `itertext()` | Itère sur tout le texte (`text` et `tail`) du sous-arbre |
| `makeelement(tag, attrib)` | Fabrique un élément (pour sous-classes) |
| Séquence | `len(e)`, `e[i]`, `e[i:j]`, `for child in e`, `del e[i]` |

#### `ElementTree`

`ElementTree(element=None, file=None)` ; `getroot()`, `parse(source, parser=None)`, `iter(tag=None)`, `find`, `findall`, `findtext`, `iterfind`, `write(file_or_filename, encoding=None, xml_declaration=None, default_namespace=None, method="xml", *, short_empty_elements=True)`, `write_c14n(file)`.

#### `xml.dom` et `xml.dom.minidom`

| API | Rôle |
|---|---|
| `minidom.parse(filename_or_file, parser=None, bufsize=None)` | Fichier → `Document` |
| `minidom.parseString(string, parser=None)` | Texte → `Document` |
| `minidom.Document()` | Document vide |
| `minidom.getDOMImplementation(features=None)` | Implémentation DOM |
| `xml.dom.getDOMImplementation(name=None, features=())`, `registerDOMImplementation(name, factory)` | Registre DOM |
| Constantes `xml.dom` | `XML_NAMESPACE`, `XMLNS_NAMESPACE`, `XHTML_NAMESPACE`, `EMPTY_NAMESPACE`, `EMPTY_PREFIX` |
| Constantes de type `xml.dom.Node` | `ELEMENT_NODE`(1), `ATTRIBUTE_NODE`(2), `TEXT_NODE`(3), `CDATA_SECTION_NODE`(4), `ENTITY_REFERENCE_NODE`(5), `ENTITY_NODE`(6), `PROCESSING_INSTRUCTION_NODE`(7), `COMMENT_NODE`(8), `DOCUMENT_NODE`(9), `DOCUMENT_TYPE_NODE`(10), `DOCUMENT_FRAGMENT_NODE`(11), `NOTATION_NODE`(12) |
| `Node` (propriétés) | `nodeType`, `nodeName`, `nodeValue`, `attributes`, `childNodes`, `firstChild`, `lastChild`, `parentNode`, `previousSibling`, `nextSibling`, `ownerDocument`, `namespaceURI`, `prefix`, `localName` |
| `Node` (méthodes) | `hasChildNodes()`, `appendChild`, `insertBefore`, `removeChild`, `replaceChild`, `cloneNode(deep)`, `normalize()`, `isSameNode`, `hasAttributes()`, `unlink()`, `toxml()`, `toprettyxml()`, `writexml()` |
| `Document` | `documentElement`, `createElement`, `createElementNS`, `createTextNode`, `createComment`, `createCDATASection`, `createProcessingInstruction`, `createAttribute`, `getElementsByTagName`, `getElementsByTagNameNS`, `getElementById`, `importNode`, `toxml`, `toprettyxml`, `writexml`, `doctype` |
| `Element` | `tagName`, `getAttribute`, `setAttribute`, `hasAttribute`, `removeAttribute`, `getAttributeNode`, `getAttributeNS`, `setAttributeNS`, `getElementsByTagName` |
| `Text`/`Comment`/`CDATASection` | `data`, `nodeValue` |
| `Attr` | `name`, `value` |

#### `xml.sax`

| API | Rôle |
|---|---|
| `xml.sax.parse(filename_or_stream, handler, error_handler=ErrorHandler())` | Analyse un fichier |
| `xml.sax.parseString(string, handler, error_handler=ErrorHandler())` | Analyse un `bytes`/`str` |
| `xml.sax.make_parser(parser_list=())` | Crée un `XMLReader` |
| `xml.sax.handler.ContentHandler` | Rappels de contenu (voir [`xml.sax` : fonctionnement et `ContentHandler`](#xmlsax--fonctionnement-et-contenthandler)) |
| `xml.sax.handler.ErrorHandler` | `error`, `fatalError`, `warning` |
| `xml.sax.handler.DTDHandler`, `EntityResolver`, `LexicalHandler` | Rappels DTD/entités/lexicaux |
| `xml.sax.handler.feature_*` / `property_*` | Fonctionnalités et propriétés du lecteur |
| `XMLReader` | `parse`, `setContentHandler`, `setErrorHandler`, `setDTDHandler`, `setEntityResolver`, `setFeature`, `getFeature`, `setProperty`, `getProperty`, `setLocale` |
| `IncrementalParser` | `feed(data)`, `close()`, `reset()` |
| `xml.sax.xmlreader.InputSource`, `Locator`, `AttributesImpl` | Source d'entrée ; position ; attributs |
| `xml.sax.saxutils` | `escape`, `unescape`, `quoteattr`, `XMLGenerator`, `XMLFilterBase`, `prepare_input_source` |
| Exceptions | `SAXException`, `SAXParseException`, `SAXNotRecognizedException`, `SAXNotSupportedException`, `SAXReaderNotAvailable` |

### Explication individuelle de chaque API {#explication-individuelle-de-chaque-api-xml-etree-elementtree}

Jeu de données commun des exemples :

```python
LIVRES = """
<bibliotheque>
  <livre id="1" langue="fr">
    <titre>Les Misérables</titre>
    <auteur>Victor Hugo</auteur>
    <prix devise="EUR">12.50</prix>
  </livre>
  <livre id="2" langue="en">
    <titre>Dune</titre>
    <auteur>Frank Herbert</auteur>
    <prix devise="USD">9.99</prix>
  </livre>
</bibliotheque>
"""
```

#### ElementTree : `fromstring`, `parse`, `fromstringlist`, `XMLID`

| API | Paramètres | Retour |
|---|---|---|
| `fromstring(text, parser=None)` | `text` : `str`/`bytes` ; `parser` : `XMLParser` | `Element` (racine) |
| `parse(source, parser=None)` | `source` : nom de fichier ou **objet fichier binaire** | `ElementTree` |
| `fromstringlist(sequence, parser=None)` | liste de fragments (`str`/`bytes`) | `Element` |
| `XMLID(text, parser=None)` | texte | `(Element, dict)` : table des attributs `id` |

```python
import xml.etree.ElementTree as ET

root = ET.fromstring(LIVRES)                      # Element
tree = ET.parse("bibliotheque.xml")               # ElementTree
root = tree.getroot()
print(root.tag, len(root), root[0].tag)           # bibliotheque 2 livre

element, by_id = ET.XMLID('<doc><a id="x">1</a></doc>')
print(by_id["x"].text)
```

**Exceptions.** `ParseError: not well-formed (invalid token): line 3, column 7` (attributs `.position`, `.code`) ; `FileNotFoundError`.

```python
try:
    ET.fromstring("<a><b></a>")
except ET.ParseError as exc:
    print(exc, exc.position)                      # (ligne, colonne)
```

**Erreurs fréquentes.** Chaîne avec **BOM** ou espaces/lignes avant la déclaration `<?xml ?>` (`XML or text declaration not at start of entity`) ; fichier ouvert en **mode texte** avec un mauvais encodage (préférer `parse(chemin)` ou `open(..., "rb")` : l'analyseur lit la déclaration d'encodage) ; confondre `Element` et `ElementTree`.

#### `Element` : attributs `tag`, `text`, `tail`, `attrib` et accès aux enfants

```python
root = ET.fromstring(LIVRES)
for book in root:                                    # itération sur les enfants directs
    print(book.tag, book.attrib, book.get("id"), book.get("absent", "défaut"))
first = root[0]
print([child.tag for child in first])                # ['titre', 'auteur', 'prix']
print(first.find("titre").text)                      # Les Misérables
print(first.find("prix").attrib["devise"])           # EUR
```

- `text`/`tail` peuvent valoir `None` : protéger avec `(e.text or "")`.
- `attrib` est un **dict** modifiable.
- **Indexation** et **tranches** : `root[0]`, `root[-1]`, `root[0:2]` ; `len(root)` = nombre d'enfants.

#### `find`, `findall`, `findtext`, `iterfind`

Syntaxe de chemin **XPath limité** :

| Motif | Signification |
|---|---|
| `tag` | Enfants directs nommés `tag` |
| `*` | Tous les enfants directs |
| `.` | Nœud courant |
| `//` | Tous les descendants (`.//prix`) |
| `..` | Parent (seulement avec `find` sur un arbre complet… utilisable via `.//x/..`) |
| `[@attrib]` | A l'attribut |
| `[@attrib='valeur']` | Attribut égal à la valeur |
| `[@attrib!='valeur']` | Attribut différent (3.10) |
| `[tag]` | A un enfant `tag` |
| `[tag='texte']` | A un enfant `tag` dont le texte vaut `texte` |
| `[.='texte']`, `[.!='texte']` | Texte de l'élément égal/différent (`!=` : 3.10) |
| `[n]`, `[last()]`, `[last()-1]` | Position (**base 1**) |
| `{uri}tag`, `{*}tag` (3.8), `{}tag` | Espaces de noms (voir [Espaces de noms](#espaces-de-noms-xml-etree-elementtree)) |

Retours : `find` → `Element | None` ; `findall` → `list[Element]` ; `findtext(path, default=None)` → `str | default` (chaîne vide `""` si l'élément existe sans texte) ; `iterfind` → itérateur.

```python
print([b.get("id") for b in root.findall("livre")])                         # ['1', '2']
print(root.findall("livre[@langue='fr']/titre")[0].text)                    # Les Misérables
print([p.text for p in root.findall(".//prix[@devise='USD']")])             # ['9.99']
print(root.findtext("livre/auteur"))                                        # Victor Hugo (premier)
print(root.findtext("livre/editeur", default="inconnu"))                    # inconnu
print(root.find("livre[2]/titre").text)                                     # Dune (position 1-based)
print(root.find("livre[last()]/titre").text)                                # Dune
print(root.findall("livre[auteur='Frank Herbert']")[0].get("id"))           # 2
```

 **`find` retourne `None` si rien n'est trouvé** : `root.find("x").text` → `AttributeError: 'NoneType' ...`. Toujours tester ou utiliser `findtext(..., default=...)`.

**Limites.** Ce n'est **pas** XPath complet (pas d'axes, fonctions `contains()`, `text()`, comparaisons numériques, `or`/`and`…). Pour du vrai XPath : **`lxml`** (`xpath()`), ou filtrer en Python :

```python
cheap = [b for b in root.findall("livre") if float(b.findtext("prix", "0")) < 10]
```

#### Espaces de noms {#espaces-de-noms-xml-etree-elementtree}

```python
import xml.etree.ElementTree as ET

ATOM = """<feed xmlns="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">
  <title>Journal</title>
  <entry><title>Article A</title><dc:creator>Ada</dc:creator></entry>
  <entry><title>Article B</title><dc:creator>Alan</dc:creator></entry>
</feed>"""

root = ET.fromstring(ATOM)
print(root.tag)                                         # {http://www.w3.org/2005/Atom}feed

namespaces = {"a": "http://www.w3.org/2005/Atom", "dc": "http://purl.org/dc/elements/1.1/"}
for entry in root.findall("a:entry", namespaces):       # préfixe local à la requête
    print(entry.findtext("a:title", namespaces=namespaces), "-", entry.findtext("dc:creator", namespaces=namespaces))

print(len(root.findall("{http://www.w3.org/2005/Atom}entry")))       # nom expansé
print(len(root.findall("{*}entry")))                                  # joker (3.8+)
print(len(root.findall("entry", {"": "http://www.w3.org/2005/Atom"})))   # espace par défaut (3.8+)
```

Retirer l'espace de noms d'un tag : `tag.split("}", 1)[-1]` ; `ET.QName(element).localname` (3.? : `QName.localname`/`namespace` **n'existent pas** dans toutes les versions — préférer `split`).

**`ET.register_namespace(prefix, uri)`** : choisit le préfixe à la **sérialisation** (sinon `ns0:`…). `ET.QName(uri, tag)` : construit un nom qualifié.

```python
ET.register_namespace("", "http://www.w3.org/2005/Atom")     # préfixe vide : espace par défaut
ET.register_namespace("dc", "http://purl.org/dc/elements/1.1/")
print(ET.tostring(root, encoding="unicode"))
```

(Préfixes réservés `xml`, `xmlns` : refusés ; `ValueError` pour un préfixe de la forme `ns<digit>`.)

#### `iter`, `itertext`, `iterfind`

```python
for price in root.iter("prix"):                       # tous les descendants nommés 'prix' (soi-même inclus)
    print(price.get("devise"), price.text)

print("".join(root.itertext()).split())               # tout le texte du sous-arbre
print([e.tag for e in root.iter()][:4])                # tous les éléments (ordre document)
```

`iter()` **sans argument** : tous les éléments, y compris commentaires/PI si l'arbre en contient ; `iter("*")` : seulement les éléments. **Modifier l'arbre pendant l'itération** (suppression) est risqué : itérer sur `list(root.iter(...))`.

#### Créer et modifier : `Element`, `SubElement`, `append`, `extend`, `insert`, `remove`, `set`, `clear`

```python
import xml.etree.ElementTree as ET

root = ET.Element("bibliotheque")
book = ET.SubElement(root, "livre", id="3", langue="fr")          # attrib en arguments nommés
ET.SubElement(book, "titre").text = "Candide"
ET.SubElement(book, "auteur").text = "Voltaire"
price = ET.SubElement(book, "prix", {"devise": "EUR"})            # ou dict : clés non identifiables
price.text = str(8.5)                                              # text DOIT être une str

other = ET.Element("livre", attrib={"id": "4"})
root.append(other)                                                 # ajoute à la fin
root.insert(0, ET.Element("livre", id="0"))                        # position précise
root.extend([ET.Element("livre", id="5"), ET.Element("livre", id="6")])
root.remove(root[0])                                               # supprime un enfant
book.set("lu", "oui")                                              # attribut XML
del book.attrib["lu"]                                              # ou book.attrib.pop("lu")
other.clear()                                                      # vide texte, attributs, enfants
print(ET.tostring(root, encoding="unicode"))
```

**Erreurs fréquentes.** `TypeError: cannot serialize 8.5 (type float)` (le texte et les valeurs d'attribut doivent être des `str`) ; oublier que `remove` exige l'objet (pas l'index) ; mélanger `text` de mixte (voir `tail`) ; modifier pendant l'itération.

**Modifier les données lues :**

```python
root = ET.fromstring(LIVRES)
for price in root.iter("prix"):
    if price.get("devise") == "USD":
        price.text = f"{float(price.text) * 0.92:.2f}"
        price.set("devise", "EUR")
```

#### `tostring`, `tostringlist`, `dump`

```python
ET.tostring(root)                                  # b'<bibliotheque>...' (us-ascii, caractères non ASCII → &#233;)
ET.tostring(root, encoding="unicode")              # str
ET.tostring(root, encoding="utf-8", xml_declaration=True)     # b"<?xml version='1.0' encoding='utf-8'?>\n..."
ET.tostring(root, method="text", encoding="unicode")          # seulement le texte
ET.tostring(root, method="html", encoding="unicode")          # règles HTML (balises vides sans /)
ET.tostring(root, short_empty_elements=False, encoding="unicode")   # <a></a> au lieu de <a />
ET.dump(root)                                      # débogage → stdout
```

| Paramètre | Rôle |
|---|---|
| `encoding` | `"us-ascii"` (défaut), `"utf-8"`, `"unicode"` (retourne `str`)… |
| `method` | `"xml"` (défaut), `"html"`, `"text"` |
| `xml_declaration` | `None` (déclaration **seulement** si l'encodage n'est ni us-ascii, ni utf-8, ni unicode), `True`, `False` (3.8) |
| `default_namespace` | Espace par défaut pour la sortie (3.8) |
| `short_empty_elements` | `<a />` (défaut) ou `<a></a>` |

#### `ElementTree.write` et `indent`

```python
tree = ET.ElementTree(root)
ET.indent(tree, space="  ")                          # 3.9 : joli affichage, modifie les text/tail en place
tree.write("sortie.xml", encoding="utf-8", xml_declaration=True)       # fichier UTF-8 avec déclaration (recommandé)

with open("sortie.xml", "w", encoding="utf-8") as handle:
    tree.write(handle, encoding="unicode")          # objet fichier TEXTE : encoding="unicode" (pas de déclaration)
```

`write(file_or_filename, encoding=None, xml_declaration=None, default_namespace=None, method="xml", *, short_empty_elements=True)` : avec un **nom de fichier**, utiliser un encodage **d'octets** (`"utf-8"`) ; avec un **objet fichier**, `"unicode"` exige un fichier ouvert en **mode texte** (sinon `TypeError`), alors qu'un objet binaire attend un encodage d'octets. Le comportement de `encoding="unicode"` avec un simple nom de fichier est à vérifier selon la version : préférer `encoding="utf-8"`.

 **Sans `xml_declaration=True`, un fichier UTF-8 n'a pas de déclaration** (valide, UTF-8 étant le défaut XML). `ET.indent` avant `write` ; avant 3.9 : fonction récursive manuelle (ou `minidom.toprettyxml`).

#### `iterparse` : analyse incrémentale (grands fichiers)

`iterparse(source, events=None, parser=None)` → itérateur de `(événement, objet)`.

| Événement | Objet fourni |
|---|---|
| `"end"` (**défaut**) | Élément **complet** (enfants disponibles) |
| `"start"` | Élément (attributs disponibles ; `text`/enfants **pas encore fiables**) |
| `"comment"`, `"pi"` | Nœud commentaire / instruction |
| `"start-ns"` | `(préfixe, uri)` |
| `"end-ns"` | `None` |

```python
import xml.etree.ElementTree as ET
from collections.abc import Iterator


def iter_books(path: str) -> Iterator[dict]:
    """Lit un énorme fichier de <livre> avec une mémoire (quasi) constante."""
    context = ET.iterparse(path, events=("start", "end"))
    _, root = next(context)                              # premier événement : la racine
    for event, element in context:
        if event == "end" and element.tag == "livre":
            yield {
                "id": element.get("id"),
                "titre": element.findtext("titre"),
                "prix": float(element.findtext("prix", "0")),
            }
            root.clear()                                 # libère les livres déjà traités
```

Points clés : `element.clear()` seul laisse des **coquilles vides** attachées à la racine → `root.clear()` régulièrement ; le texte d'un élément n'est complet qu'à l'événement `"end"` ; avec `events=("start-ns","end-ns")` on récupère les préfixes ; 3.13 : l'itérateur possède `close()` *(à vérifier)* ; fermer le fichier si vous passez un objet fichier.

#### `XMLPullParser` (analyse non bloquante)

```python
import xml.etree.ElementTree as ET

parser = ET.XMLPullParser(events=("start", "end"))
for fragment in ("<flux><mess", 'age id="1">bon', "jour</message></flux>"):    # données reçues par morceaux (réseau)
    parser.feed(fragment)
    for event, element in parser.read_events():
        print(event, element.tag, element.attrib)
parser.close()
```

Idéal pour des **sockets/flux** : on alimente par morceaux, on lit les événements disponibles.

#### `XMLParser`, `TreeBuilder` et **cibles** personnalisées

- `XMLParser(*, target=None, encoding=None)` : `feed(data)`, `close()` (retourne le résultat de `target.close()` ou l'élément racine).
- `TreeBuilder(element_factory=None, *, comment_factory=None, pi_factory=None, insert_comments=False, insert_pis=False)` : conserve commentaires/PI.
- **Cible** : objet avec `start(tag, attrib)`, `end(tag)`, `data(data)`, `close()` (+ `comment`, `pi`, `start_ns`, `end_ns` facultatifs) : analyse **sans construire d'arbre**.

```python
import xml.etree.ElementTree as ET

# 1) Conserver les commentaires
parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
root = ET.fromstring("<a><!-- note --><b/></a>", parser=parser)
print([child.tag for child in root])                    # [<cyfunction Comment ...>, 'b']

# 2) Cible personnalisée : compter les éléments sans arbre
class Counter:
    def __init__(self): self.count = 0; self.depth = 0; self.max_depth = 0
    def start(self, tag, attrib):
        self.count += 1; self.depth += 1; self.max_depth = max(self.max_depth, self.depth)
    def end(self, tag): self.depth -= 1
    def data(self, data): pass
    def close(self): return self.count, self.max_depth

parser = ET.XMLParser(target=Counter())
parser.feed(LIVRES)
print(parser.close())
```

#### `Comment`, `ProcessingInstruction` (`PI`), `iselement`, `QName`

```python
root = ET.Element("a")
root.append(ET.Comment("généré automatiquement"))
root.append(ET.ProcessingInstruction("xml-stylesheet", 'href="style.css" type="text/css"'))
print(ET.tostring(root, encoding="unicode"))             # <a><!--généré automatiquement--><?xml-stylesheet href="style.css" type="text/css"?></a>
print(ET.iselement(root), ET.iselement("x"))             # True False
print(ET.QName("http://example.org/ns", "tag").text)      # {http://example.org/ns}tag
```

#### `canonicalize` et `C14NWriterTarget` (3.8)

XML **canonique** (comparaison/signature) :

```python
a = '<root b="2" a="1"> <x/> </root>'
print(ET.canonicalize(a, strip_text=True))                # <root a="1" b="2"><x></x></root>
print(ET.canonicalize(from_file="document.xml"))
```

Options : `with_comments`, `strip_text`, `rewrite_prefixes`, `qname_aware_tags`, `qname_aware_attrs`, `exclude_attrs`, `exclude_tags`. `ElementTree.write_c14n(file)` produit le C14N 1.0.

#### `ElementInclude` (XInclude)

`xml.etree.ElementInclude.include(elem, loader=None)` remplace les éléments `<xi:include href="...">` par le contenu référencé. `href` peut pointer vers un fichier arbitraire : **fournir un `loader` restrictif** pour du contenu non fiable.

#### `xml.dom.minidom` : lecture

```python
from xml.dom import minidom

dom = minidom.parseString(LIVRES)                       # str ou bytes ; parse(chemin_ou_fichier) pour un fichier
for book in dom.getElementsByTagName("livre"):
    title = book.getElementsByTagName("titre")[0].firstChild.data
    print(book.getAttribute("id"), title, book.hasAttribute("langue"))
root = dom.documentElement                              # élément racine
print(root.tagName, root.nodeName, root.nodeType == root.ELEMENT_NODE)
dom.unlink()                                            # libération explicite (utile sur très gros documents/anciennes versions)
```

Points d'attention :
- **`getAttribute(name)` retourne `""` (chaîne vide)** si l'attribut est absent (pas `None`) → `hasAttribute` pour tester.
- Les espaces/retours à la ligne **entre** éléments sont des **nœuds texte** (`childNodes` en contient) : filtrer par `nodeType`.
- `firstChild` peut être `None` (élément vide) ou un nœud **texte d'espaces**.

```python
def text_of(node) -> str:
    """Texte concaténé (texte + CDATA) des enfants directs."""
    return "".join(child.data for child in node.childNodes
                   if child.nodeType in (child.TEXT_NODE, child.CDATA_SECTION_NODE))

def element_children(node):
    return [child for child in node.childNodes if child.nodeType == child.ELEMENT_NODE]
```

**Navigation** : `parentNode`, `childNodes` (liste vivante), `firstChild`, `lastChild`, `previousSibling`, `nextSibling`, `attributes` (`NamedNodeMap` : `.items()`, `.keys()`, `["id"].value`), `ownerDocument`, `namespaceURI`, `prefix`, `localName`.

#### `xml.dom.minidom` : création et modification

```python
from xml.dom import minidom

doc = minidom.Document()
root = doc.createElement("bibliotheque")
doc.appendChild(root)

book = doc.createElement("livre")
book.setAttribute("id", "1")
root.appendChild(book)

title = doc.createElement("titre")
title.appendChild(doc.createTextNode("Les Misérables"))
book.appendChild(title)
book.appendChild(doc.createComment("exemple"))
cdata = doc.createElement("note")
cdata.appendChild(doc.createCDATASection("<non analysé> & brut"))
book.appendChild(cdata)

print(doc.toprettyxml(indent="  "))                      # str avec déclaration <?xml version="1.0" ?>
print(doc.toxml())                                       # une ligne
print(doc.toxml(encoding="utf-8"))                       # bytes avec encoding déclaré
with open("sortie.xml", "w", encoding="utf-8") as handle:
    doc.writexml(handle, indent="", addindent="  ", newl="\n", encoding="utf-8")
```

Méthodes de modification : `appendChild(n)`, `insertBefore(new, ref)`, `removeChild(n)`, `replaceChild(new, old)`, `cloneNode(deep=True)`, `normalize()` (fusionne les nœuds texte adjacents), `setAttribute`, `removeAttribute`, `createElementNS(ns, qualifiedName)`, `setAttributeNS(ns, qname, value)`, `importNode(node, deep)` (copie depuis un autre document).

`toprettyxml(indent="\t", newl="\n", encoding=None, standalone=None)` : si le document source contient déjà des nœuds texte d'espaces, la sortie contient **beaucoup de lignes vides** ; nettoyer ces nœuds avant ou, mieux, utiliser `ET.indent`.

#### `xml.dom` : constantes, registre et exceptions

```python
import xml.dom
print(xml.dom.Node.ELEMENT_NODE, xml.dom.XML_NAMESPACE)
impl = xml.dom.getDOMImplementation()                    # implémentation par défaut (minidom)
document = impl.createDocument(None, "racine", None)     # (namespaceURI, qualifiedName, doctype)
try:
    document.documentElement.appendChild(document.documentElement)
except xml.dom.HierarchyRequestErr as exc:
    print("erreur DOM :", type(exc).__name__)
```

`xml.dom.registerDOMImplementation(name, factory)` ; exceptions listées en [Exceptions](#exceptions-xml-etree-elementtree) ; `DOMException.code` (valeurs `INDEX_SIZE_ERR`, `HIERARCHY_REQUEST_ERR`, …).

`xml.dom.pulldom` : `parse(stream_or_string, parser=None, bufsize=None)`, `parseString(string, parser=None)` ; itérateur d'événements (`START_ELEMENT`, `END_ELEMENT`, `CHARACTERS`, `COMMENT`, `PROCESSING_INSTRUCTION`, `START_DOCUMENT`, `END_DOCUMENT`…) avec `expandNode(node)` pour obtenir un sous-arbre DOM **à la demande** (mémoire maîtrisée).

#### `xml.sax` : fonctionnement et `ContentHandler`

L'analyseur **appelle** des méthodes de votre `ContentHandler` pendant la lecture.

| Méthode | Appelée quand |
|---|---|
| `setDocumentLocator(locator)` | Au début (fournit `getLineNumber()`, `getColumnNumber()`, `getSystemId()`, `getPublicId()`) |
| `startDocument()` / `endDocument()` | Début / fin du document |
| `startElement(name, attrs)` / `endElement(name)` | Balise ouvrante / fermante (sans gestion des espaces de noms) |
| `startElementNS(name, qname, attrs)` / `endElementNS(name, qname)` | Avec espaces de noms (`name` = `(uri, localname)`) — exige `feature_namespaces` |
| `startPrefixMapping(prefix, uri)` / `endPrefixMapping(prefix)` | Déclarations de préfixes |
| `characters(content)` | Texte — **peut être appelé plusieurs fois pour un même nœud texte** (accumuler !) |
| `ignorableWhitespace(whitespace)` | Espaces ignorables (rarement utilisé) |
| `processingInstruction(target, data)` | Instruction de traitement |
| `skippedEntity(name)` | Entité non résolue |

`attrs` : interface `Attributes` — `attrs.getValue("id")`, `attrs["id"]`, `attrs.get("id", défaut)`, `attrs.getNames()`, `attrs.getLength()`, `attrs.items()`, `attrs.keys()`, `"id" in attrs`.

```python
import xml.sax
import xml.sax.handler


class BookHandler(xml.sax.handler.ContentHandler):
    """Extrait les livres en mémoire constante (état + tampon de texte)."""

    def __init__(self) -> None:
        super().__init__()
        self.books: list[dict] = []
        self._current: dict | None = None
        self._field: str | None = None
        self._buffer: list[str] = []

    def startElement(self, name, attrs):
        if name == "livre":
            self._current = {"id": attrs.get("id")}
        elif self._current is not None:
            self._field = name
            self._buffer = []
            for attribute in attrs.getNames():                 # attributs des sous-éléments (ex. devise)
                self._current[f"{name}@{attribute}"] = attrs.getValue(attribute)

    def characters(self, content):
        if self._field is not None:
            self._buffer.append(content)                       # peut arriver en plusieurs morceaux

    def endElement(self, name):
        if name == "livre":
            self.books.append(self._current)
            self._current = None
        elif self._current is not None and name == self._field:
            self._current[name] = "".join(self._buffer).strip()
            self._field = None


handler = BookHandler()
xml.sax.parseString(LIVRES.encode("utf-8"), handler)
print(handler.books)
```

#### `xml.sax.parse`, `parseString`, `make_parser` et sécurisation

```python
import xml.sax
import xml.sax.handler


def secure_sax_parse(source, handler) -> None:
    parser = xml.sax.make_parser()
    parser.setFeature(xml.sax.handler.feature_external_ges, False)    # entités générales externes : refusées
    parser.setFeature(xml.sax.handler.feature_external_pes, False)    # entités paramètres externes
    parser.setContentHandler(handler)
    parser.setErrorHandler(xml.sax.handler.ErrorHandler())
    parser.parse(source)                                              # chemin, fichier binaire ou InputSource
```

| Fonctionnalité / propriété | Effet |
|---|---|
| `feature_namespaces` | Active `startElementNS`/`endElementNS` (défaut `False`) |
| `feature_namespace_prefixes` | Rend les attributs `xmlns:` visibles |
| `feature_external_ges` / `feature_external_pes` | Entités externes générales / paramètres (**désactivées par défaut depuis 3.7.1** ; à forcer à `False` explicitement) |
| `feature_validation` | Validation DTD (non supportée par expat) |
| `feature_string_interning` | Internement des chaînes |
| `property_lexical_handler` | Gestionnaire `LexicalHandler` (commentaires, CDATA, DTD) |
| `property_encoding`, `property_xml_string`, `property_dom_node`, `property_declaration_handler`, `property_interning_dict` | Propriétés avancées (support selon l'analyseur) |

`parser.setFeature(...)` → `SAXNotSupportedException`/`SAXNotRecognizedException` si non supporté.

**Gestion des erreurs :**

```python
try:
    xml.sax.parseString(b"<a><b></a>", handler)
except xml.sax.SAXParseException as exc:
    print(exc.getMessage(), "ligne", exc.getLineNumber(), "colonne", exc.getColumnNumber())
```

#### Analyse **incrémentale** SAX (`IncrementalParser`)

```python
import xml.sax

parser = xml.sax.make_parser()
parser.setContentHandler(handler)
for chunk in (b"<bibliotheque><livre id='1'>", b"<titre>A</titre></livre>", b"</bibliotheque>"):
    parser.feed(chunk)               # alimenter par morceaux (réseau)
parser.close()
```

#### `xml.sax.saxutils` : `escape`, `unescape`, `quoteattr`, `XMLGenerator`

```python
from xml.sax.saxutils import escape, unescape, quoteattr, XMLGenerator
import io, sys

print(escape("a < b & c > d"))                       # a &lt; b &amp; c &gt; d
print(escape('dit "oui"', {'"': "&quot;"}))          # entités supplémentaires
print(unescape("&lt;tag&gt; &amp; &quot;", {"&quot;": '"'}))
print(quoteattr('il dit "salut"'))                   # délimiteurs choisis automatiquement et échappements

output = io.StringIO()
generator = XMLGenerator(output, encoding="utf-8", short_empty_elements=True)
generator.startDocument()
generator.startElement("livre", {"id": "1"})
generator.startElement("titre", {})
generator.characters("Les Misérables & Cie")        # échappé automatiquement
generator.endElement("titre")
generator.endElement("livre")
generator.endDocument()
print(output.getvalue())
```

`XMLGenerator(out=None, encoding='iso-8859-1', short_empty_elements=False)` : **ContentHandler** qui **écrit** du XML (méthodes `startElement`, `endElement`, `characters`, `startElementNS`, `processingInstruction`, `ignorableWhitespace`, `startDocument`, `endDocument`). `XMLFilterBase` : filtre à chaîner (transformer à la volée). `prepare_input_source` : normalise une source.

#### `xml.parsers.expat` (couche basse, pour information)

`xml.parsers.expat.ParserCreate(encoding=None, namespace_separator=None)` ; gestionnaires `StartElementHandler`, `EndElementHandler`, `CharacterDataHandler`… ; `ExpatError` ; `pyexpat.EXPAT_VERSION`/`version_info`. Les versions récentes de Python (3.13 et correctifs) exposent des méthodes de **protection contre les attaques par amplification** (`SetBillionLaughsAttackProtectionActivationThreshold`, `SetBillionLaughsAttackProtectionMaximumAmplification`, `SetAllocTrackerActivationThreshold`, `SetAllocTrackerMaximumAmplification`) *(à vérifier : noms et versions)*.

### Exemples pratiques

#### Lire un flux Atom/RSS avec espaces de noms

```python
from __future__ import annotations

import xml.etree.ElementTree as ET

NS = {"a": "http://www.w3.org/2005/Atom"}


def read_atom(xml_text: str) -> list[dict[str, str | None]]:
    root = ET.fromstring(xml_text)
    entries = []
    for entry in root.findall("a:entry", NS):
        link = entry.find("a:link", NS)
        entries.append({
            "titre": entry.findtext("a:title", default="", namespaces=NS),
            "date": entry.findtext("a:updated", namespaces=NS),
            "lien": link.get("href") if link is not None else None,
        })
    return entries
```

#### Convertir XML → dictionnaire (puis JSON)

```python
from __future__ import annotations

import json
import xml.etree.ElementTree as ET


def element_to_value(element: ET.Element):
    """Représentation simple : attributs sous '@attributes', texte sous '#text', enfants répétés en listes.

    Limites : le contenu mixte (text/tail) et l'ordre des enfants hétérogènes sont perdus.
    """
    node: dict = {}
    if element.attrib:
        node["@attributes"] = dict(element.attrib)
    for child in element:
        value = element_to_value(child)
        if child.tag in node:
            existing = node[child.tag]
            if isinstance(existing, list):
                existing.append(value)
            else:
                node[child.tag] = [existing, value]
        else:
            node[child.tag] = value
    text = (element.text or "").strip()
    if not node:
        return text
    if text:
        node["#text"] = text
    return node


root = ET.fromstring(LIVRES)
print(json.dumps({root.tag: element_to_value(root)}, ensure_ascii=False, indent=2))
```

#### Générer un document XML propre (UTF-8, indenté)

```python
import xml.etree.ElementTree as ET

def build_catalog(items: list[tuple[int, str, float]]) -> ET.ElementTree:
    root = ET.Element("catalogue", version="1.0")
    for identifier, name, price in items:
        product = ET.SubElement(root, "produit", id=str(identifier))
        ET.SubElement(product, "nom").text = name
        ET.SubElement(product, "prix", devise="EUR").text = f"{price:.2f}"
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")                                  # 3.9+
    return tree

build_catalog([(1, "Clavier & souris", 49.9), (2, "Écran <27\">", 199.0)]).write(
    "catalogue.xml", encoding="utf-8", xml_declaration=True)     # &, <, " échappés automatiquement
```

#### Modifier un fichier existant en conservant les commentaires

```python
import xml.etree.ElementTree as ET

parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True, insert_pis=True))
tree = ET.parse("config.xml", parser=parser)
for node in tree.iter("timeout"):
    node.text = "30"
ET.indent(tree)
tree.write("config.xml", encoding="utf-8", xml_declaration=True)
```

(Les **DOCTYPE** et entités sont perdus ; pour une fidélité totale du document, utiliser `lxml`.)

#### XML volumineux → SQLite en flux (voir volet « Bases de données »)

```python
import sqlite3
import xml.etree.ElementTree as ET

connection = sqlite3.connect("livres.db")
connection.execute("CREATE TABLE IF NOT EXISTS livres (id TEXT PRIMARY KEY, titre TEXT, prix REAL)")
batch = []
for book in iter_books("enorme.xml"):                  # générateur de 7.9
    batch.append((book["id"], book["titre"], book["prix"]))
    if len(batch) >= 1000:
        connection.executemany("INSERT OR REPLACE INTO livres VALUES (?, ?, ?)", batch)
        batch.clear()
if batch:
    connection.executemany("INSERT OR REPLACE INTO livres VALUES (?, ?, ?)", batch)
connection.commit()
```

### Cas d'utilisation réels

Lecture/écriture de flux RSS/Atom, configuration Maven/Android/.NET, extraction de données SVG/KML/GPX, intégration SOAP, traitement de dumps XML volumineux (Wikipedia, OpenStreetMap, PubMed), génération de rapports XML (JUnit, Checkstyle), manipulation de documents Office (XML dans des ZIP — voir le modules [`zipfile`](#module-zipfile--archives-zip) et [`tarfile`](#module-tarfile--archives-tar)).

### Spécificités Windows

Encodages : fichiers XML produits sous Windows en **UTF-8 avec BOM** ou **cp1252/UTF-16** : passer par `ET.parse(chemin)` ou ouvrir en **binaire** pour laisser l'analyseur lire la déclaration d'encodage ; fins de ligne `\r\n` normalisées par XML ; chemins UNC ; fichiers verrouillés par un éditeur ; `ET.tostring` retourne des octets (pas de conversion de fin de ligne).

### Spécificités Linux

Versions de **libexpat** du système : **les protections contre les attaques par amplification dépendent de la version d'Expat utilisée** (`pyexpat.EXPAT_VERSION`) ; paquets système (`python3-lxml`) ; fichiers volumineux dans `/proc`/pipes : flux via `iterparse`/SAX.

### Sécurité {#securite-xml-etree-elementtree}

D'après le tableau de la documentation officielle (à confirmer pour votre version) :

| Attaque | `ElementTree` | `minidom` | `sax` |
|---|---|---|---|
| **Billion laughs** (expansion exponentielle d'entités) | vulnérable (1) | vulnérable (1) | vulnérable (1) |
| **Quadratic blowup** | vulnérable (1) | vulnérable (1) | vulnérable (1) |
| **Entités externes (XXE)** | sûr depuis 3.7.1 (2) | sûr (2) | sûr (2), mais **forcer** `feature_external_ges=False` |
| **Récupération de DTD externe** | sûr | sûr | sûr |
| **Bombe de décompression** (XML-RPC, flux gzip) | sûr | sûr | sûr |

(1) Les versions d'**Expat ≥ 2.4.1** ne sont plus vulnérables aux attaques « billion laughs » / « quadratic blowup », mais d'autres variantes d'amplification existent ; (2) depuis Python 3.7.1, les entités générales externes ne sont **plus traitées par défaut**.

Recommandations :
1. **Entrée non fiable → `defusedxml`** (`defusedxml.ElementTree.fromstring`, `defusedxml.minidom`, `defusedxml.sax`) : interdit DTD/entités par défaut (`forbid_dtd=True` selon API).
2. **Limiter la taille** du document **avant** l'analyse et le **temps** d'exécution.
3. **Ne pas activer** les fonctionnalités d'entités externes ; **ne pas** utiliser de `loader` permissif avec XInclude.
4. **Valider** le schéma (XSD via `lxml`/`xmlschema`) et les valeurs (longueurs, bornes).
5. **XPath/XSLT injection** : ne jamais concaténer de données utilisateur dans une requête XPath ; utiliser des variables (lxml) ou filtrage Python.
6. **Écriture** : passer par l'API (échappement automatique) ; ne **jamais** construire du XML par concaténation de chaînes avec des entrées utilisateur (injection de balises).
7. **XML Signature / SAML** : vulnérabilités d'encapsulation (*signature wrapping*) : utiliser des bibliothèques dédiées.
8. `iterparse`/SAX **n'écartent pas** les risques d'amplification : s'appuyer sur les protections d'Expat et défusionner.

### Performance

- `ElementTree` : le plus rapide et le plus économe parmi les arbres de la stdlib ; **`lxml`** est généralement nettement plus rapide et riche (XPath, XSLT, XSD).
- **Gros fichiers** : `iterparse` + `clear()` de la racine, ou SAX (mémoire constante).
- `minidom` : le plus lent et le plus gourmand (un objet par nœud, texte inclus) → éviter pour de gros volumes.
- Sérialisation : `ET.tostring` / `tree.write` ; éviter la concaténation de chaînes.
- Pré-filtrer : `iterparse(events=("end",))` plutôt que `("start","end")` si possible.
- Évitez `findall("//x")` répétés sur de très gros arbres : parcourir **une seule fois** avec `iter()`.

### Alternatives

`lxml` (XPath/XSLT/XSD, `etree` compatible, `lxml.html`), `defusedxml` (sécurisation), `xmltodict` (XML ⇄ dict), `xmlschema` (validation XSD), `BeautifulSoup` avec `"xml"`/`lxml` (tolérant, scraping), `pydantic-xml`, `untangle`, `elementpath` (XPath 2/3 pour `ElementTree`), `xmlsec` (signatures), JSON/YAML/TOML pour de nouvelles configurations.

### Comparaisons

| Critère | `ElementTree` | `minidom` | `SAX` | `lxml` |
|---|---|---|---|---|
| Modèle | arbre léger | DOM | événements | arbre + XPath/XSLT |
| Facilité | **élevée** | moyenne | faible (état à gérer) | élevée |
| Mémoire | tout (ou `iterparse`) | **très élevée** | **constante** | tout (ou `iterparse`) |
| Vitesse | bonne | faible | bonne | **très bonne** |
| XPath | limité | aucun (`getElementsBy…`) | aucun | **complet 1.0** |
| Écriture/édition | oui | oui (complète) | via `XMLGenerator` | oui |
| Dans la stdlib | Oui | Oui | Oui | Non |

| Besoin | Choix |
|---|---|
| Cas courant | **ElementTree** |
| Gros fichier, extraction | `iterparse` ou SAX |
| XPath complexe / XSD / XSLT | **lxml** |
| Entrée non fiable | **defusedxml** (+ limites) |
| API DOM W3C stricte | minidom |

### Références officielles

**Références** : https://docs.python.org/3/library/xml.etree.elementtree.html · https://docs.python.org/3/library/xml.dom.minidom.html · https://docs.python.org/3/library/xml.sax.html · https://docs.python.org/3/library/xml.html · https://pypi.org/project/defusedxml/ · https://lxml.de/

## Module `pickle` : sérialisation d'objets Python

### Présentation

`pickle` sérialise des **objets Python** en flux d'octets (*pickling*) et les reconstruit (*unpickling*). Il gère presque tous les types : fonctions et classes **référencées par leur nom**, instances, références partagées, structures cycliques.

> **Avertissement fondamental.** **Désérialiser une donnée pickle non fiable peut exécuter du code arbitraire.** Le module `pickle` n'est **pas sûr** face à des données reçues d'un tiers, du réseau, d'un fichier téléversé, d'un cache partagé. **Ne jamais** appeler `pickle.load(s)` sur une source non authentifiée.

Format **binaire**, **spécifique à Python**, dépendant des **définitions de classes** disponibles à la relecture.

### Objectif

Comprendre le fonctionnement et les **protocoles** ; sérialiser/relire correctement ; personnaliser (`__getstate__`, `__setstate__`, `__reduce__`) ; connaître **précisément** le risque de sécurité et les mesures (authentification HMAC, désérialiseur restreint, alternatives) ; savoir quand **ne pas** l'utiliser.

### Installation

Aucune (stdlib). Modules associés : `copyreg`, `pickletools`, `shelve`, `copy`, `marshal` (interne, non apparenté).

### Importation

```python
import pickle
import pickletools
import copyreg
```

### Architecture et fonctionnement

#### Le pickle est un petit programme

Un flux pickle est une suite d'**opcodes** exécutés par une machine à pile : `GLOBAL`/`STACK_GLOBAL` (importer `module.nom`), `REDUCE` (**appeler** un objet appelable avec des arguments), `BUILD`, `APPEND`… La possibilité d'**importer et appeler n'importe quel objet** est la source du danger : un flux peut contenir « appeler `os.system('…')` ».

```python
import pickle, pickletools
pickletools.dis(pickle.dumps({"a": [1, 2]}, protocol=4))      # affiche les opcodes (apprentissage)
```

#### Protocoles

| Protocole | Introduit | Caractéristiques |
|---|---|---|
| 0 | historique | ASCII, lisible, très lent/volumineux |
| 1 | historique | Binaire ancien |
| 2 | 2.3 | Classes « new-style », `__slots__` |
| 3 | 3.0 | Support natif de `bytes` ; **non lisible par Python 2** |
| **4** | 3.4 | Très gros objets, *framing*, plus compact ; **défaut en 3.8 → 3.13** |
| **5** | **3.8** | **Tampons hors-bande** (`PickleBuffer`, PEP 574) ; `HIGHEST_PROTOCOL` |

`pickle.HIGHEST_PROTOCOL` (5 depuis 3.8) ; `pickle.DEFAULT_PROTOCOL` (4 de 3.8 à 3.13 ; **5 en 3.14** *(à vérifier)*). Pour échanger entre versions de Python, choisir un protocole supporté par **les deux côtés**.

#### Ce qui est picklable

| Oui Picklable | Non Non picklable (`PicklingError`/`TypeError`) |
|---|---|
| `None`, `bool`, `int`, `float`, `complex`, `str`, `bytes`, `bytearray` | Fichiers ouverts, sockets, **verrous** (`threading.Lock`), threads |
| `list`, `tuple`, `dict`, `set`, `frozenset` | Générateurs, itérateurs, coroutines |
| Fonctions/classes **définies au niveau module** (par **référence**) | **Lambdas**, fonctions/classes **locales** (`Can't pickle local object`) |
| Instances de classes picklables (via `__dict__`/`__slots__`) | Connexions de base de données, objets C sans support |
| `datetime`, `Decimal`, `Path`, `dataclass`, `Enum`… | Modules |

**Fonctions et classes sont sérialisées par nom qualifié** (`module.qualname`), **pas par code** : le code doit exister à la relecture, sinon `AttributeError`/`ModuleNotFoundError`.

#### Exceptions

| Exception | Cas |
|---|---|
| `pickle.PickleError` | Base |
| `pickle.PicklingError` | Objet non picklable |
| `pickle.UnpicklingError` | Données corrompues/invalides, global interdit (désérialiseur restreint) |
| `EOFError` | Flux tronqué/vide |
| `AttributeError`, `ModuleNotFoundError`, `ImportError` | Classe/fonction introuvable à la relecture |
| `TypeError` | Type non picklable (`cannot pickle '_thread.lock' object`) |
| `RecursionError` | Structure trop profonde |

### API complète et inventaire

| API | Signature / rôle |
|---|---|
| `pickle.dump` | `dump(obj, file, protocol=None, *, fix_imports=True, buffer_callback=None)` — écrit dans un fichier **binaire** |
| `pickle.dumps` | `dumps(obj, protocol=None, *, fix_imports=True, buffer_callback=None)` → `bytes` |
| `pickle.load` | `load(file, *, fix_imports=True, encoding="ASCII", errors="strict", buffers=None)` |
| `pickle.loads` | `loads(data, /, *, fix_imports=True, encoding="ASCII", errors="strict", buffers=None)` |
| `pickle.Pickler` | `Pickler(file, protocol=None, *, fix_imports=True, buffer_callback=None)` ; `dump(obj)`, `persistent_id(obj)`, `reducer_override(obj)` (3.8), `dispatch_table`, `clear_memo()`, `fast` (obsolète) |
| `pickle.Unpickler` | `Unpickler(file, *, fix_imports=True, encoding="ASCII", errors="strict", buffers=None)` ; `load()`, `persistent_load(pid)`, **`find_class(module, name)`** |
| `pickle.PickleBuffer` | (3.8) enveloppe de tampon pour hors-bande ; `raw()`, `release()` |
| Constantes | `HIGHEST_PROTOCOL`, `DEFAULT_PROTOCOL` |
| Exceptions | `PickleError`, `PicklingError`, `UnpicklingError` |
| Méthodes spéciales d'objets | `__reduce__()`, `__reduce_ex__(protocol)`, `__getstate__()`, `__setstate__(state)`, `__getnewargs__()`, `__getnewargs_ex__()` |
| `copyreg` | `pickle(type, function, constructor=None)`, `constructor`, `dispatch_table` : enregistre un réducteur pour un type tiers |
| `pickletools` | `dis(pickle)`, `optimize(picklestring)`, `genops` : analyse/optimisation |

### Explication individuelle de chaque API

#### `pickle.dumps(obj, protocol=None, ...)` / `pickle.dump(obj, file, ...)`

| Paramètre | Rôle |
|---|---|
| `obj` | Objet à sérialiser |
| `file` | Fichier **ouvert en binaire** (`"wb"`) |
| `protocol` | `None` = `DEFAULT_PROTOCOL` ; entier 0–5 ; négatif = `HIGHEST_PROTOCOL` |
| `fix_imports` | Compatibilité de noms de modules avec Python 2 (protocoles < 3) |
| `buffer_callback` | (protocole 5) reçoit les `PickleBuffer` **hors-bande** |

```python
import pickle

data = {"nom": "Ada", "scores": [1, 2, 3], "tuple": (1, 2), "ensemble": {1, 2}}
blob = pickle.dumps(data, protocol=pickle.HIGHEST_PROTOCOL)
print(type(blob), len(blob))

with open("data.pkl", "wb") as handle:                       # BINAIRE
    pickle.dump(data, handle, protocol=pickle.HIGHEST_PROTOCOL)
```

#### `pickle.loads(data, ...)` / `pickle.load(file, ...)`

| Paramètre | Rôle |
|---|---|
| `encoding`, `errors` | Décodage des `str` Python 2 (`encoding="latin1"` ou `"bytes"` pour relire des pickles Python 2 contenant des octets) |
| `buffers` | Tampons hors-bande (protocole 5) |

```python
import pickle

restored = pickle.loads(blob)
with open("data.pkl", "rb") as handle:                       # BINAIRE
    restored = pickle.load(handle)
print(restored == data, restored["tuple"], restored["ensemble"])     # les tuples et ensembles sont conservés
```

> **Uniquement pour des données de confiance** : produites **par votre propre programme**, stockées dans un emplacement **non modifiable** par un tiers, et idéalement **authentifiées** ([Authentifier les pickles (HMAC) quand on doit en stocker](#authentifier-les-pickles-hmac-quand-on-doit-en-stocker)).

**Erreurs fréquentes.** Ouvrir en mode texte (`TypeError`/`UnicodeDecodeError`) ; lire un pickle modifié/corrompu (`UnpicklingError`) ; relire après avoir **déplacé/renommé** une classe (`AttributeError: Can't get attribute 'X' on <module ...>`) ; pickler un objet défini dans `__main__` puis le relire depuis un autre script.

#### Démonstration **inoffensive** du danger

```python
import pickle


class Demonstration:
    def __reduce__(self):
        # À la relecture, pickle appellera print("…") : ici inoffensif ;
        # un attaquant mettrait n'importe quelle fonction (ex. os.system) à la place.
        return (print, ("du code a été exécuté pendant pickle.loads()",))


payload = pickle.dumps(Demonstration())
pickle.loads(payload)            # affiche le message : le désérialiseur a exécuté un appel choisi par l'émetteur
```

C'est exactement le mécanisme d'attaque : le **contenu** du flux décide quel appelable est exécuté.

#### Personnaliser : `__getstate__`, `__setstate__`, `__reduce__`, `__reduce_ex__`, `__getnewargs__`

- `__getstate__()` : retourne l'état à sérialiser (défaut : `__dict__` ; 3.11+ : méthode par défaut sur `object`).
- `__setstate__(state)` : restaure l'état (appelée **sans** `__init__`).
- `__getnewargs__()` / `__getnewargs_ex__()` : arguments pour `__new__` (types immuables, protocole ≥ 2).
- `__reduce__()` / `__reduce_ex__(protocol)` : contrôle total : retourne `(callable, args[, state[, listitems[, dictitems[, state_setter]]]])` ; `__reduce_ex__` est prioritaire.

```python
import pickle
import threading


class Cache:
    def __init__(self) -> None:
        self.data: dict[str, int] = {}
        self._lock = threading.Lock()                          # non picklable !

    def __getstate__(self) -> dict:
        state = self.__dict__.copy()
        del state["_lock"]                                     # exclure ce qui ne se sérialise pas
        return state

    def __setstate__(self, state: dict) -> None:
        self.__dict__.update(state)
        self._lock = threading.Lock()                          # recréer à la relecture


cache = Cache()
cache.data["a"] = 1
copy_ = pickle.loads(pickle.dumps(cache))
print(copy_.data)
```

**Évolution de version** (compatibilité ascendante) :

```python
class Settings:
    VERSION = 2

    def __init__(self):
        self.name = ""
        self.theme = "clair"            # ajouté en v2

    def __getstate__(self):
        return {**self.__dict__, "_version": self.VERSION}

    def __setstate__(self, state):
        version = state.pop("_version", 1)
        self.__dict__.update(state)
        if version < 2:
            self.theme = "clair"        # migration
```

#### `pickle.Pickler` / `pickle.Unpickler`

- **`Pickler(file, protocol=None, ...)`** : sérialise **plusieurs objets** dans un même flux (le *memo* conserve les références partagées) ; `dump(obj)` ; `clear_memo()` ; `dispatch_table` (réducteurs par type, privé à l'instance) ; `persistent_id(obj)` (références **externes**) ; `reducer_override(obj)` (3.8 : prioritaire sur `dispatch_table`).
- **`Unpickler(file, ...)`** : `load()` ; `persistent_load(pid)` ; **`find_class(module, name)`** : point d'**extension de sécurité** ([Désérialiseur restreint : `Unpickler.find_class`](#désérialiseur-restreint--unpicklerfind_class)).

```python
import io, pickle

buffer = io.BytesIO()
pickler = pickle.Pickler(buffer)
for item in ({"a": 1}, [1, 2], "fin"):
    pickler.dump(item)
buffer.seek(0)
unpickler = pickle.Unpickler(buffer)
while True:
    try:
        print(unpickler.load())
    except EOFError:
        break
```

**`persistent_id` / `persistent_load`** (références vers des objets stockés ailleurs, ex. base de données) :

```python
import io, pickle

class Record:
    def __init__(self, id): self.id = id

DATABASE = {1: "enregistrement 1", 2: "enregistrement 2"}

class DbPickler(pickle.Pickler):
    def persistent_id(self, obj):
        return ("record", obj.id) if isinstance(obj, Record) else None     # None = sérialisation normale

class DbUnpickler(pickle.Unpickler):
    def persistent_load(self, pid):
        kind, ident = pid
        if kind == "record":
            return DATABASE[ident]                                          # liste blanche stricte
        raise pickle.UnpicklingError(f"pid inconnu : {pid!r}")

buffer = io.BytesIO()
DbPickler(buffer).dump([Record(1), Record(2)])
buffer.seek(0)
print(DbUnpickler(buffer).load())
```

#### Désérialiseur **restreint** : `Unpickler.find_class`

```python
import builtins
import io
import pickle

SAFE_BUILTINS = {"range", "complex", "set", "frozenset", "slice"}


class RestrictedUnpickler(pickle.Unpickler):
    def find_class(self, module: str, name: str):
        if module == "builtins" and name in SAFE_BUILTINS:
            return getattr(builtins, name)
        raise pickle.UnpicklingError(f"global interdit : {module}.{name}")


def restricted_loads(data: bytes):
    return RestrictedUnpickler(io.BytesIO(data)).load()


print(restricted_loads(pickle.dumps({1, 2, 3})))                 # OK
try:
    restricted_loads(pickle.dumps(Demonstration()))               # 7.3 : refusé
except pickle.UnpicklingError as exc:
    print("refusé :", exc)
```

 **Limites.** Une liste blanche **stricte** réduit le risque mais **ne l'élimine pas** (déni de service par structures énormes, abus de classes autorisées dont l'état est manipulable). Pour des données de sources non fiables : **utiliser JSON**, pas pickle.

#### `PickleBuffer` et protocole 5 (hors-bande)

Permet d'**éviter les copies** de gros tampons (tableaux NumPy, `bytearray`) :

```python
import pickle

big = bytearray(b"x" * 10_000_000)
buffers: list[pickle.PickleBuffer] = []
payload = pickle.dumps(pickle.PickleBuffer(big), protocol=5, buffer_callback=buffers.append)
print(len(payload), len(buffers))                                # petit flux + 1 tampon livré à part
restored = pickle.loads(payload, buffers=buffers)                # fournir les mêmes tampons
```

`PickleBuffer.raw()` retourne une `memoryview` plate ; `release()` libère. Utile pour la mémoire partagée et `multiprocessing`.

#### Authentifier les pickles (HMAC) quand on **doit** en stocker

```python
import hashlib
import hmac
import pickle

TAG_SIZE = hashlib.sha256().digest_size              # 32


def dumps_signed(obj, key: bytes) -> bytes:
    payload = pickle.dumps(obj, protocol=pickle.HIGHEST_PROTOCOL)
    return hmac.new(key, payload, hashlib.sha256).digest() + payload


def loads_signed(blob: bytes, key: bytes):
    tag, payload = blob[:TAG_SIZE], blob[TAG_SIZE:]
    expected = hmac.new(key, payload, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected):
        raise ValueError("signature invalide : données altérées ou clé incorrecte")
    return pickle.loads(payload)                     # vérifier AVANT de désérialiser

KEY = b"cle-secrete-longue-et-aleatoire-.........."   # à stocker hors du code (variable d'environnement, coffre)
print(loads_signed(dumps_signed({"a": 1}, KEY), KEY))
```

Cela garantit que le flux **provient d'un détenteur de la clé** ; cela **ne protège pas** si la clé fuit, ni contre un flux signé légitimement mais malveillant.

#### `copyreg` : enregistrer un réducteur pour un type tiers

```python
import copyreg
import pickle

class Point3D:                                    # imaginons une classe qu'on ne peut pas modifier
    def __init__(self, x, y, z): self.x, self.y, self.z = x, y, z

def reduce_point(p: Point3D):
    return Point3D, (p.x, p.y, p.z)               # (callable, args)

copyreg.pickle(Point3D, reduce_point)
p = pickle.loads(pickle.dumps(Point3D(1, 2, 3)))
print(p.x, p.y, p.z)
```

#### `pickletools` : analyser/optimiser

```python
import pickle, pickletools
blob = pickle.dumps([1, "a", (2, 3)], protocol=4)
pickletools.dis(blob)                              # opcode par opcode : inspecter un pickle SANS le charger
smaller = pickletools.optimize(blob)               # supprime des PUT inutiles
```

`pickletools.dis` est le moyen **sûr** d'**examiner** un pickle suspect (il ne l'exécute pas).

#### Compatibilité : relire des pickles Python 2

```python
with open("ancien_py2.pkl", "rb") as handle:
    data = pickle.load(handle, encoding="latin1")        # ou encoding="bytes"
```

(Uniquement pour des fichiers de confiance.)

### Exemples pratiques

#### Cache disque simple et authentifié (mémoïsation durable)

```python
from __future__ import annotations

import hashlib
import hmac
import os
import pickle
from pathlib import Path

CACHE_DIR = Path(".cache")
KEY = os.environ.get("CACHE_HMAC_KEY", "").encode()          # obligatoire : jamais de clé par défaut en dur


def _path(name: str) -> Path:
    return CACHE_DIR / (hashlib.sha256(name.encode("utf-8")).hexdigest() + ".bin")


def cache_set(name: str, value) -> None:
    if not KEY:
        raise RuntimeError("CACHE_HMAC_KEY non définie")
    CACHE_DIR.mkdir(exist_ok=True, mode=0o700)
    payload = pickle.dumps(value, protocol=pickle.HIGHEST_PROTOCOL)
    tag = hmac.new(KEY, payload, hashlib.sha256).digest()
    temporary = _path(name).with_suffix(".tmp")
    temporary.write_bytes(tag + payload)
    temporary.replace(_path(name))


def cache_get(name: str, default=None):
    try:
        blob = _path(name).read_bytes()
    except FileNotFoundError:
        return default
    tag, payload = blob[:32], blob[32:]
    if not hmac.compare_digest(tag, hmac.new(KEY, payload, hashlib.sha256).digest()):
        _path(name).unlink(missing_ok=True)                  # cache corrompu ou falsifié : on l'oublie
        return default
    return pickle.loads(payload)
```

#### Copie profonde et pickle

`copy.deepcopy` utilise les mêmes protocoles de réduction (`__reduce_ex__`/`__deepcopy__`) : une classe picklable est généralement copiable en profondeur.

#### Passage d'objets entre processus

`multiprocessing`/`concurrent.futures.ProcessPoolExecutor` **picklent** arguments et résultats : fonctions de niveau module, objets picklables, et sous Windows/macOS (démarrage par `spawn`) la garde `if __name__ == "__main__":` est obligatoire (volet « Processus et commandes » (à venir)).

### Cas d'utilisation réels

Caches de calcul entre exécutions (données de confiance), persistance de modèles d'apprentissage automatique **de confiance** (vecteur d'attaque connu pour les modèles téléchargés), échanges entre processus Python, `shelve`, sessions serveur **internes** (jamais côté client), état de jeu local, objets scientifiques (NumPy, pandas `to_pickle`).

### Spécificités Windows

Fichiers **binaires** (`"rb"`/`"wb"`) obligatoires ; `multiprocessing` en mode `spawn` : fonctions/classes **importables**, garde `__main__` ; `PosixPath`/`WindowsPath` ne sont pas échangeables d'un OS à l'autre (utiliser `PurePath`/chaînes pour la portabilité) ; chemins dans les objets sérialisés dépendants de l'OS.

### Spécificités Linux

`fork` par défaut dans `multiprocessing` (moins de contraintes, mais risques avec les threads) ; pickles produits sous Linux relisibles sous Windows si les classes existent et si les chemins ne sont pas des objets spécifiques à l'OS ; permissions de fichiers de cache (`0o600`).

### Sécurité

1. **Règle absolue : ne jamais désérialiser de pickle non fiable** (réseau, téléversements, bases partagées, caches partagés, modèles téléchargés).
2. **Authentifier** (HMAC, signatures) **avant** `loads` ; clé hors du dépôt, rotation.
3. **`find_class` restreint** réduit la surface mais n'est pas une garantie.
4. **Stockage** : dossiers non modifiables par d'autres utilisateurs/processus ; droits `0o600`/`0o700`.
5. **Inspection sans exécution** : `pickletools.dis` (voire outils dédiés comme `fickling`, tiers).
6. **Alternatives sûres** pour échanger : JSON/MessagePack + validation de schéma.
7. **Modèles ML** : préférer des formats sans code exécutable (ex. `safetensors`) lorsqu'ils existent.
8. Les **sessions Web** ne doivent jamais être des pickles stockés côté client (cookies) sans signature solide — idéalement pas du tout.
9. **Déni de service** : un pickle peut allouer de la mémoire sans borne ; limiter la taille d'entrée.
10. **Mises à jour de classes** : une désérialisation peut appeler `__setstate__` d'objets complexes (effets de bord) : concevoir des classes sans effets dangereux.

### Performance

- Implémentation C (`_pickle`) rapide ; protocoles 4/5 plus compacts et rapides.
- `pickle.dump` en fichier évite la copie en mémoire ; gros tableaux : protocole 5 + hors-bande.
- Compression optionnelle : `gzip.open(..., "wb")` (le module [Compression](#compression--zlib-gzip-bz2-lzma)) — `pickle.dump(obj, gz)`.
- `pickletools.optimize` réduit légèrement la taille.
- Pour de grosses données tabulaires : Parquet/Feather ; pour des matrices : `numpy.save`/`joblib`.

### Alternatives

`json`/`msgpack`/`cbor` (échanges sûrs), `marshal` (interne à CPython, instable entre versions, non sûr), `shelve` (dictionnaire persistant **basé sur pickle**), `dill`/`cloudpickle` (plus de types, mêmes risques), `joblib` (NumPy), `sqlite3`, `parquet`, `protobuf`, `safetensors`.

### Comparaisons

| Critère | `pickle` | `json` | `marshal` | `shelve` |
|---|---|---|---|---|
| Sûr pour données non fiables | Non | Oui | Non | Non |
| Types Python | très riches | basiques | basiques + code | riches (pickle) |
| Interopérable | non | oui | non | non |
| Stable entre versions Python | globalement | oui | **non** | globalement |
| Lisible humainement | non | oui | non | non |

### Références officielles

**Références** : https://docs.python.org/3/library/pickle.html · https://docs.python.org/3/library/pickletools.html · https://docs.python.org/3/library/copyreg.html

## Module `struct` : données binaires

> **Note de vérification.** Rédigé à partir de la documentation officielle (https://docs.python.org/3/library/struct.html, https://docs.python.org/3/library/selectors.html, https://docs.python.org/3/library/select.html) telle que je la connais, sans relecture en ligne pendant la rédaction ; les exemples n'ont **pas été exécutés**. Points incertains marqués *(à vérifier)*.

### Présentation

`struct` convertit entre des **valeurs Python** (entiers, flottants, `bytes`) et des **structures binaires** (comme des `struct` du langage C) : c'est l'outil standard pour **encoder et décoder des formats binaires** — en-têtes de protocoles réseau (IP, TCP, UDP, DNS, ICMP), en-têtes de fichiers (PNG, WAV, pcap), échanges avec du matériel ou du C.

Le principe : une **chaîne de format** décrit la disposition des octets (ordre, tailles, types) ; `pack` produit des `bytes`, `unpack` les relit.

```python
import struct
data = struct.pack("!HBI", 8080, 7, 4_000_000_000)      # H=2 octets, B=1, I=4, ordre réseau
print(data.hex())                                        # 1f90 07 ee6b2800
print(struct.unpack("!HBI", data))                       # (8080, 7, 4000000000)
```

> `struct` **n'exécute jamais de code** à la lecture (contrairement à `pickle`) ; son risque principal est la **confiance accordée aux longueurs/offsets** lus dans les données.

### Objectif

Définir des formats binaires précis ; maîtriser **ordre des octets** (endianness), **tailles**, **alignement** ; analyser des en-têtes réseau et des formats de fichiers ; écrire des analyseurs **robustes** (vérification des bornes).

### Installation

Aucune (stdlib).

### Importation

```python
import struct
from struct import Struct, pack, unpack, calcsize
```

### Architecture et fonctionnement

#### Anatomie d'un format

`[préfixe d'ordre/taille/alignement] [compteur]caractère …`

```
"!HBI"   →  '!' : ordre réseau (big-endian), tailles standard, pas d'alignement
            'H' : unsigned short (2 octets)
            'B' : unsigned char (1 octet)
            'I' : unsigned int (4 octets)
```

#### Préfixes (ordre des octets, taille, alignement)

| Préfixe | Ordre | Tailles | Alignement | Usage |
|---|---|---|---|---|
| `@` (**défaut**) | **natif** | **natives** (dépend de la machine/compilateur) | **natif** (octets de remplissage insérés) | Interfaçage avec du C **sur la même machine** |
| `=` | natif | **standard** | aucun | rare |
| `<` | **little-endian** | standard | aucun | Formats de fichiers x86 (BMP, WAV, pcap natif, ELF LE) |
| `>` | **big-endian** | standard | aucun | Formats historiques, Java |
| `!` | **réseau** = big-endian | standard | aucun | **Protocoles réseau** |

 **Pour tout échange (réseau, fichier), toujours un préfixe explicite (`!`, `<`, `>`)**. Le défaut `@` dépend de l'architecture et **ajoute du remplissage** : `calcsize("@bi")` vaut 8 (octet + 3 de remplissage + entier) alors que `calcsize("<bi")` vaut 5.

#### Caractères de format

| Car. | Type C | Type Python | Taille standard | Remarques |
|---|---|---|---|---|
| `x` | octet de remplissage | — | 1 | consomme **aucune** valeur |
| `c` | `char` | `bytes` de longueur 1 | 1 | |
| `b` / `B` | `signed` / `unsigned char` | `int` | 1 | `B` : 0..255 |
| `?` | `_Bool` | `bool` | 1 | tout non-nul → `True` à la lecture |
| `h` / `H` | `short` | `int` | 2 | |
| `i` / `I` | `int` | `int` | 4 | |
| `l` / `L` | `long` | `int` | **4** (standard) | Attention natif : 8 octets sous Linux 64 bits, **4 sous Windows** |
| `q` / `Q` | `long long` | `int` | 8 | |
| `n` / `N` | `ssize_t` / `size_t` | `int` | — | **natif seulement** (`@`) |
| `e` | demi-précision (IEEE 754) | `float` | 2 | 3.6 |
| `f` | `float` | `float` | 4 | |
| `d` | `double` | `float` | 8 | |
| `s` | `char[]` | `bytes` | `n` octets | le **compteur est la longueur** (`16s`), pas une répétition |
| `p` | chaîne « Pascal » | `bytes` | `n` | 1er octet = longueur (≤ 255) |
| `P` | `void *` | `int` | — | **natif seulement** |

*(Des codes pour les nombres complexes — `F`, `D` — sont apparus dans les versions très récentes *(à vérifier)*.)*

**Compteurs** : `4H` = quatre `H` ; `4s` = **une** chaîne de 4 octets (≠ `4c`). **Alignement forcé** (natif) : `0H`, `0I`… ; `x` insère des octets de remplissage.

#### Exception

`struct.error` (sous-classe d'`Exception`) : format invalide, valeur hors plage (`'B' format requires 0 <= number <= 255`), type incorrect, taille de tampon inadaptée (`unpack requires a buffer of 4 bytes`), tampon trop petit pour `pack_into`.

### API complète et inventaire

| API | Signature | Rôle |
|---|---|---|
| `struct.pack` | `pack(format, v1, v2, …)` → `bytes` | Encode |
| `struct.pack_into` | `pack_into(format, buffer, offset, v1, v2, …)` → `None` | Encode **dans** un tampon modifiable |
| `struct.unpack` | `unpack(format, buffer)` → `tuple` | Décode (taille **exacte** requise) |
| `struct.unpack_from` | `unpack_from(format, /, buffer, offset=0)` → `tuple` | Décode **à partir d'un offset** (tampon plus grand accepté) |
| `struct.iter_unpack` | `iter_unpack(format, buffer)` → itérateur de `tuple` | Décode une **suite** de structures identiques (taille = multiple) |
| `struct.calcsize` | `calcsize(format)` → `int` | Taille en octets |
| `struct.Struct` | `Struct(format)` | Format **précompilé** : attributs `format`, `size` ; méthodes `pack`, `pack_into`, `unpack`, `unpack_from`, `iter_unpack` |
| `struct.error` | exception | |

### Explication individuelle de chaque API

#### `struct.pack(format, v1, v2, …)`

- **Paramètres.** `format` : `str` ; valeurs : **autant que de champs** (hors `x`) ; `bytes` pour `c`, `s`, `p` ; `int` pour les entiers (`bool` accepté) ; `float` pour `e/f/d`.
- **Retour.** `bytes`. **Exceptions.** `struct.error` (nombre ou type de valeurs incorrect, **valeur hors plage**).

```python
import struct

print(struct.pack("<I", 1))                 # b'\x01\x00\x00\x00'  little-endian
print(struct.pack(">I", 1))                 # b'\x00\x00\x00\x01'  big-endian
print(struct.pack("!H4sB", 8080, b"ab", 255))   # b'\x1f\x90ab\x00\x00\xff'  ('4s' complété par des octets nuls)
print(struct.pack("<8s", "Ada".encode("utf-8")))  # b'Ada\x00\x00\x00\x00\x00'
print(struct.pack("<e", 1.5), struct.pack("<f", 1.5), struct.pack("<d", 1.5))
```

**Erreurs fréquentes.**
- `struct.pack("<B", 256)` → `struct.error: 'B' format requires 0 <= number <= 255` (pas de dépassement silencieux).
- Passer une **`str`** à `s`/`c` (`struct.error: argument for 's' must be a bytes object`) : encoder d'abord.
- Une chaîne **trop longue** pour `Ns` est **tronquée silencieusement** ; trop courte : complétée de zéros.
- Oublier le préfixe d'ordre (`@` par défaut) : résultat dépendant de la machine.

#### `struct.unpack(format, buffer)` — retourne **toujours un tuple**

- `buffer` : `bytes`/`bytearray`/`memoryview`. Sa taille doit **valoir exactement** `calcsize(format)` (`struct.error` sinon).

```python
(port,) = struct.unpack("!H", b"\x1f\x90")            # tuple à 1 élément : désempaqueter avec (x,)
src, dst, length = struct.unpack("!HHH", b"\x1f\x90\x00\x50\x00\x1c")
name, = struct.unpack("<8s", b"Ada\x00\x00\x00\x00\x00")
print(port, name.split(b"\x00", 1)[0].decode("utf-8"))   # chaîne C : couper au premier octet nul
try:
    struct.unpack("<I", b"\x00\x01")
except struct.error as exc:
    print(exc)                                        # unpack requires a buffer of 4 bytes
```

**Erreurs fréquentes.** `x = struct.unpack("!H", b)` puis utiliser `x` comme un entier (c'est un tuple) ; fournir un tampon plus long (utiliser `unpack_from`) ; oublier de décoder les `bytes` en `str`.

#### `struct.unpack_from(format, /, buffer, offset=0)`

Décode **à partir de `offset`** sans exiger que le tampon ait exactement la bonne taille (il doit seulement contenir assez d'octets) : indispensable pour analyser des **en-têtes suivis de données** sans copier.

```python
import struct

packet = b"\x00\x0a" + b"\x1f\x90\x00\x50" + b"CHARGE-UTILE"
(version,) = struct.unpack_from("!H", packet, 0)
sport, dport = struct.unpack_from("!HH", packet, 2)
payload = packet[6:]
print(version, sport, dport, payload)

view = memoryview(packet)                               # évite les copies sur de gros tampons
print(struct.unpack_from("!HH", view, 2))
```

`struct.error` si `offset + taille` dépasse le tampon : **c'est un contrôle de borne utile** (voir 12).

#### `struct.pack_into(format, buffer, offset, v1, …)`

Écrit dans un tampon **modifiable** (`bytearray`, `memoryview` d'un `bytearray`, `mmap`) : évite d'allouer des `bytes` intermédiaires.

```python
buffer = bytearray(16)
struct.pack_into("!HH", buffer, 0, 8080, 80)
struct.pack_into("!I", buffer, 4, 123456)
print(buffer.hex())
```

`struct.error` si le tampon est trop petit ; `TypeError` si le tampon est immuable (`bytes`).

#### `struct.iter_unpack(format, buffer)` (3.4)

Itère sur des structures **identiques et contiguës** ; la taille du tampon doit être un **multiple** de la taille du format.

```python
records = struct.pack("<HH", 1, 10) + struct.pack("<HH", 2, 20) + struct.pack("<HH", 3, 30)
for identifier, value in struct.iter_unpack("<HH", records):
    print(identifier, value)
```

#### `struct.calcsize(format)`

Taille (octets) d'une structure, **avec** le remplissage selon le préfixe.

```python
print(struct.calcsize("!HBI"), struct.calcsize("<bi"), struct.calcsize("@bi"), struct.calcsize("=bq"), struct.calcsize("@bq"))
# 7 5 8 9 16   (valeurs de '@' : Linux/Windows x86-64)
print(struct.calcsize("@l"), struct.calcsize("<l"))      # 8 (Linux 64 bits) / 4 (Windows) ; puis 4
```

#### `struct.Struct(format)` — formats **précompilés**

Compile le format **une fois** : plus rapide si utilisé souvent, et regroupe format + taille.

```python
import struct

HEADER = struct.Struct("!BBHHHBBH4s4s")          # en-tête IPv4 (20 octets)
print(HEADER.format, HEADER.size)                # '!BBHHHBBH4s4s' 20
fields = HEADER.unpack_from(b"\x45\x00\x00\x28" + bytes(16), 0)
packed = HEADER.pack(0x45, 0, 40, 0, 0x4000, 64, 6, 0, b"\xc0\x00\x02\x01", b"\xc6\x33\x64\x01")
```

Méthodes : `pack`, `pack_into(buffer, offset, *values)`, `unpack`, `unpack_from(buffer, offset=0)`, `iter_unpack`. Attributs : `format` (`str`), `size` (`int`). Le module met aussi en cache les formats utilisés par les fonctions du module, mais une constante `Struct` au niveau du module est plus lisible et explicite.

#### Opérations sur les bits (hors `struct`, indispensables)

`struct` n'a pas de champs de bits : utiliser masques et décalages.

```python
version_ihl = 0x45
version = version_ihl >> 4                   # 4
ihl_words = version_ihl & 0x0F               # 5 → en-tête de 20 octets
header_length = ihl_words * 4

flags_fragment = 0x4000
flags = flags_fragment >> 13                 # 0b010 : DF (Don't Fragment)
fragment_offset = flags_fragment & 0x1FFF
print(version, header_length, flags, fragment_offset)

# Conversions simples d'entiers (alternative à struct)
print(int.from_bytes(b"\x1f\x90", "big"), (8080).to_bytes(2, "big"))
```

### Exemples pratiques

#### Analyser un en-tête IPv4 (avec contrôles de bornes et checksum)

```python
from __future__ import annotations

import ipaddress
import socket
import struct

IPV4_HEADER = struct.Struct("!BBHHHBBH4s4s")


def internet_checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\x00"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def parse_ipv4(packet: bytes) -> dict:
    if len(packet) < IPV4_HEADER.size:
        raise ValueError("paquet trop court")
    (version_ihl, tos, total_length, identification, flags_fragment,
     ttl, protocol, checksum, source, destination) = IPV4_HEADER.unpack_from(packet, 0)
    version, header_length = version_ihl >> 4, (version_ihl & 0x0F) * 4
    if version != 4:
        raise ValueError(f"version IP inattendue : {version}")
    if header_length < IPV4_HEADER.size or header_length > len(packet):
        raise ValueError("longueur d'en-tête invalide")          # ne jamais faire confiance à IHL
    if total_length < header_length or total_length > len(packet):
        raise ValueError("longueur totale incohérente")
    return {
        "version": version, "header_length": header_length, "tos": tos, "total_length": total_length,
        "id": identification, "dont_fragment": bool(flags_fragment & 0x4000),
        "more_fragments": bool(flags_fragment & 0x2000), "fragment_offset": (flags_fragment & 0x1FFF) * 8,
        "ttl": ttl, "protocol": protocol,
        "checksum_ok": internet_checksum(packet[:header_length]) == 0,
        "source": ipaddress.IPv4Address(source), "destination": ipaddress.IPv4Address(destination),
        "payload": packet[header_length:total_length],
    }


def build_ipv4(source: str, destination: str, payload: bytes, protocol: int = 17, ttl: int = 64) -> bytes:
    header = IPV4_HEADER.pack(0x45, 0, 20 + len(payload), 0x1234, 0x4000, ttl, protocol, 0,
                              socket.inet_aton(source), socket.inet_aton(destination))
    checksum = internet_checksum(header)
    return header[:10] + struct.pack("!H", checksum) + header[12:] + payload


if __name__ == "__main__":
    datagram = build_ipv4("192.0.2.1", "198.51.100.7", b"bonjour")          # adresses de documentation
    info = parse_ipv4(datagram)
    print({key: value for key, value in info.items() if key != "payload"}, info["payload"])
```

#### TCP, UDP et Ethernet

```python
import struct

ETHERNET = struct.Struct("!6s6sH")
UDP = struct.Struct("!HHHH")
TCP = struct.Struct("!HHIIBBHHH")                    # 20 octets
TCP_FLAGS = {0x01: "FIN", 0x02: "SYN", 0x04: "RST", 0x08: "PSH", 0x10: "ACK", 0x20: "URG"}


def mac(raw: bytes) -> str:
    return ":".join(f"{byte:02x}" for byte in raw)


def parse_ethernet(frame: bytes):
    destination, source, ethertype = ETHERNET.unpack_from(frame, 0)
    return mac(destination), mac(source), ethertype, frame[ETHERNET.size:]          # 0x0800 IPv4 ; 0x86DD IPv6 ; 0x0806 ARP


def parse_tcp(segment: bytes) -> dict:
    sport, dport, seq, ack, offset_reserved, flags, window, checksum, urgent = TCP.unpack_from(segment, 0)
    data_offset = (offset_reserved >> 4) * 4
    if data_offset < TCP.size or data_offset > len(segment):
        raise ValueError("décalage de données TCP invalide")
    return {"sport": sport, "dport": dport, "seq": seq, "ack": ack, "window": window,
            "flags": [name for bit, name in TCP_FLAGS.items() if flags & bit], "payload": segment[data_offset:]}


def parse_udp(datagram: bytes) -> dict:
    sport, dport, length, checksum = UDP.unpack_from(datagram, 0)
    if length < UDP.size or length > len(datagram):
        raise ValueError("longueur UDP invalide")
    return {"sport": sport, "dport": dport, "payload": datagram[UDP.size:length]}
```

#### En-tête DNS (requête)

```python
import struct

DNS_HEADER = struct.Struct("!6H")        # id, flags, qdcount, ancount, nscount, arcount


def build_dns_query(name: str, query_id: int = 0x1234, qtype: int = 1) -> bytes:
    header = DNS_HEADER.pack(query_id, 0x0100, 1, 0, 0, 0)          # RD (récursion souhaitée)
    labels = b"".join(bytes([len(label)]) + label.encode("ascii") for label in name.rstrip(".").split("."))
    return header + labels + b"\x00" + struct.pack("!HH", qtype, 1)  # QTYPE (1=A), QCLASS (1=IN)
```

(`dnspython`, volet « Bibliothèques réseau externes » (à venir), gère l'ensemble de DNS ; ceci illustre la structure binaire.)

#### Lire un PNG : signature, blocs, CRC, IHDR

```python
from __future__ import annotations

import struct
import zlib
from collections.abc import Iterator

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_CHUNK = 64 * 1024 * 1024


def read_png_chunks(path: str) -> Iterator[tuple[str, bytes]]:
    with open(path, "rb") as handle:
        if handle.read(8) != PNG_SIGNATURE:
            raise ValueError("ce n'est pas un PNG")
        while True:
            header = handle.read(8)
            if len(header) < 8:
                raise ValueError("fichier tronqué (pas de bloc IEND)")
            length, chunk_type = struct.unpack("!I4s", header)
            if length > MAX_CHUNK:
                raise ValueError(f"bloc trop grand : {length}")
            data = handle.read(length)
            crc_bytes = handle.read(4)
            if len(data) != length or len(crc_bytes) != 4:
                raise ValueError("bloc tronqué")
            (crc,) = struct.unpack("!I", crc_bytes)
            if zlib.crc32(chunk_type + data) & 0xFFFFFFFF != crc:
                raise ValueError(f"CRC invalide pour {chunk_type!r}")
            yield chunk_type.decode("ascii"), data
            if chunk_type == b"IEND":
                return


for kind, data in read_png_chunks("image.png"):
    if kind == "IHDR":
        width, height, depth, color_type, compression, filter_method, interlace = struct.unpack("!IIBBBBB", data)
        print(f"{width}x{height}, profondeur {depth}, type de couleur {color_type}, entrelacement {interlace}")
```

#### Lire un fichier pcap (capture réseau classique)

```python
from __future__ import annotations

import struct
from collections.abc import Iterator

MAX_PACKET = 262_144


def read_pcap(path: str) -> Iterator[tuple[float, int, int, bytes]]:
    """Itère sur (horodatage, octets capturés, octets d'origine, données). pcapng n'est pas géré."""
    with open(path, "rb") as handle:
        header = handle.read(24)
        if len(header) < 24:
            raise ValueError("en-tête pcap tronqué")
        (magic,) = struct.unpack("<I", header[:4])
        if magic in (0xA1B2C3D4, 0xA1B23C4D):
            endian = "<"
        elif magic in (0xD4C3B2A1, 0x4D3CB2A1):
            endian = ">"
        else:
            raise ValueError("format non reconnu (pcapng ?)")
        nanoseconds = magic in (0xA1B23C4D, 0x4D3CB2A1)
        _, major, minor, _, _, snaplen, linktype = struct.unpack(endian + "IHHiIII", header)
        record = struct.Struct(endian + "IIII")
        while raw := handle.read(record.size):
            if len(raw) < record.size:
                raise ValueError("en-tête de paquet tronqué")
            seconds, fraction, captured, original = record.unpack(raw)
            if captured > MAX_PACKET:
                raise ValueError("longueur de paquet aberrante")
            data = handle.read(captured)
            if len(data) < captured:
                raise ValueError("paquet tronqué")
            yield seconds + fraction / (1e9 if nanoseconds else 1e6), captured, original, data
```

#### Analyseur TLV (type-longueur-valeur) robuste

```python
import struct

TLV_HEADER = struct.Struct("!BH")                        # type (1 octet), longueur (2 octets)


def parse_tlv(data: bytes, max_items: int = 1000) -> list[tuple[int, bytes]]:
    offset, items = 0, []
    while offset < len(data):
        if len(items) >= max_items:
            raise ValueError("trop d'éléments")
        if len(data) - offset < TLV_HEADER.size:
            raise ValueError("en-tête TLV tronqué")
        kind, length = TLV_HEADER.unpack_from(data, offset)
        offset += TLV_HEADER.size
        if length > len(data) - offset:                  # vérifier AVANT d'extraire
            raise ValueError("valeur tronquée")
        items.append((kind, data[offset:offset + length]))
        offset += length
    return items


def build_tlv(items: list[tuple[int, bytes]]) -> bytes:
    return b"".join(TLV_HEADER.pack(kind, len(value)) + value for kind, value in items)


assert parse_tlv(build_tlv([(1, b"abc"), (2, b""), (3, b"\x00\x01")])) == [(1, b"abc"), (2, b""), (3, b"\x00\x01")]
```

### Cas d'utilisation réels

Analyse de paquets (avec `socket` brut, `scapy`, pcap), construction de requêtes ICMP/DNS, formats de fichiers (PNG, WAV, BMP, ZIP, ELF), protocoles série/IoT, échanges avec des bibliothèques C, enregistrement binaire compact de données, tests de protocoles.

### Spécificités Windows

`@l`/`@L` = 4 octets (modèle de données LLP64) contre 8 sous Linux/macOS 64 bits ; alignement natif selon l'ABI MSVC ; `long double` non supporté ; fichiers binaires : toujours ouvrir en `"rb"`/`"wb"` ; ordre natif x86/ARM = little-endian.

### Spécificités Linux

Natif 64 bits : `l` = 8 octets ; formats réseau avec `!` ; structures noyau (`struct sockaddr`, `struct ifreq`, `ioctl`) : utiliser le préfixe **`@`** (natif) avec soin, car la disposition suit l'ABI C de la machine ; sur machines big-endian (IBM s390x, certains PowerPC) l'ordre natif diffère : un format sans préfixe explicite n'est **pas portable**.

### Sécurité

1. **Ne pas faire confiance aux longueurs/offsets lus** : vérifier `offset + length <= len(tampon)` **avant** de découper ou d'allouer ([Analyser un en-tête IPv4 (avec contrôles de bornes et checksum)](#analyser-un-en-tête-ipv4-avec-contrôles-de-bornes-et-checksum), [Analyseur TLV (type-longueur-valeur) robuste](#analyseur-tlv-type-longueur-valeur-robuste)) ; limiter les tailles annoncées (`MAX_CHUNK`) ; limiter le **nombre d'éléments** (boucles infinies / DoS).
2. **Ordre des octets** erroné → mauvaise interprétation silencieuse ; utiliser un préfixe explicite et des tests avec des **vecteurs connus**.
3. **Validation des plages** : un entier non signé décodé peut dépasser des bornes métier (index, tailles) → valider.
4. **Chaînes** : `s` n'est pas terminé par un nul ; borner/décoder avec `errors="strict"` ou `"replace"` ; attention aux octets nuls incorporés (injection dans des chemins, journaux).
5. **Somme de contrôle ≠ authentification** : CRC/checksum ne protègent pas contre une altération volontaire (utiliser HMAC, volet « Cryptographie et sécurité » (à venir)).
6. **Capture/analyse de paquets** : uniquement sur des réseaux et données dont vous avez l'**autorisation** ; données personnelles (RGPD).
7. **Désérialisation de structures C** : jamais de pointeurs ni d'adresses lus puis déréférencés (`ctypes`) sans validation.
8. **Fuzzing** : tester les analyseurs avec des entrées tronquées/aléatoires ; une exception **attendue** (`ValueError`) doit être la seule issue.

### Performance

- Précompiler avec `Struct` ; utiliser **`unpack_from`** avec `memoryview` pour éviter les copies ; `pack_into` dans un `bytearray` pré-alloué.
- `iter_unpack` pour des tableaux de structures ; pour des **millions d'éléments** : `numpy.frombuffer` avec `dtype` structuré, ou `array.array`.
- Éviter de concaténer des `bytes` en boucle (`b"".join`).
- Les opérations `struct` sont écrites en C : peu de gain à tenter de les contourner ; le coût est dans la boucle Python.

### Alternatives

| Besoin | Outil |
|---|---|
| Structures C déclaratives, interfaçage avec bibliothèques natives | `ctypes.Structure`, `ctypes.BigEndianStructure` |
| Analyse **déclarative** de formats | `construct`, `kaitaistruct` |
| Tableaux numériques volumineux | `numpy` (`frombuffer`, `dtype`), `array` |
| Champs de bits | `bitstruct`, `bitarray` |
| Entier ↔ octets | `int.from_bytes` / `int.to_bytes` |
| Sérialisation interopérable | Protocol Buffers, MessagePack, CBOR, JSON |
| Paquets réseau | `scapy`, `dpkt`, `pyshark` (volet « Bibliothèques réseau externes » (à venir)) |

### Comparaisons

| Critère | `struct` | `ctypes.Structure` | `construct` |
|---|---|---|---|
| Style | chaîne de format | classes avec types | DSL déclaratif |
| Champs imbriqués/variables | manuel | partiel | **natif** |
| Dépendance | aucune | aucune | tierce |
| Vitesse | très bonne | bonne | plus lente |

| Préfixe | Cas |
|---|---|
| `!` ou `>` | protocoles réseau |
| `<` | fichiers/matériel little-endian |
| `@` | interfaçage C **local** uniquement |

### Références officielles

**Références** : https://docs.python.org/3/library/struct.html · RFC 791 (IPv4), RFC 793/9293 (TCP), RFC 768 (UDP), RFC 1035 (DNS), https://www.w3.org/TR/PNG/ · https://wiki.wireshark.org/Development/LibpcapFileFormat

## Module `uuid` : identifiants uniques

### Présentation

Un **UUID** (*Universally Unique Identifier*, RFC 9562 — ex RFC 4122) est un identifiant de **128 bits** conçu pour être **unique sans coordination centrale** : on peut en générer sur n'importe quelle machine, à tout moment, avec une probabilité de collision négligeable. Notation canonique : 32 chiffres hexadécimaux en 5 groupes `8-4-4-4-12`.

```
f47ac10b-58cc-4372-a567-0e02b2c3d479
              ^        ^
   version (4)         variante (a = 10xx)
```

Le module `uuid` crée, analyse et manipule des UUID (versions 1, 3, 4, 5 ; 6, 7, 8 dans les versions très récentes *(à vérifier : 3.14)*).

### Objectif

Choisir la **bonne version** selon le besoin (aléatoire, déterministe par nom, ordonnée par temps) ; manipuler UUID (analyse, formats, octets, entiers) ; stocker efficacement ; connaître les **implications de sécurité et de vie privée** (v1 divulgue MAC et heure ; un UUID n'est pas un secret).

### Installation

Aucune (stdlib). Compléments : `uuid_utils` (UUID v6/v7 rapides avant 3.14), `python-ulid`, `ksuid`, `nanoid`.

### Importation

```python
import uuid
from uuid import UUID, uuid4
```

### Architecture et fonctionnement

#### Structure d'un UUID

| Champ | Bits | Contenu |
|---|---|---|
| `time_low` | 32 | début du timestamp (v1) / aléa |
| `time_mid` | 16 | |
| `time_hi_version` | 16 | **4 bits de version** + 12 bits |
| `clock_seq_hi_variant` | 8 | **bits de variante** (`10` = RFC) + séquence d'horloge |
| `clock_seq_low` | 8 | |
| `node` | 48 | adresse MAC (v1) / aléa |

`version` : nombre 1–8 (premier chiffre du 3ᵉ groupe) ; `variant` : `uuid.RFC_4122` pour les UUID standards.

#### Versions

| Version | Principe | Déterministe ? | Ordonné par temps ? | Fuite d'information | Usage |
|---|---|---|---|---|---|
| **1** | Horodatage (100 ns depuis 1582) + horloge + **adresse MAC** | non | **partiellement** (champs de temps mélangés) | **MAC + heure de création** | Historique ; à éviter pour des identifiants publics |
| **3** | **MD5** de (espace de noms + nom) | **oui** | non | dérivable du nom | Identifiants déterministes (hérité) |
| **4** | **122 bits aléatoires** (`os.urandom`) | non | non | aucune | **Identifiant par défaut** |
| **5** | **SHA-1** de (espace de noms + nom) | **oui** | non | dérivable du nom | Identifiants **déterministes** (préférer à v3) |
| 6 | v1 **réordonné** (temps en tête) | non | **oui** | MAC (comme v1) | Migration de v1 *(3.14)* |
| **7** | **Horodatage Unix ms** + aléa | non | **oui** | heure de création | **Clés primaires indexées** *(3.14 ; avant : implémentation manuelle ou `uuid_utils`)* |
| 8 | **Format libre** défini par l'application | selon | selon | selon | Cas particuliers *(3.14)* |

#### Collisions

Pour un UUID v4 (122 bits aléatoires), il faudrait générer ~2,7 × 10¹⁸ identifiants pour atteindre 50 % de chances de collision : **négligeable** si le générateur d'aléa est sain (`os.urandom` de l'OS).

#### Espaces de noms prédéfinis (v3/v5)

`uuid.NAMESPACE_DNS`, `NAMESPACE_URL`, `NAMESPACE_OID`, `NAMESPACE_X500` : UUID fixes ; on peut **créer son propre espace de noms** (un UUID v4 constant).

#### Exceptions

`ValueError` : texte invalide (`badly formed hexadecimal UUID string`), plusieurs arguments contradictoires au constructeur, valeur hors plage (`int` < 0 ou ≥ 2¹²⁸), version invalide, `bytes` de longueur ≠ 16 ; `TypeError` : argument de mauvais type (ex. `uuid5` avec un `namespace` non `UUID`, ou un nom non `str`/`bytes` selon version) ; `AttributeError` : tentative de modification (les UUID sont **immuables**).

### API complète et inventaire

#### Constructeur `uuid.UUID`

`UUID(hex=None, bytes=None, bytes_le=None, fields=None, int=None, version=None, *, is_safe=SafeUUID.unknown)` — **un seul** des arguments `hex`, `bytes`, `bytes_le`, `fields`, `int` doit être fourni.

| Argument | Forme acceptée |
|---|---|
| `hex` | `str` : avec ou sans tirets, accolades `{…}`, préfixe `urn:uuid:` |
| `bytes` | 16 octets, **ordre réseau** (big-endian) |
| `bytes_le` | 16 octets, **ordre « Microsoft »** (trois premiers champs en little-endian) |
| `fields` | tuple de 6 entiers `(time_low, time_mid, time_hi_version, clock_seq_hi_variant, clock_seq_low, node)` |
| `int` | entier de 0 à 2¹²⁸ − 1 |
| `version` | force les bits de **version** (1–5/8) et de variante RFC |
| `is_safe` | `SafeUUID.safe` / `unsafe` / `unknown` (génération multi-processus sûre ?) |

#### Attributs de `UUID`

`bytes`, `bytes_le`, `fields`, `hex`, `int`, `urn`, `variant`, `version` (`None` si variante non RFC), `time_low`, `time_mid`, `time_hi_version`, `clock_seq_hi_variant`, `clock_seq_low`, `time` (timestamp 60 bits — significatif pour v1/v6 ; évolue pour v7 en 3.14 *(à vérifier)*), `clock_seq`, `node`, `is_safe`.
Opérations : `str(u)` (forme canonique), `repr(u)` (`UUID('…')`), `int(u)`, `hash(u)`, comparaisons `==`, `<`, tri, immuabilité.

#### Fonctions et constantes du module

| API | Rôle |
|---|---|
| `uuid.uuid1(node=None, clock_seq=None)` | UUID v1 (MAC + heure) |
| `uuid.uuid3(namespace, name)` | UUID v3 (MD5) |
| `uuid.uuid4()` | UUID v4 (aléatoire) |
| `uuid.uuid5(namespace, name)` | UUID v5 (SHA-1) |
| `uuid.uuid6(node=None, clock_seq=None)` | UUID v6 *(3.14, à vérifier)* |
| `uuid.uuid7()` | UUID v7 *(3.14, à vérifier)* |
| `uuid.uuid8(a=None, b=None, c=None)` | UUID v8 *(3.14, à vérifier)* |
| `uuid.getnode()` | Entier de 48 bits : adresse MAC (ou aléatoire) |
| `NAMESPACE_DNS`, `NAMESPACE_URL`, `NAMESPACE_OID`, `NAMESPACE_X500` | Espaces de noms |
| `RESERVED_NCS`, `RFC_4122`, `RESERVED_MICROSOFT`, `RESERVED_FUTURE` | Valeurs de `variant` |
| `uuid.NIL`, `uuid.MAX` | UUID tout à 0 / tout à 1 *(3.14, à vérifier)* |
| `uuid.SafeUUID` | Énumération : `safe`, `unsafe`, `unknown` |
| `python -m uuid` | Ligne de commande *(3.12+/3.14, à vérifier)* |

### Explication individuelle de chaque API

#### `uuid.uuid4()`

**UUID aléatoire** (122 bits d'aléa issus de `os.urandom`) : le **choix par défaut** pour un identifiant unique **sans signification**.

```python
import uuid

identifier = uuid.uuid4()
print(identifier)                      # f47ac10b-58cc-4372-a567-0e02b2c3d479 (valeur différente à chaque appel)
print(identifier.version, identifier.variant)      # 4 specified in RFC 4122
print(str(identifier), identifier.hex, identifier.urn)
print(len(identifier.bytes), identifier.int.bit_length() <= 128)
```

#### `uuid.uuid5(namespace, name)` et `uuid.uuid3(namespace, name)`

UUID **déterministes** : le même couple `(espace de noms, nom)` produit toujours le **même** UUID. Utile pour l'**idempotence** (identifiant stable dérivé d'une URL, d'un e-mail normalisé, d'un chemin).

```python
import uuid

print(uuid.uuid5(uuid.NAMESPACE_DNS, "python.org"))       # 886313e1-3b8a-5372-9b90-0c9aee199e5d
print(uuid.uuid3(uuid.NAMESPACE_DNS, "python.org"))       # 6fa459ea-ee8a-3ca4-894e-db77e160355e
assert uuid.uuid5(uuid.NAMESPACE_URL, "https://example.org/a") == uuid.uuid5(uuid.NAMESPACE_URL, "https://example.org/a")

MY_NAMESPACE = uuid.UUID("c0a8a0f0-5b6e-4c3a-9f55-2d1c7b3e8a10")      # espace de noms PROPRE (un UUID v4 fixe, généré une fois)
def stable_id(entity: str, key: str) -> uuid.UUID:
    return uuid.uuid5(MY_NAMESPACE, f"{entity}:{key}")

print(stable_id("client", "ada@example.org"))
```

- `namespace` : un objet `UUID` ; `name` : `str` (encodée en UTF-8) — `TypeError` sinon (selon version, `bytes` accepté depuis 3.12 *(à vérifier)*).
- **Préférer v5 à v3** (SHA-1 vs MD5 ; les deux sont cryptographiquement faibles mais l'usage ici n'est pas cryptographique).
- **Normaliser** le nom avant (`strip().lower()` pour un e-mail…) : « Ada » ≠ « ada » → UUID différents.
- **Prédictible/énumérable** : quiconque connaît l'espace de noms et devine le nom retrouve l'UUID : ne pas l'employer pour masquer des données ni comme jeton d'accès.

#### `uuid.uuid1(node=None, clock_seq=None)`

UUID basé sur l'**heure** et l'**adresse MAC** (`node`, entier 48 bits ; défaut `getnode()`) et une séquence d'horloge.

```python
import datetime
import uuid

u = uuid.uuid1()
print(u, u.version, hex(u.node))
epoch_gregorian = datetime.datetime(1582, 10, 15)
created = epoch_gregorian + datetime.timedelta(microseconds=u.time // 10)    # `time` en pas de 100 ns
print("créé à (UTC naïf) :", created)
```

 **Divulgue l'adresse MAC de la machine et l'heure de création** ; peu aléatoire → **devinable** ; à éviter pour des identifiants exposés. `uuid1` utilise `libuuid` (`uuid_generate_time_safe`) quand disponible, ce qui améliore l'unicité **multi-processus** (`is_safe == SafeUUID.safe`).

#### `uuid.getnode()`

Retourne un **entier de 48 bits** : l'adresse MAC de l'**une** des interfaces. Si aucune n'est trouvée, génère une valeur **aléatoire** (bit de multidiffusion à 1). Le premier appel peut être **lent** (appel de commandes système selon version/OS) ; résultat **mis en cache**.

```python
import uuid
node = uuid.getnode()
print(f"{node:012x}", "(aléatoire)" if (node >> 40) & 1 else "(matériel)")
```

 La MAC est un identifiant **stable** de machine : vie privée ; **pas fiable** (conteneurs, VM, cartes virtuelles, MAC aléatoires). Ne pas s'en servir pour licences/authentification.

#### Le constructeur `UUID` : analyse et conversions

```python
import uuid

u = uuid.UUID("12345678-1234-5678-1234-567812345678")
print(u.hex)                                   # 12345678123456781234567812345678
print(uuid.UUID("{12345678-1234-5678-1234-567812345678}") == u)
print(uuid.UUID("urn:uuid:12345678-1234-5678-1234-567812345678") == u)
print(uuid.UUID(hex="12345678123456781234567812345678") == u)
print(uuid.UUID(bytes=u.bytes) == u, uuid.UUID(int=u.int) == u, uuid.UUID(fields=u.fields) == u)

# Format Microsoft (« GUID » : les trois premiers champs en little-endian)
guid = uuid.UUID(bytes_le=u.bytes_le)
print(guid == u, u.bytes.hex(), u.bytes_le.hex())

try:
    uuid.UUID("pas-un-uuid")
except ValueError as exc:
    print("invalide :", exc)
```

**Validation d'une entrée** (à utiliser côté API) :

```python
import uuid

def parse_uuid(text: str, *, version: int | None = 4) -> uuid.UUID:
    try:
        parsed = uuid.UUID(text)
    except (ValueError, AttributeError, TypeError) as exc:
        raise ValueError("identifiant invalide") from exc
    if str(parsed) != text.lower():                          # refuse accolades, urn:, absence de tirets (forme canonique exigée)
        raise ValueError("forme non canonique")
    if version is not None and parsed.version != version:
        raise ValueError(f"UUID de version {parsed.version} reçu, version {version} attendue")
    return parsed
```

#### Attributs : `version`, `variant`, `fields`, `time`, `node`, `bytes`, `int`, `urn`, `is_safe`

```python
import uuid

u = uuid.uuid4()
print(u.version)                         # 4
print(u.variant == uuid.RFC_4122)        # True
print(u.fields)                          # (time_low, time_mid, time_hi_version, clock_seq_hi_variant, clock_seq_low, node)
print(u.is_safe)                         # SafeUUID.unknown (v4 : sans objet)
print(u.bytes.hex() == u.hex)            # True
print(u.urn)                             # urn:uuid:...
```

- Les UUID sont **comparables** et **triables** (ordre sur l'entier 128 bits) ; **immuables** ; **hachables** (clé de `dict`/`set`).
- `u.version` est `None` si la variante n'est pas RFC 4122.

#### UUID **ordonnés par temps** (v7) : stockage et index

Les clés primaires **aléatoires** (v4) **fragmentent** les index B-tree (insertions dispersées). Les UUID **v7** (horodatage Unix en millisecondes en tête) sont **croissants**, donc plus **adaptés aux index** tout en restant uniques.

```python
import uuid

if hasattr(uuid, "uuid7"):                                   # Python 3.14+ (à vérifier)
    new_id = uuid.uuid7()
else:
    import os, time

    def uuid7_manual() -> uuid.UUID:
        """UUID v7 minimal : 48 bits ms | 4 bits version | 12 bits aléa | 2 bits variante | 62 bits aléa."""
        milliseconds = time.time_ns() // 1_000_000
        randomness = int.from_bytes(os.urandom(10), "big")      # 80 bits ; on en utilise 74
        value = (milliseconds & ((1 << 48) - 1)) << 80
        value |= 0x7 << 76
        value |= ((randomness >> 62) & 0xFFF) << 64
        value |= 0b10 << 62
        value |= randomness & ((1 << 62) - 1)
        return uuid.UUID(int=value)

    new_id = uuid7_manual()
print(new_id, new_id.version)
print("horodatage (ms) :", new_id.int >> 80)
```

 Cette version manuelle **n'assure pas la monotonie stricte** à l'intérieur d'une même milliseconde (l'RFC propose des compteurs). Pour la production avant 3.14 : `uuid_utils`/`uuid7`. v7 **révèle l'heure de création** (ms).

#### Stockage et formats

| Contexte | Recommandation |
|---|---|
| **PostgreSQL** | type natif `uuid` (16 octets) |
| **MySQL/MariaDB** | `BINARY(16)` (`u.bytes`) — évite les 36 octets de `CHAR(36)` ; fonctions `UUID_TO_BIN`/`BIN_TO_UUID` (MySQL 8) |
| **SQLite** | `BLOB` 16 octets (`u.bytes`) ou `TEXT` (36) pour la lisibilité |
| **JSON/HTTP** | chaîne canonique minuscule `str(u)` (`json` ne sait pas sérialiser `UUID` : `default=str`) |
| **MongoDB** | type binaire UUID (attention à la représentation héritée *legacy*) |
| **Interop .NET/Windows** | `bytes_le` pour les GUID |
| **URL courtes** | `base64.urlsafe_b64encode(u.bytes).rstrip(b"=")` (22 caractères) |

```python
import base64
import json
import uuid

u = uuid.uuid4()
short = base64.urlsafe_b64encode(u.bytes).rstrip(b"=").decode("ascii")
restored = uuid.UUID(bytes=base64.urlsafe_b64decode(short + "=="))
assert restored == u
print(short, json.dumps({"id": u}, default=str))
```

#### Constantes de variante et espaces de noms

`uuid.RFC_4122` (UUID standard), `RESERVED_NCS` (rétro-compatibilité NCS), `RESERVED_MICROSOFT` (GUID anciens), `RESERVED_FUTURE`. `NAMESPACE_DNS`/`URL`/`OID`/`X500` : voir [`uuid.uuid5(namespace, name)` et `uuid.uuid3(namespace, name)`](#uuiduuid5namespace-name-et-uuiduuid3namespace-name).

#### `uuid.SafeUUID`, `uuid.NIL`, `uuid.MAX`

`SafeUUID.safe` : généré de façon **sûre pour le multi-processus** ; `unsafe` : non ; `unknown`. `uuid.NIL` (`00000000-0000-0000-0000-000000000000`) et `uuid.MAX` (`ffffffff-…`) : constantes spéciales *(3.14, à vérifier)* ; avant : `uuid.UUID(int=0)` et `uuid.UUID(int=(1 << 128) - 1)`.

### Exemples pratiques

#### Identifiants d'entités et d'événements

```python
from __future__ import annotations

import dataclasses
import datetime
import uuid


@dataclasses.dataclass(frozen=True)
class Event:
    kind: str
    payload: dict
    id: uuid.UUID = dataclasses.field(default_factory=uuid.uuid4)
    at: datetime.datetime = dataclasses.field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc))


print(Event("created", {"user": "ada"}))
```

#### Idempotence : un même document → un même identifiant

```python
import hashlib
import uuid

DOCUMENTS = uuid.UUID("6f1d1c7e-9b04-4a2b-8f0e-3d8d5c1e6a77")     # espace de noms propre (généré une fois, puis fixé)


def document_id(url: str) -> uuid.UUID:
    normalized = url.strip().lower().rstrip("/")
    return uuid.uuid5(DOCUMENTS, normalized)


assert document_id("https://Example.org/a/") == document_id("https://example.org/a")
# Contenu : empreinte déterministe (sans UUID) pour détecter les doublons
print(hashlib.sha256(b"contenu").hexdigest())
```

#### Stockage compact en SQLite

```python
import sqlite3
import uuid

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE users (id BLOB PRIMARY KEY, name TEXT NOT NULL)")
user_id = uuid.uuid4()
connection.execute("INSERT INTO users VALUES (?, ?)", (user_id.bytes, "Ada"))              # 16 octets
row = connection.execute("SELECT id, name FROM users").fetchone()
print(uuid.UUID(bytes=row[0]) == user_id, row[1])
```

#### Jeton d'accès ≠ UUID : utiliser `secrets`

```python
import secrets

api_token = secrets.token_urlsafe(32)       # 256 bits d'aléa, pensé pour l'authentification (Partie 18)
```

### Cas d'utilisation réels

Clés primaires distribuées (microservices, replication, hors-ligne puis synchronisation), identifiants de requêtes/de corrélation dans les journaux, noms de fichiers uniques (téléversements), identifiants déterministes (idempotence, déduplication), identifiants d'événements/messages, jetons non secrets (ex. identifiants d'objets exposés dans des URL **avec contrôle d'accès**), identifiants d'appareils (vie privée), GUID Windows/COM (`bytes_le`).

### Spécificités Windows

`getnode()` : adresse MAC via `UuidCreateSequential`/`ctypes` ou commandes (`ipconfig`/`getmac`) selon version ; `uuid1` n'utilise pas `libuuid` : unicité multi-processus assurée par l'horloge/séquence ; **GUID** : ordre des octets « little-endian » pour les trois premiers champs → `bytes_le` (PowerShell `[guid]::NewGuid()`, .NET `Guid.ToByteArray()`) ; chaînes en **majuscules** fréquentes → `str(u)` est en minuscules : normaliser.

### Spécificités Linux

`uuid1` s'appuie sur `libuuid` si présent ; `getnode()` lit `/sys/class/net/*/address`/`ip link`/`ifconfig` ; en conteneur, MAC virtuelles/aléatoires ; `uuidgen` (util-linux) équivalent en ligne de commande ; `/proc/sys/kernel/random/uuid` produit des UUID v4 ; identifiants de machine : `/etc/machine-id` (à ne pas diffuser tel quel).

### Sécurité

1. **Un UUID est un identifiant, pas un secret** : ne **jamais** l'utiliser comme seul mécanisme d'authentification/autorisation (une URL « secrète » avec un UUID finit dans les journaux, historiques, `Referer`) ; utiliser `secrets.token_urlsafe` + contrôle d'accès.
2. **IDOR** : des UUID non devinables **ne remplacent pas** la vérification des droits sur l'objet.
3. **v1/v6** : divulguent **MAC et heure** ; **v7** : l'heure ; v3/v5 : **déterministes** → énumérables si le nom est devinable ; v4 : sans fuite.
4. **Qualité de l'aléa** : `uuid4()` s'appuie sur `os.urandom` (sûr) ; ne pas fabriquer d'UUID à partir de `random` ou d'horloges.
5. **Validation des entrées** : analyser avec `UUID(...)` dans un `try`, exiger la **forme canonique** et la **version** attendue ([Le constructeur `UUID` : analyse et conversions](#le-constructeur-uuid--analyse-et-conversions)) ; borner les longueurs avant analyse.
6. **Comparaison** : comparer des `UUID` (objets) plutôt que des chaînes de casse variable ; `==` suffit (identifiants non secrets).
7. **Collisions** : négligeables en v4 ; pour v3/v5, la collision de **noms** produit la collision d'UUID (volontaire) : choisir des noms non ambigus (préfixer par type d'entité).
8. **Vie privée** : un UUID persistant lié à un appareil/utilisateur est un **identifiant de suivi** (RGPD) ; prévoir rotation/minimisation.
9. **Horloge** : v1/v7 dépendent de l'horloge système : sauts arrière → doublons possibles sans compteur ; synchroniser (NTP).
10. **Journalisation** : les UUID de corrélation sont utiles ; ne pas y mettre de données personnelles.

### Performance

- `uuid4()` : ~1–2 µs (appel système aléatoire) ; suffisant presque partout ; pour des **millions/s**, générer des blocs d'aléa avec `os.urandom` ou utiliser `uuid_utils` (Rust).
- `uuid1` : plus lent (libuuid, horloge) ; `uuid3/5` : hachage + formatage.
- **Index** : v4 → insertions aléatoires (fragmentation) ; v7/ULID/KSUID → insertions séquentielles (meilleur cache d'index).
- **Taille** : 16 octets binaires vs 36 caractères : stocker en **binaire** quand la base le permet ; clés `BIGINT` plus compactes si une coordination est possible.
- `str(u)` coûte plus que `u.bytes`/`u.int` : éviter la conversion dans des boucles critiques.

### Alternatives

| Besoin | Outil |
|---|---|
| Entier unique auto-incrémenté (une base) | `AUTOINCREMENT`/séquences, `BIGINT` |
| Identifiants **triables par temps** | UUID v7, **ULID** (`python-ulid`), **KSUID**, **Snowflake** (64 bits) |
| Identifiants courts lisibles | `nanoid`, `shortuuid`, `secrets.token_urlsafe(8)` |
| Jetons d'authentification | `secrets.token_urlsafe`, `secrets.token_hex` (volet « Cryptographie et sécurité » (à venir)) |
| Masquer des entiers dans les URL | `hashids` (Attention obfuscation, pas de sécurité) |
| Identifiants déterministes **cryptographiques** | `hashlib.sha256(...)`, HMAC (volet « Cryptographie et sécurité » (à venir)) |

### Comparaisons

| Critère | v4 | v5 | v1 | v7 |
|---|---|---|---|---|
| Aléatoire | oui | non | partiel | partiel |
| Déterministe | non | **oui** | non | non |
| Triable par temps | non | non | non (mélangé) | **oui** |
| Fuite d'info | aucune | nom | **MAC + heure** | heure |
| Disponibilité | toujours | toujours | toujours | 3.14 (ou bibliothèque) |
| Cas type | identifiant par défaut | idempotence | historique | clé primaire indexée |

| Format | Taille | Lisible | Triable |
|---|---|---|---|
| UUID texte | 36 car. | oui | selon version |
| UUID binaire | 16 octets | non | selon version |
| Base64 URL | 22 car. | peu | selon version |
| ULID | 26 car. (Crockford) | oui | **oui** |

### Références officielles

**Références** : https://docs.python.org/3/library/uuid.html · RFC 9562 (UUID, remplace RFC 4122) · https://www.rfc-editor.org/rfc/rfc9562

---

# Réseau : adresses, sockets et communications sécurisées

Cette catégorie décrit la programmation réseau en Python : le calcul d'adresses et de sous-réseaux (`ipaddress`), les connexions TCP/UDP bas niveau (`socket`), puis le chiffrement et l'authentification des échanges (`ssl`, TLS).

## Module `ipaddress` : adresses IP, réseaux et subnetting

> **Note de vérification.** Rédigé à partir de la documentation officielle (https://docs.python.org/3/library/ipaddress.html) telle que je la connais, sans relecture en ligne pendant la rédaction. Les règles de `is_private`/`is_global` ont été **corrigées dans des versions récentes** (3.12.x / 3.13) pour suivre les registres IANA : toute valeur citée pour ces propriétés est à **confirmer par exécution sur votre version**. Points incertains marqués *(à vérifier)*.

> **Correction d'une entrée du cahier des charges.** `is_mapped` **n'existe pas** dans `ipaddress`. Pour tester une adresse IPv6 « IPv4-mapped » (`::ffff:a.b.c.d`), on utilise l'attribut **`IPv6Address.ipv4_mapped`** (retourne l'`IPv4Address` ou `None`). Les autres propriétés demandées (`is_site_local`, `scope_id`, `compare_networks`, `address_exclude`…) existent bien et sont traitées dans la rubrique [Explication individuelle de chaque API](#explication-individuelle-de-chaque-api-ipaddress).

### Présentation

`ipaddress` (stdlib, depuis 3.3) crée, manipule et interroge des **adresses**, **réseaux** et **interfaces** IPv4/IPv6 : validation, calculs de masques, découpage en sous-réseaux, agrégation, appartenance, classification (privée, publique, loopback…).

> Le module est **purement calculatoire** : il n'effectue **aucune** opération réseau (pas de DNS, pas de connexion, pas de lecture des interfaces de la machine). Pour cela : `socket` ([`socket`](#module-socket--programmation-réseau-bas-niveau)), `psutil`/`netifaces` (volet « Bibliothèques réseau externes » (à venir)), `dnspython` (volet « Bibliothèques réseau externes » (à venir)).

Trois familles d'objets (IPv4 et IPv6 en parallèle), tous **immuables, hachables, comparables** :

| Objet | Représente | Exemple |
|---|---|---|
| `IPv4Address` / `IPv6Address` | **Une** adresse | `192.0.2.1`, `2001:db8::1` |
| `IPv4Network` / `IPv6Network` | Un **réseau** (adresse réseau + masque) | `192.0.2.0/24` |
| `IPv4Interface` / `IPv6Interface` | Une adresse **avec** son réseau (ce que porte une carte réseau) | `192.0.2.5/24` |

```mermaid
flowchart LR
    S["'192.0.2.5/24'"] --> A[ip_address] --> AD[IPv4Address 192.0.2.5]
    S --> N["ip_network(strict=False)"] --> NW[IPv4Network 192.0.2.0/24]
    S --> I[ip_interface] --> IF[IPv4Interface 192.0.2.5/24]
    IF -->|.ip| AD
    IF -->|.network| NW
```

### Objectif

Maîtriser le **subnetting** (CIDR, VLSM, supernetting) à la main **et** avec Python ; valider des entrées ; concevoir un plan d'adressage ; implémenter des contrôles d'accès/filtrages basés sur des plages ; éviter les erreurs de sécurité courantes (SSRF, représentations ambiguës).

### Installation

Aucune (stdlib). Alternative tierce : `netaddr` (voir la rubrique [Alternatives](#alternatives-ipaddress)).

### Importation

```python
import ipaddress
from ipaddress import (ip_address, ip_network, ip_interface,
                       IPv4Address, IPv6Address, IPv4Network, IPv6Network,
                       IPv4Interface, IPv6Interface,
                       AddressValueError, NetmaskValueError)
```

### Architecture et fonctionnement — la théorie du réseau

#### IPv4 : 32 bits

Une adresse IPv4 = **32 bits**, notés en 4 **octets** décimaux : `192.168.10.77` = `11000000.10101000.00001010.01001101`. Elle se compose d'une partie **réseau** (préfixe) et d'une partie **hôte**, séparées par le **masque**.

#### CIDR et masque

**CIDR** (*Classless Inter-Domain Routing*) : notation `adresse/préfixe`. Le **préfixe** `/n` = nombre de bits à 1 en tête du masque.

| Préfixe | Masque | Masque inverse (*wildcard*) | Adresses | Hôtes utilisables | Saut (dernier octet) |
|---|---|---|---|---|---|
| /8 | 255.0.0.0 | 0.255.255.255 | 16 777 216 | 16 777 214 | — |
| /16 | 255.255.0.0 | 0.0.255.255 | 65 536 | 65 534 | — |
| /24 | 255.255.255.0 | 0.0.0.255 | 256 | 254 | 256 |
| /25 | 255.255.255.128 | 0.0.0.127 | 128 | 126 | 128 |
| /26 | 255.255.255.192 | 0.0.0.63 | 64 | 62 | 64 |
| /27 | 255.255.255.224 | 0.0.0.31 | 32 | 30 | 32 |
| /28 | 255.255.255.240 | 0.0.0.15 | 16 | 14 | 16 |
| /29 | 255.255.255.248 | 0.0.0.7 | 8 | 6 | 8 |
| /30 | 255.255.255.252 | 0.0.0.3 | 4 | 2 | 4 |
| /31 | 255.255.255.254 | 0.0.0.1 | 2 | 2 (liaisons point à point, RFC 3021) | 2 |
| /32 | 255.255.255.255 | 0.0.0.0 | 1 | 1 (hôte unique) | 1 |

**Formules.** Adresses = `2^(32 − n)` ; hôtes utilisables (cas général) = `2^(32 − n) − 2` (on retire l'adresse **réseau** et l'adresse de **diffusion**).

#### Méthode du « saut » (calcul à la main)

Pour `192.168.10.77/26` :
1. Masque `/26` = `255.255.255.192` → l'octet « intéressant » est le 4ᵉ, **saut = 256 − 192 = 64**.
2. Multiples de 64 : 0, 64, 128, 192 → `77` est dans `[64 ; 127]`.
3. **Adresse réseau** = `192.168.10.64` ; **diffusion** (*broadcast*) = `192.168.10.127` ; **hôtes** = `.65` à `.126` (62).

Méthode binaire : `ET` logique (adresse, masque) → adresse réseau ; `OU` (adresse réseau, masque inverse) → diffusion.

#### Classes historiques (A/B/C) et adressage « classless »

Les classes (A : 1–126, /8 ; B : 128–191, /16 ; C : 192–223, /24 ; D : 224–239 multicast ; E : 240–255 réservé) sont **historiques** ; l'Internet moderne est *classless* (CIDR) : le préfixe seul compte.

#### Plages spéciales IPv4 (à connaître)

| Plage | Usage | RFC |
|---|---|---|
| `10.0.0.0/8`, `172.16.0.0/12` (172.16–172.31), `192.168.0.0/16` | **Privées** (non routées sur Internet) | 1918 |
| `127.0.0.0/8` | **Loopback** (hôte local) | 1122 |
| `169.254.0.0/16` | **Link-local** (auto-configuration APIPA) | 3927 |
| `100.64.0.0/10` | **Espace partagé** (CGNAT) : ni privé ni global | 6598 |
| `0.0.0.0/8` | « Ce réseau » ; `0.0.0.0` = **non spécifiée** | 1122 |
| `224.0.0.0/4` | **Multicast** | 5771 |
| `240.0.0.0/4` | **Réservée** (255.255.255.255 = diffusion limitée) | 1112 |
| `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | **Documentation** (TEST-NET-1/2/3) — utilisées dans ce cours | 5737 |
| `192.0.0.0/24`, `198.18.0.0/15` | Protocoles IETF ; bancs d'essai | 6890, 2544 |

#### Passerelle (*gateway*) et diffusion

- **Adresse réseau** : première adresse du bloc (bits hôte à 0) — identifie le réseau, **non attribuable** (cas général).
- **Adresse de diffusion** : dernière adresse (bits hôte à 1) — **non attribuable**.
- **Passerelle par défaut** (*default gateway*) : routeur de sortie du réseau local ; **aucune règle IP** ne l'impose, mais la convention est la **première** (`.1`) ou la **dernière** (`.254`) adresse utilisable. `ipaddress` ne la connaît pas : c'est un choix de conception du plan d'adressage (ou une donnée de la table de routage du système).

#### VLSM (*Variable Length Subnet Masking*)

Découper un bloc en sous-réseaux de **tailles différentes** selon les besoins. Méthode :
1. Trier les besoins du **plus grand au plus petit**.
2. Pour chaque besoin de `h` hôtes : taille minimale = plus petite puissance de 2 ≥ `h + 2` ; préfixe = `32 − log₂(taille)` (≥ `/30` pour des hôtes ; `/31` possible en point à point).
3. Allouer **séquentiellement**, chaque bloc **aligné** sur sa taille.

Exemple (parent `192.168.1.0/24`) : A 100 hôtes → `/25` ; B 50 → `/26` ; C 20 → `/27` ; D 2 (liaison) → `/30` :

| Réseau | Plage | Hôtes utilisables |
|---|---|---|
| A `192.168.1.0/25` | .0–.127 | .1–.126 (126) |
| B `192.168.1.128/26` | .128–.191 | .129–.190 (62) |
| C `192.168.1.192/27` | .192–.223 | .193–.222 (30) |
| D `192.168.1.224/30` | .224–.227 | .225–.226 (2) |
| *Libre* | .228–.255 | |

#### Supernetting / agrégation de routes

Regrouper des réseaux **contigus et alignés** en un seul préfixe plus court (*route summarization*). Condition : les `2^k` réseaux doivent être **consécutifs** et le premier doit être aligné sur un multiple de `2^k`.

- `192.168.0.0/24 … 192.168.3.0/24` (4 réseaux) → **`192.168.0.0/22`** (0 est multiple de 4).
- `192.168.1.0/24` + `192.168.2.0/24` → **non agrégeables** en `/23` (1 n'est pas multiple de 2) .

#### IPv6 : 128 bits

- **128 bits**, écrits en **8 groupes de 16 bits hexadécimaux** séparés par `:` : `2001:0db8:0000:0000:0000:ff00:0042:8329`.
- **Compression** : zéros de tête d'un groupe omis ; **une seule** suite de groupes nuls remplaçable par `::` → `2001:db8::ff00:42:8329`.
- **Préfixe standard d'un réseau local : `/64`** (les 64 derniers bits = identifiant d'interface). Un site reçoit couramment un `/48` ou `/56` ; un `/48` contient `2^16 = 65 536` réseaux `/64`.
- **Pas de diffusion** (*broadcast*) en IPv6 : remplacée par le **multicast** ; pas de « masque décimal » : préfixes seulement.

| Plage IPv6 | Usage |
|---|---|
| `::1/128` | Loopback |
| `::/128` | Non spécifiée |
| `fe80::/10` | **Link-local** (porte souvent une **zone** : `fe80::1%eth0`) |
| `fc00::/7` (en pratique `fd00::/8`) | **ULA** (équivalent des adresses privées) |
| `2000::/3` | **Unicast global** (routable) |
| `ff00::/8` | **Multicast** |
| `2001:db8::/32` | **Documentation** — utilisée dans ce cours |
| `::ffff:0:0/96` | **IPv4-mapped** (`::ffff:192.0.2.1`) |
| `64:ff9b::/96` | NAT64 |
| `fec0::/10` | *Site-local* (**obsolète**, RFC 3879) |

#### Exceptions

| Exception | Cas |
|---|---|
| `ValueError` | `ip_address()`/`ip_network()`/`ip_interface()` : texte ni IPv4 ni IPv6 ; `strict=True` avec bits hôte ; préfixe invalide pour `subnets()`/`supernet()` ; `address_exclude` hors réseau ; `summarize_address_range` mal formé |
| `ipaddress.AddressValueError` (sous-classe de `ValueError`) | Adresse invalide (constructeur de classe précise, **débordement arithmétique**) |
| `ipaddress.NetmaskValueError` (sous-classe de `ValueError`) | Masque/préfixe invalide |
| `TypeError` | Comparaison/opération entre **versions différentes** (`subnet_of`, tri mixte, `overlaps`…) ; type d'argument invalide |
| `OverflowError` | `len(réseau_IPv6_énorme)` (`sys.maxsize` dépassé) |
| `IndexError` | Indice hors réseau |

Les **chaînes IPv4 avec zéros de tête** (`010.0.0.1`) sont **refusées** depuis 3.9.5 (correctif de sécurité : ambiguïté octal/décimal) → `AddressValueError`.

### API complète et inventaire

#### Fonctions et constantes du module

| API | Signature | Rôle |
|---|---|---|
| `ip_address` | `ip_address(address)` | → `IPv4Address` ou `IPv6Address` |
| `ip_network` | `ip_network(address, strict=True)` | → `IPv4Network` ou `IPv6Network` |
| `ip_interface` | `ip_interface(address)` | → `IPv4Interface` ou `IPv6Interface` |
| `v4_int_to_packed` | `v4_int_to_packed(address)` | Entier 32 bits → 4 octets |
| `v6_int_to_packed` | `v6_int_to_packed(address)` | Entier 128 bits → 16 octets |
| `summarize_address_range` | `summarize_address_range(first, last)` | Plus petite liste de réseaux couvrant `[first ; last]` |
| `collapse_addresses` | `collapse_addresses(addresses)` | Fusionne/dédoublonne des réseaux (itérateur) |
| `get_mixed_type_key` | `get_mixed_type_key(obj)` | Clé de tri pour objets IPv4/IPv6 mélangés |
| `IPV4LENGTH`, `IPV6LENGTH` | constantes | `32`, `128` |
| `AddressValueError`, `NetmaskValueError` | exceptions | |

#### `IPv4Address` / `IPv6Address`

| Membre | `IPv4Address` | `IPv6Address` |
|---|---|---|
| Constructeur | `IPv4Address(address)` : `str`, `int`, `bytes` (4 octets) | `IPv6Address(address)` : `str`, `int`, `bytes` (16 octets) |
| `version` | 4 | 6 |
| `max_prefixlen` | 32 | 128 |
| `compressed`, `exploded` | oui | oui (**différents** en IPv6) |
| `packed` | 4 octets | 16 octets |
| `reverse_pointer` | `1.2.0.192.in-addr.arpa` | `….ip6.arpa` |
| `is_multicast`, `is_private`, `is_global`, `is_unspecified`, `is_reserved`, `is_loopback`, `is_link_local` | oui | oui |
| `is_site_local` | — | **oui** (obsolète) |
| `ipv4_mapped` | — | `IPv4Address` ou `None` |
| `sixtofour` | — | `IPv4Address` ou `None` (6to4) |
| `teredo` | — | `(serveur, client)` ou `None` |
| `scope_id` | — | **3.9** : zone (`'eth0'`) ou `None` |
| `ipv6_mapped` | **3.13** *(à vérifier)* | — |
| Opérateurs | `==`, `<`, `+ int`, `- int`, `int()`, `str()`, `hash()` | idem |

#### `IPv4Network` / `IPv6Network`

Constructeur : `IPv4Network(address, strict=True)` ; `address` : `str` (`'192.0.2.0/24'`, `'192.0.2.0/255.255.255.0'`, `'192.0.2.0/0.0.0.255'`), `int`, `bytes`, ou **tuple** `(adresse, préfixe_ou_masque)` (3.5).

| Membre | Rôle |
|---|---|
| `version`, `max_prefixlen` | 4/6 ; 32/128 |
| `network_address`, `broadcast_address` | Première / dernière adresse |
| `netmask`, `hostmask` | Masque / masque inverse (objets adresse) |
| `prefixlen` | Longueur du préfixe (`int`) |
| `with_prefixlen`, `with_netmask`, `with_hostmask` | Représentations textuelles (`/24`, `/255.255.255.0`, `/0.0.0.255`) |
| `compressed`, `exploded` | Forme compacte/étendue |
| `num_addresses` | Nombre total d'adresses |
| `is_multicast`, `is_private`, `is_global`, `is_unspecified`, `is_reserved`, `is_loopback`, `is_link_local`, `is_site_local` (v6) | Classification |
| `hosts()` | Itérateur des **hôtes utilisables** |
| `subnets(prefixlen_diff=1, new_prefix=None)` | Itérateur de sous-réseaux |
| `supernet(prefixlen_diff=1, new_prefix=None)` | Réseau parent |
| `address_exclude(network)` | Itérateur : ce réseau **privé de** `network` |
| `overlaps(other)` | Chevauchement ? |
| `subnet_of(other)`, `supernet_of(other)` | Inclusion de réseaux (3.7) |
| `compare_networks(other)` | Comparaison `-1/0/1` (par adresse réseau puis masque) |
| `__contains__` | `adresse in réseau` |
| Séquence | `len(net)`, `net[i]` (y compris négatif), `for ip in net` |

#### `IPv4Interface` / `IPv6Interface`

Hérite d'`IPv4Address`/`IPv6Address` ; ajoute `ip`, `network`, `netmask`, `hostmask`, `with_prefixlen`, `with_netmask`, `with_hostmask`. Constructeur : `IPv4Interface('192.0.2.5/24')` (le masque peut être un préfixe, un masque ou un masque inverse ; tuple possible).

### Explication individuelle de chaque API {#explication-individuelle-de-chaque-api-ipaddress}

#### `ipaddress.ip_address(address)`

- **Paramètre.** `address` : `str`, `int` ou `bytes` (4 ou 16 octets).
- **Retour.** `IPv4Address` ou `IPv6Address` (version **devinée**).
- **Exceptions.** `ValueError: 'xxx' does not appear to be an IPv4 or IPv6 address`.
- **Entiers** : `ip_address(3232235777)` → IPv4 (`192.168.1.1`) car < 2³² ; mais `ip_address(1)` donne `0.0.0.1`, **jamais** `::1`. Pour l'IPv6 d'un petit entier, utiliser `IPv6Address(1)`.

```python
import ipaddress

for text in ("192.0.2.1", "2001:db8::1", "::ffff:192.0.2.128", "256.1.1.1", "192.0.2", "010.0.0.1", "0x7f.0.0.1", "example.com"):
    try:
        address = ipaddress.ip_address(text)
        print(f"{text:22} -> {address!r}")
    except ValueError as exc:
        print(f"{text:22} -> invalide : {exc}")

print(ipaddress.ip_address(3232235777))              # 192.168.1.1
print(ipaddress.ip_address(b"\xc0\xa8\x01\x01"))     # 192.168.1.1 (4 octets)
print(ipaddress.IPv6Address(1))                       # ::1
```

**Erreurs fréquentes.** Passer un **nom d'hôte** (pas de DNS) ; croire que `'192.168.1'` est accepté (non : 4 octets exigés) ; `'192.168.001.001'` (zéros de tête refusés ≥ 3.9.5) ; confondre `ValueError` et `AddressValueError` (sous-classe, utilisée avec les constructeurs de classe).

#### `IPv4Address` et `IPv6Address` — propriétés de classification

```python
import ipaddress

samples = ["10.1.2.3", "172.16.0.1", "172.32.0.1", "192.168.1.1", "169.254.1.1", "100.64.0.1",
           "127.0.0.1", "224.0.0.1", "240.0.0.1", "0.0.0.0", "8.8.8.8",
           "::1", "::", "fe80::1", "fd12:3456::1", "ff02::1", "2001:db8::1", "2606:4700::1111"]
print(f"{'adresse':16}{'privée':8}{'globale':8}{'loopb.':8}{'lien-loc':9}{'multic.':8}{'réservée':9}{'non-spéc.':9}")
for text in samples:
    a = ipaddress.ip_address(text)
    print(f"{text:16}{a.is_private!s:8}{a.is_global!s:8}{a.is_loopback!s:8}{a.is_link_local!s:9}"
          f"{a.is_multicast!s:8}{a.is_reserved!s:9}{a.is_unspecified!s:9}")
```

| Propriété | Signification | Plages concernées (principales) |
|---|---|---|
| `is_private` | Adresse allouée comme **privée / usage spécial** par les registres IANA | 10/8, 172.16/12, 192.168/16, 127/8, 169.254/16, 192.0.2/24… ; IPv6 : fc00::/7, ::1, fe80::/10, 2001:db8::/32… |
| `is_global` | **Routable sur Internet** (allouée globalement) | Typiquement le contraire de `is_private`, **mais** `100.64.0.0/10` est **ni privée ni globale** |
| `is_loopback` | Boucle locale | 127.0.0.0/8, `::1` |
| `is_link_local` | Lien local | 169.254.0.0/16, `fe80::/10` |
| `is_multicast` | Multicast | 224.0.0.0/4, `ff00::/8` |
| `is_reserved` | Réservée par l'IETF | 240.0.0.0/4 ; IPv6 : plusieurs blocs réservés |
| `is_unspecified` | Adresse « non spécifiée » | `0.0.0.0`, `::` |
| `is_site_local` (v6) | Site-local **obsolète** | `fec0::/10` |

 **Piège majeur.** `is_private` n'est pas « RFC 1918 seulement » : `127.0.0.1` et `169.254.x.x` sont aussi `is_private`. **`not is_private` n'équivaut pas à « publique »** ; pour savoir si une adresse est routable globalement, utiliser **`is_global`** — et noter que les résultats de ces propriétés ont **évolué** (corrections 3.12.4 / 3.13) : tester sur votre version.

#### `IPv4Address` / `IPv6Address` — représentations

| Propriété | Exemple |
|---|---|
| `version` | `4` / `6` |
| `max_prefixlen` | `32` / `128` |
| `compressed` | IPv6 : `2001:db8::1` ; IPv4 : identique à `str()` |
| `exploded` | IPv6 : `2001:0db8:0000:0000:0000:0000:0000:0001` ; IPv4 : identique |
| `packed` | `b'\xc0\xa8\x01\x01'` (octets réseau, big-endian) |
| `reverse_pointer` | IPv4 : `'1.2.0.192.in-addr.arpa'` ; IPv6 : 32 quartets inversés `….ip6.arpa` (pour DNS inverse) |
| `int(addr)` | Entier de l'adresse |
| `str(addr)` / `repr(addr)` | `'192.0.2.1'` / `IPv4Address('192.0.2.1')` |

```python
import ipaddress

v4 = ipaddress.ip_address("192.0.2.1")
v6 = ipaddress.ip_address("2001:db8::1")
print(v4.reverse_pointer, int(v4), v4.packed.hex())
print(v6.exploded, v6.compressed, v6.reverse_pointer)
print(format(v4, "b"), format(v4, "#x"))              # 3.9+ : format binaire / hexadécimal *(à vérifier)*
```

#### `IPv6Address` : `ipv4_mapped`, `sixtofour`, `teredo`, `scope_id`, `is_site_local`

```python
import ipaddress

mapped = ipaddress.ip_address("::ffff:192.0.2.1")
print(mapped.ipv4_mapped)                             # 192.0.2.1  (au lieu de is_mapped, qui n'existe pas)
print(ipaddress.ip_address("2001:db8::1").ipv4_mapped)   # None

print(ipaddress.ip_address("2002:c000:0204::").sixtofour)   # 192.0.2.4 (6to4)
print(ipaddress.ip_address("2001:0:4136:e378:8000:63bf:3fff:fdd2").teredo)   # (serveur, client) Teredo

link_local = ipaddress.ip_address("fe80::1%eth0")     # 3.9+ : zone dans l'adresse
print(link_local.scope_id, link_local)                # eth0   fe80::1%eth0
print(ipaddress.ip_address("fec0::1").is_site_local)  # True (adresse site-local OBSOLÈTE)
```

`scope_id` : identifiant de zone (Linux : nom d'interface ; Windows : index numérique ou nom). Une adresse avec zone **n'est pas égale** à la même sans zone ; `.packed`/`int` l'ignorent.

#### Arithmétique et comparaison d'adresses

```python
import ipaddress

a = ipaddress.ip_address("192.0.2.250")
print(a + 10)                                         # 192.0.3.4  (entier ajouté, retenue incluse)
print(a - 250)                                        # 192.0.2.0
print(int(ipaddress.ip_address("192.0.2.200")) - int(ipaddress.ip_address("192.0.2.10")))   # 190 : écart en adresses
print(ipaddress.ip_address("10.0.0.2") < ipaddress.ip_address("10.0.0.10"))                  # True (numérique, pas lexicographique !)
print(sorted(["10.0.0.10", "10.0.0.2"]), sorted(map(ipaddress.ip_address, ["10.0.0.10", "10.0.0.2"])))
try:
    ipaddress.ip_address("255.255.255.255") + 1
except ipaddress.AddressValueError as exc:
    print("débordement :", exc)
```

 Pas de soustraction d'adresse à adresse (`a - b` → `TypeError`) : utiliser `int(a) - int(b)`. Comparer une adresse v4 et une v6 avec `<` → `TypeError` (avec `==` → `False`). Tri mixte : `sorted(items, key=ipaddress.get_mixed_type_key)`.

#### `ipaddress.ip_network(address, strict=True)`

| Paramètre | Rôle |
|---|---|
| `address` | `'192.0.2.0/24'`, `'192.0.2.0/255.255.255.0'`, `'192.0.2.0/0.0.0.255'`, adresse seule (`/32` ou `/128`), `int`, `bytes`, tuple `(adresse, préfixe)` |
| `strict` | `True` (défaut) : **refuse** une adresse avec bits hôte à 1 (`ValueError: 192.0.2.5/24 has host bits set`) ; `False` : **masque** les bits hôte |

```python
import ipaddress

net = ipaddress.ip_network("192.0.2.0/24")
print(net, net.version, net.prefixlen, net.num_addresses)           # 192.0.2.0/24 4 24 256
print(net.network_address, net.broadcast_address)                   # 192.0.2.0 192.0.2.255
print(net.netmask, net.hostmask)                                    # 255.255.255.0 0.0.0.255
print(net.with_prefixlen, net.with_netmask, net.with_hostmask)      # 192.0.2.0/24 192.0.2.0/255.255.255.0 192.0.2.0/0.0.0.255

try:
    ipaddress.ip_network("192.0.2.5/24")                            # bits hôte présents
except ValueError as exc:
    print(exc)
print(ipaddress.ip_network("192.0.2.5/24", strict=False))           # 192.0.2.0/24 (bits hôte effacés)
print(ipaddress.ip_network(("192.0.2.0", 26)))                      # 192.0.2.0/26 (tuple, 3.5+)
print(ipaddress.ip_network("192.0.2.77"))                           # 192.0.2.77/32
```

Exceptions : `ValueError` (forme invalide, bits hôte) ; `NetmaskValueError` (préfixe > 32/128 ou masque non contigu, ex. `255.0.255.0`).

#### `IPv4Network`/`IPv6Network` — attributs un par un

| Attribut | Exemple pour `192.0.2.0/26` |
|---|---|
| `network_address` | `192.0.2.0` |
| `broadcast_address` | `192.0.2.63` (IPv6 : dernière adresse, sans sens de diffusion) |
| `netmask` | `255.255.255.192` |
| `hostmask` | `0.0.0.63` |
| `prefixlen` | `26` |
| `num_addresses` | `64` |
| `with_prefixlen` / `with_netmask` / `with_hostmask` | `192.0.2.0/26` / `192.0.2.0/255.255.255.192` / `192.0.2.0/0.0.0.63` |
| `compressed` / `exploded` | formes textuelles (IPv6 : différentes) |
| `max_prefixlen`, `version` | `32`, `4` |
| `is_private`, `is_global`, `is_multicast`, `is_loopback`, `is_link_local`, `is_reserved`, `is_unspecified`, `is_site_local` (v6) | vrai si **tout** le réseau est dans la catégorie |

#### `hosts()`, itération, indexation, `len`

```python
import itertools
import ipaddress

net = ipaddress.ip_network("192.0.2.0/29")
print(list(net.hosts()))                              # 6 hôtes utilisables (.1 à .6)
print(list(net)[0], list(net)[-1])                    # itération : TOUTES les adresses (réseau et diffusion inclus)
print(net[0], net[1], net[-1], len(net))              # 192.0.2.0 192.0.2.1 192.0.2.7 8
print(list(ipaddress.ip_network("192.0.2.0/31").hosts()))   # /31 : les 2 adresses (RFC 3021)
print(list(ipaddress.ip_network("192.0.2.7/32").hosts()))   # /32 : l'adresse seule

big = ipaddress.ip_network("2001:db8::/32")
print(list(itertools.islice(big.hosts(), 3)))         # JAMAIS list(big.hosts()) : 2^96 adresses !
try:
    len(big)
except OverflowError:
    print("trop grand pour len() ; utiliser big.num_addresses :", big.num_addresses)
```

- `hosts()` (IPv4) exclut **réseau** et **diffusion** ; `/31` → 2 adresses, `/32` → 1 *(comportement à confirmer sur votre version)*. IPv6 : exclut seulement l'adresse **Subnet-Router anycast** (la première).
- L'itération directe (`for ip in net`) retourne **toutes** les adresses.
- `net[i]` accepte les indices négatifs ; `IndexError` hors plage.

#### `address in network` (appartenance)

```python
import ipaddress

net = ipaddress.ip_network("192.0.2.0/24")
print(ipaddress.ip_address("192.0.2.200") in net)     # True
print(ipaddress.ip_address("198.51.100.1") in net)    # False
print(ipaddress.ip_address("2001:db8::1") in net)     # False (versions différentes : pas d'erreur)
print("192.0.2.1" in net)                             # False ! une chaîne n'est PAS une adresse (piège)
```

 Tester `str in network` ne lève pas d'erreur mais retourne `False` (ou une erreur selon la version) : **toujours convertir** avec `ip_address()`.

#### `subnets(prefixlen_diff=1, new_prefix=None)`

- Itérateur de sous-réseaux : `prefixlen_diff` = bits ajoutés (nombre de sous-réseaux = `2^diff`) ; **ou** `new_prefix` = préfixe cible (mutuellement exclusifs).
- `ValueError` : préfixe cible ≤ préfixe courant (pour `new_prefix`) ou > longueur max ; `diff` incompatible.

```python
import ipaddress

net = ipaddress.ip_network("192.0.2.0/24")
print(list(net.subnets()))                            # 2 × /25
print(list(net.subnets(prefixlen_diff=2)))            # 4 × /26
print(list(net.subnets(new_prefix=27)))               # 8 × /27
for subnet in net.subnets(new_prefix=26):
    print(subnet, subnet[1], subnet[-2], subnet.num_addresses - 2)       # réseau, 1er hôte, dernier hôte, nb hôtes

v6 = ipaddress.ip_network("2001:db8::/48")
print(sum(1 for _ in v6.subnets(new_prefix=64)))     # 65536 réseaux /64 dans un /48
print(next(v6.subnets(new_prefix=64)))               # 2001:db8::/64
```

#### `supernet(prefixlen_diff=1, new_prefix=None)`

Réseau **parent** (préfixe plus court). `ValueError` si le préfixe cible est négatif ou plus long.

```python
net = ipaddress.ip_network("192.0.2.128/26")
print(net.supernet())                                 # 192.0.2.128/25
print(net.supernet(prefixlen_diff=2))                 # 192.0.2.0/24
print(net.supernet(new_prefix=16))                    # 192.0.0.0/16
```

#### `overlaps(other)`, `subnet_of(other)`, `supernet_of(other)`, `compare_networks(other)`

| Méthode | Retour |
|---|---|
| `a.overlaps(b)` | `True` si les plages d'adresses **s'intersectent** |
| `a.subnet_of(b)` (3.7) | `True` si `a` est **entièrement dans** `b` |
| `a.supernet_of(b)` (3.7) | `True` si `a` **contient entièrement** `b` |
| `a.compare_networks(b)` | `-1` / `0` / `1` : compare l'adresse réseau puis le masque |
| `a == b`, `a < b` | Égalité ; ordre (adresse réseau puis masque) |

Versions différentes → `TypeError` (sauf `==`).

```python
import ipaddress

a = ipaddress.ip_network("10.0.0.0/8")
b = ipaddress.ip_network("10.1.0.0/16")
c = ipaddress.ip_network("11.0.0.0/8")
print(a.overlaps(b), a.overlaps(c))                   # True False
print(b.subnet_of(a), a.supernet_of(b), a.subnet_of(b))   # True True False
print(a.compare_networks(b), b.compare_networks(a), a.compare_networks(a))   # -1 1 0 (10.0.0.0/8 < 10.1.0.0/16)
```

#### `address_exclude(network)`

Retourne un **itérateur de réseaux** = ce réseau **moins** `network` (qui doit être **contenu**, sinon `ValueError`). Ordre : du plus grand au plus petit ; **trier** pour un affichage stable.

```python
import ipaddress

parent = ipaddress.ip_network("192.0.2.0/24")
hole = ipaddress.ip_network("192.0.2.64/26")
print(sorted(parent.address_exclude(hole)))           # [192.0.2.0/26, 192.0.2.128/25]
print(sorted(parent.address_exclude(ipaddress.ip_network("192.0.2.1/32"))))   # 8 blocs couvrant tout sauf .1
```

#### `ipaddress.ip_interface(address)` et `IPv4Interface`/`IPv6Interface`

```python
import ipaddress

interface = ipaddress.ip_interface("192.0.2.5/24")
print(interface.ip, interface.network)                # 192.0.2.5  192.0.2.0/24
print(interface.netmask, interface.hostmask)          # 255.255.255.0  0.0.0.255
print(interface.with_prefixlen, interface.with_netmask, interface.with_hostmask)
print(interface.ip in interface.network, interface.network.network_address)
print(ipaddress.ip_interface("2001:db8::5/64").network)         # 2001:db8::/64
print(ipaddress.ip_interface("192.0.2.5/255.255.255.0"))       # masque décimal accepté
print(ipaddress.ip_interface("192.0.2.5"))                     # 192.0.2.5/32
```

`ip_interface` ne lève **jamais** `has host bits set` : c'est précisément le type fait pour « adresse **et** réseau ». Usage typique : analyser la sortie de `ip addr`/`ipconfig`.

#### `ipaddress.summarize_address_range(first, last)`

Retourne un itérateur des **plus petits réseaux** couvrant exactement `first…last` (inclus). `first` et `last` : objets adresse **de même version** (sinon `TypeError`) ; `ValueError` si `last < first`.

```python
import ipaddress

first = ipaddress.ip_address("10.0.0.5")
last = ipaddress.ip_address("10.0.0.200")
networks = list(ipaddress.summarize_address_range(first, last))
for network in networks:
    print(network)
# 10.0.0.5/32  10.0.0.6/31  10.0.0.8/29  10.0.0.16/28  10.0.0.32/27  10.0.0.64/26  10.0.0.128/26  10.0.0.192/29  10.0.0.200/32
print(sum(n.num_addresses for n in networks))         # 196 = 200 - 5 + 1
```

**Cas d'usage.** Convertir une plage « début–fin » (pare-feu, listes de blocage) en notation CIDR.

#### `ipaddress.collapse_addresses(addresses)`

Fusionne les réseaux **adjacents ou chevauchants** en un minimum de réseaux ; retourne un **itérateur trié**. Entrée : réseaux (ou adresses) de **même version** (`TypeError` sinon).

```python
import ipaddress

blocks = [ipaddress.ip_network(f"192.168.{i}.0/24") for i in range(4)]
print(list(ipaddress.collapse_addresses(blocks)))                     # [192.168.0.0/22]  (4 réseaux alignés)

misaligned = [ipaddress.ip_network("192.168.1.0/24"), ipaddress.ip_network("192.168.2.0/24")]
print(list(ipaddress.collapse_addresses(misaligned)))                  # 2 réseaux : non alignés sur /23

mixed = [ipaddress.ip_network(n) for n in ("10.0.0.0/25", "10.0.0.128/25", "10.0.0.64/26", "10.0.1.0/24")]
print(list(ipaddress.collapse_addresses(mixed)))                       # [10.0.0.0/23] : /25+/25 → /24 (le /26 est inclus), puis /24+/24 alignés → /23
```

 Pour des collections IPv4 **et** IPv6 : séparer par version avant l'appel.

#### `v4_int_to_packed`, `v6_int_to_packed`, `get_mixed_type_key`

```python
import ipaddress
print(ipaddress.v4_int_to_packed(3232235777))                          # b'\xc0\xa8\x01\x01'
print(ipaddress.v6_int_to_packed(1).hex())                             # 00000000000000000000000000000001
items = [ipaddress.ip_address("::1"), ipaddress.ip_address("10.0.0.1"), ipaddress.ip_address("2001:db8::1")]
print(sorted(items, key=ipaddress.get_mixed_type_key))                 # IPv4 d'abord, puis IPv6
```

#### Constantes et exceptions

```python
print(ipaddress.IPV4LENGTH, ipaddress.IPV6LENGTH)                      # 32 128
try:
    ipaddress.IPv4Address("300.1.1.1")
except ipaddress.AddressValueError as exc:
    print("AddressValueError :", exc)
try:
    ipaddress.IPv4Network("192.0.2.0/33")
except ipaddress.NetmaskValueError as exc:
    print("NetmaskValueError :", exc)
```

### Exemples pratiques

#### Calculatrice de sous-réseaux complète (IPv4 et IPv6)

```python
#!/usr/bin/env python3
"""subnetcalc.py — informations détaillées sur une adresse/un réseau + découpage.

Exemples :
    python subnetcalc.py 192.168.10.77/26
    python subnetcalc.py 10.0.0.0/22 --split 24
    python subnetcalc.py 192.168.10.0/24 --contains 192.168.10.200
    python subnetcalc.py 2001:db8::/48 --split 64 --limit 3
"""
from __future__ import annotations

import argparse
import ipaddress
import itertools
import sys


def usable_range(network):
    """Première et dernière adresse attribuable à un hôte (conventions usuelles)."""
    if network.num_addresses <= 2:                          # /31, /32 (v4) ; /127, /128 (v6)
        return network.network_address, network.broadcast_address
    if network.version == 4:
        return network.network_address + 1, network.broadcast_address - 1
    return network.network_address + 1, network.broadcast_address     # IPv6 : pas de diffusion


def describe(text: str) -> ipaddress.IPv4Network | ipaddress.IPv6Network:
    interface = ipaddress.ip_interface(text)
    network = interface.network
    first, last = usable_range(network)
    rows = [
        ("Adresse", interface.ip),
        ("Réseau", network),
        ("Préfixe", f"/{network.prefixlen}"),
        ("Masque", network.netmask if network.version == 4 else "(sans objet en IPv6)"),
        ("Masque inverse", network.hostmask if network.version == 4 else "(sans objet en IPv6)"),
        ("Adresse réseau", network.network_address),
        ("Diffusion" if network.version == 4 else "Dernière adresse", network.broadcast_address),
        ("Première hôte", first),
        ("Dernière hôte", last),
        ("Adresses totales", f"{network.num_addresses:,}"),
        ("Privé / global", f"{network.is_private} / {network.is_global}"),
    ]
    for label, value in rows:
        print(f"{label:18}: {value}")
    return network


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("cidr", help="adresse/préfixe, ex. 192.168.10.77/26")
    parser.add_argument("--split", type=int, metavar="PRÉFIXE", help="découper en sous-réseaux de ce préfixe")
    parser.add_argument("--limit", type=int, default=64, help="nombre maximal de sous-réseaux affichés")
    parser.add_argument("--contains", metavar="ADRESSE", help="tester l'appartenance d'une adresse")
    args = parser.parse_args()
    try:
        network = describe(args.cidr)
        if args.contains:
            address = ipaddress.ip_address(args.contains)
            print(f"\n{address} dans {network} : {address in network}")
        if args.split is not None:
            print(f"\nSous-réseaux /{args.split} :")
            for subnet in itertools.islice(network.subnets(new_prefix=args.split), args.limit):
                print(" ", subnet)
            total = 2 ** (args.split - network.prefixlen)
            if total > args.limit:
                print(f"  … ({total:,} au total)")
    except ValueError as exc:
        print(f"erreur : {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

#### Plan VLSM automatique

```python
from __future__ import annotations

import ipaddress


def vlsm_plan(parent: str, requirements: dict[str, int]) -> dict[str, ipaddress.IPv4Network | ipaddress.IPv6Network]:
    """Alloue des sous-réseaux de tailles minimales (hôtes + réseau + diffusion), du plus grand au plus petit."""
    network = ipaddress.ip_network(parent)
    cursor = int(network.network_address)
    end = int(network.broadcast_address)
    plan = {}
    for name, hosts in sorted(requirements.items(), key=lambda item: -item[1]):
        needed = hosts + 2                                       # + adresse réseau + adresse de diffusion
        host_bits = max(2, (needed - 1).bit_length())            # taille = 2**host_bits ; /30 minimum pour des hôtes
        size = 1 << host_bits
        if cursor % size:                                        # aligner sur la taille du bloc
            cursor += size - cursor % size
        if cursor + size - 1 > end:
            raise ValueError(f"espace insuffisant pour {name!r} ({hosts} hôtes)")
        plan[name] = ipaddress.ip_network((cursor, network.max_prefixlen - host_bits))
        cursor += size
    return plan


if __name__ == "__main__":
    result = vlsm_plan("192.168.1.0/24", {"A": 100, "B": 50, "C": 20, "D": 2})
    for name, subnet in result.items():
        hosts = list(subnet.hosts())
        print(f"{name}: {subnet:<18} {hosts[0]} - {hosts[-1]}  ({len(hosts)} hôtes)")
```

Sortie attendue : `A: 192.168.1.0/25`, `B: 192.168.1.128/26`, `C: 192.168.1.192/27`, `D: 192.168.1.224/30`.

#### Appartenance rapide à un grand ensemble de réseaux (liste de blocage)

```python
from __future__ import annotations

import bisect
import ipaddress


class NetworkSet:
    """Test d'appartenance en O(log n) pour des réseaux de MÊME version (fusionnés, triés)."""

    def __init__(self, networks, version: int = 4):
        selected = [ipaddress.ip_network(n) for n in networks]
        selected = [n for n in selected if n.version == version]
        collapsed = list(ipaddress.collapse_addresses(selected))     # trié, sans chevauchements
        self._version = version
        self._starts = [int(n.network_address) for n in collapsed]
        self._ends = [int(n.broadcast_address) for n in collapsed]

    def __contains__(self, address) -> bool:
        parsed = ipaddress.ip_address(address) if not hasattr(address, "version") else address
        if parsed.version != self._version:
            return False
        value = int(parsed)
        index = bisect.bisect_right(self._starts, value) - 1
        return index >= 0 and value <= self._ends[index]


blocklist = NetworkSet(["10.0.0.0/8", "192.0.2.0/24", "198.51.100.0/25"])
print("10.5.5.5" in blocklist, "198.51.100.200" in blocklist)      # True False
```

#### Analyser des adresses d'interfaces issues d'un diagnostic

```python
import ipaddress

lines = ["192.168.1.23/24", "10.0.0.5/8", "fe80::1c2b:3dff:fe4a:5b6c/64", "2001:db8:abcd::10/64"]
for text in lines:
    interface = ipaddress.ip_interface(text)
    kind = "lien-local" if interface.ip.is_link_local else "privée/ULA" if interface.ip.is_private else "globale"
    print(f"{text:32} réseau={interface.network!s:22} {kind}")
```

#### Sûreté : filtre « adresse publique » pour une fonction qui effectue des requêtes (anti-SSRF)

```python
import ipaddress


def is_public_address(text: str) -> bool:
    """Vrai uniquement pour une adresse unicast globale. Déjoue ::ffff:127.0.0.1 et les formes non standard."""
    try:
        address = ipaddress.ip_address(text.strip())
    except ValueError:
        return False                                              # représentation inconnue → refusée
    if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped is not None:
        address = address.ipv4_mapped                             # tester l'IPv4 réelle
    return address.is_global and not address.is_multicast


for candidate in ["8.8.8.8", "127.0.0.1", "10.0.0.1", "169.254.169.254", "100.64.0.1", "::ffff:127.0.0.1",
                  "2130706433", "0x7f.1", "017700000001", "2001:4860:4860::8888"]:
    print(f"{candidate:24} -> {is_public_address(candidate)}")
```

Les formes décimales/hexadécimales/octales (`2130706433`, `0x7f.1`, `017700000001`) sont **rejetées** par `ipaddress` mais **acceptées** par `socket.inet_aton`/la libc/de nombreux clients HTTP : voir 12.

### Cas d'utilisation réels

Plans d'adressage (IPAM), validation de formulaires et de configurations, listes d'autorisation/blocage (pare-feu applicatif, `X-Forwarded-For`, limitations de débit par réseau), analyse de journaux (regroupement par `/24`), outils de scan *autorisé* (génération des cibles d'un `/24`), conversion de plages en CIDR, DNS inverse (`reverse_pointer`), tests de chevauchement entre sites/VPN avant une interconnexion.

### Spécificités Windows

Module identique (pur Python). Différences **autour** du module : les adresses d'interfaces s'obtiennent via `ipconfig`, PowerShell (`Get-NetIPAddress`), `psutil.net_if_addrs()` (volet « Bibliothèques réseau externes » (à venir)) ; les zones IPv6 sont souvent **numériques** (`fe80::1%12`) ; `ping` n'accepte pas les mêmes options ; les masques en notation décimale sont la sortie courante d'`ipconfig` (`ip_interface("192.168.1.23/255.255.255.0")` les accepte).

### Spécificités Linux

Module identique. Sources d'information système : `ip -j addr` (JSON, `json` + `ipaddress`), `/proc/net/*`, `psutil` ; zones IPv6 sous forme de **noms** d'interface (`fe80::1%eth0`) ; routage : `ip route`/`/proc/net/route` (hexadécimal little-endian — `ipaddress.IPv4Address(int.from_bytes(bytes.fromhex(h), "little"))`).

### Sécurité

1. **SSRF** (*Server-Side Request Forgery*) : avant de requêter une URL fournie par un utilisateur, valider l'**adresse IP finale** : refuser loopback, privées, link-local (**`169.254.169.254`** : métadonnées cloud), `0.0.0.0`, multicast, réservées ; traiter `::ffff:a.b.c.d` ([Sûreté : filtre « adresse publique » pour une fonction qui effectue des requêtes (anti-SSRF)](#sûreté--filtre--adresse-publique--pour-une-fonction-qui-effectue-des-requêtes-anti-ssrf)).
2. **Résolution DNS puis connexion** : faire valider l'IP **résolue** *et se connecter à cette même IP* (sinon **DNS rebinding**) ; refuser les redirections vers des adresses internes.
3. **Représentations alternatives** : `2130706433`, `0x7f.0.0.1`, `0177.0.0.1`, `127.1`, `::ffff:7f00:1`… `ipaddress` les rejette (bon), mais d'autres composants (libc `inet_aton`, navigateurs, bibliothèques) les acceptent : **normaliser** avec **le même analyseur** que celui qui effectuera la connexion.
4. **Zéros de tête** : refusés depuis 3.9.5 (CVE-2021-29921) ; sur d'anciennes versions, ambiguïté décimal/octal exploitable pour contourner des listes de blocage.
5. **Ne pas confondre** `is_private` et « non routable » ; utiliser `is_global` pour décider du caractère public (et tester votre version).
6. **En-têtes `X-Forwarded-For`** : jamais fiables sans proxy de confiance ; prendre la dernière adresse ajoutée par **votre** proxy ; valider avec `ip_address`.
7. **Listes de blocage** : réseaux fusionnés (`collapse_addresses`) ; ne pas oublier **IPv6** (et IPv4-mapped).
8. **Pare-feu/ACL** : appartenance par `in` sur des **objets**, pas par préfixe de chaîne (`"10.1" in "10.10.0.1"`, piège).
9. **Déni de service** : ne jamais itérer `hosts()`/`list(network)` sur un réseau fourni par l'utilisateur (un `/8` = 16 M d'adresses ; un `/64` IPv6 = 2⁶⁴) : plafonner (`num_addresses`).
10. **Scan réseau** : uniquement sur des réseaux **autorisés** (cadre légal/contractuel).

### Performance

- Les objets `IPv4Address`/`IPv4Network` sont **légers mais en Python pur** : créer des millions d'objets est coûteux. Pour du module : travailler avec des **entiers** (`int(addr)`), trier, et utiliser `bisect` ([Appartenance rapide à un grand ensemble de réseaux (liste de blocage)](#appartenance-rapide-à-un-grand-ensemble-de-réseaux-liste-de-blocage)).
- `x in network` est en **O(1)** ; tester contre **N** réseaux : O(N) → fusionner (`collapse_addresses`) + `bisect`, ou utiliser un **arbre radix** (`pytricia`, tiers) / `netaddr.IPSet`.
- `list(network)`/`list(network.hosts())` : mémoire proportionnelle à la taille du réseau ; préférer l'itérateur, `islice`, ou `num_addresses`.
- `ipaddress.ip_network(..., strict=False)` coûte peu ; `collapse_addresses` est en O(n log n).
- Éviter `str(address)` répétés dans des boucles critiques ; manipuler les entiers.

### Alternatives {#alternatives-ipaddress}

| Besoin | Outil |
|---|---|
| Ensembles d'IP/plages, notation glob, MAC (EUI) | **`netaddr`** (`IPSet`, `IPRange`, `EUI`) |
| Recherche de préfixe le plus long, très gros volumes | `pytricia`, `py-radix`, `iptrie` |
| Calcul rapide en CLI | `ipcalc`, `sipcalc` |
| Analyse bas niveau (octets) | `socket.inet_pton`/`inet_ntop` ([`socket`](#module-socket--programmation-réseau-bas-niveau)), `struct` |
| Informations WHOIS/ASN | `ipwhois`, `pyasn` |
| Géolocalisation d'IP | `geoip2` + bases MaxMind |
| Interfaces locales | `psutil`, `netifaces`, `ifaddr` (volet « Bibliothèques réseau externes » (à venir)) |

### Comparaisons

| Critère | `ipaddress` | `socket.inet_*` | `netaddr` |
|---|---|---|---|
| Rôle | calculs et validation (objets) | conversions texte ↔ binaire (C) | calculs étendus (ensembles, plages, MAC) |
| Validation stricte | **oui** (rejette les formes ambiguës) | `inet_aton` **laxiste** ; `inet_pton` strict | configurable (`INET_PTON`, `NOHOST`…) |
| Objets réseaux/sous-réseaux | **oui** | non | oui (+ `IPSet`) |
| Dépendance | aucune | aucune | tierce |
| Opérations ensemblistes | `collapse`/`address_exclude` | non | **`IPSet`** (union, intersection, différence) |

| Calcul | Formule |
|---|---|
| Adresses d'un `/n` IPv4 | `2^(32−n)` |
| Hôtes utilisables | `2^(32−n) − 2` (`/31` : 2, `/32` : 1) |
| Nombre de sous-réseaux `/m` dans un `/n` | `2^(m−n)` |
| Préfixe pour `h` hôtes | `32 − ceil(log2(h + 2))` |
| Saut dans l'octet concerné | `256 − valeur_octet_masque` |

### Références officielles

**Références** : https://docs.python.org/3/library/ipaddress.html · https://docs.python.org/3/howto/ipaddress.html · RFC 1918 (adresses privées), RFC 4632 (CIDR), RFC 4291 (adressage IPv6), RFC 6598 (CGNAT), RFC 5737 (documentation IPv4), RFC 3849 (documentation IPv6) · https://netaddr.readthedocs.io/

## Module `socket` : programmation réseau bas niveau

> **Note de vérification.** Rédigé à partir de la documentation officielle (https://docs.python.org/3/library/socket.html) telle que je la connais, sans relecture en ligne pendant la rédaction. Les constantes et options varient **beaucoup** selon le système : toujours tester la présence avec `hasattr(socket, "NOM")`. Points incertains marqués *(à vérifier)*.

> **Notes sur le cahier des charges.**
> - `socket.send()`, `recv()`, `bind()`, `listen()`, `accept()`, `connect()`, `shutdown()`, `close()`, `settimeout()`, `setsockopt()`, `makefile()`, `getpeername()`, etc. sont des **méthodes d'un objet socket**, pas des fonctions du module ; elles sont documentées dans la rubrique [Explication individuelle de chaque API](#explication-individuelle-de-chaque-api-ipaddress) sous cette forme.
> - `socket.error` est un **alias** de `OSError` (depuis 3.3) ; `socket.timeout` est un alias de `TimeoutError` depuis 3.10 (sous-classe d'`OSError` avant).
> - `socket.create_server()` n'existe **que depuis 3.8**.

> **Note de vérification.** Les exemples de ce module n'ont **pas été exécutés** pendant la rédaction ; ils ont été relus mais **testez-les** avant usage. Les comportements dépendant du système (`SO_REUSEADDR`, `AF_UNIX` sous Windows, ICMP brut, IPv6 link-local…) sont signalés *(à vérifier)*. Cette partie suppose acquise la référence de l'API `socket` présentée plus haut.

> **Cadre d'usage.** Les outils de ce module (vérificateur de ports, ICMP brut, proxy TCP) ne doivent être utilisés que sur **vos propres machines et réseaux** ou avec une **autorisation écrite** explicite. Les exemples réseau utilisent la boucle locale ou les plages de documentation (RFC 5737 / RFC 3849).

### Présentation

`socket` est l'interface **de bas niveau** de Python vers l'API de sockets du système (BSD sockets / Winsock). Un **socket** est un **point de terminaison de communication** identifié par un **descripteur** : on peut y écrire et y lire des octets qui transitent par le réseau (ou entre processus locaux).

Presque tout le réseau en Python repose dessus : `http.client`, `urllib`, `ssl`, `socketserver`, `asyncio`, `requests`, `paramiko`, etc. Le comprendre permet de **déboguer** n'importe quelle bibliothèque réseau et d'écrire des protocoles sur mesure.

> Le module ne gère **pas** le chiffrement (voir `ssl`, [module associé](#module-ssl--tls-et-connexions-sécurisées)), ni les formats applicatifs (HTTP, DNS, SSH…), ni la concurrence (voir `selectors`, `asyncio`, `threading`).

### Objectif

À l'issue de cette partie vous saurez :
- Créer des **clients** et **serveurs** TCP et UDP, en IPv4 et IPv6.
- Résoudre noms et services (`getaddrinfo`) **correctement** (sans supposer IPv4).
- Gérer **timeouts**, mode **bloquant/non bloquant**, erreurs et fermeture propre.
- Définir un **protocole applicatif** par-dessus TCP (trames, longueur, délimiteurs).
- Écrire des serveurs **multi-clients** (threads, `selectors`).
- Utiliser sockets **Unix**, **raw** (cadre autorisé), options (`setsockopt`).
- Déboguer (`ss`, `netstat`, Wireshark, `tcpdump`, journaux).

### Installation

Aucune : module intégré (extension C `_socket` + enveloppe Python `socket.py`).

### Importation

```python
import socket
import errno                 # codes d'erreur symboliques (ECONNREFUSED…)
import select, selectors     # attente d'événements (Partie 8)
import struct                # encodage de trames binaires (Partie 8)
```

### Architecture et fonctionnement

#### Le modèle en couches

```mermaid
flowchart TB
    A["Application : HTTP, DNS, SSH, protocole maison"] --> T["Transport : TCP / UDP (ports)"]
    T --> I["Internet : IPv4 / IPv6 (adresses)"]
    I --> L["Liaison : Ethernet, Wi-Fi (MAC)"]
    S["API socket : Python ⇄ noyau"] -. "frontière applicative" .- T
```

Un socket « parle » à la couche **transport** : on choisit TCP (`SOCK_STREAM`) ou UDP (`SOCK_DGRAM`) ; le noyau gère IP et les couches inférieures. Un socket **raw** (`SOCK_RAW`) donne accès direct à IP/ICMP (privilèges requis).

#### Une connexion est identifiée par 5 éléments

`(protocole, IP locale, port local, IP distante, port distant)`. Plusieurs clients peuvent donc se connecter au **même port** du serveur : chaque connexion acceptée a son propre socket.

#### TCP vs UDP

| Critère | TCP (`SOCK_STREAM`) | UDP (`SOCK_DGRAM`) |
|---|---|---|
| Connexion | Oui (établissement en 3 temps, SYN/SYN-ACK/ACK) | Non |
| Fiabilité | Livraison fiable, ordonnée, sans doublon | **Aucune** (perte, doublon, désordre possibles) |
| Frontières de messages | **Non** : flux d'octets | **Oui** : un `sendto` = un datagramme |
| Contrôle de flux/congestion | Oui | Non |
| Taille | Flux continu | Datagramme ≤ ~65 507 octets (IPv4) ; en pratique ≤ MTU (~1472 octets de charge utile sur Ethernet) pour éviter la fragmentation |
| Usages | HTTP, SSH, SMTP, bases de données | DNS, NTP, DHCP, voix/vidéo, jeux, découverte de services |

 **TCP n'a pas de notion de message.** Un `send(b"AAAA")` suivi de `send(b"BBBB")` peut être lu par un seul `recv()` → `b"AAAABBBB"`, ou en plusieurs morceaux. Il **faut** un protocole applicatif (longueur préfixée, délimiteur) — voir le module [`socket`](#module-socket--programmation-réseau-bas-niveau).

#### Cycle de vie TCP (serveur et client)

```mermaid
sequenceDiagram
    participant S as Serveur
    participant C as Client
    S->>S: socket() / bind() / listen()
    C->>C: socket()
    C->>S: connect()  (SYN, SYN-ACK, ACK)
    S->>S: accept() → nouveau socket de connexion
    C->>S: send()/sendall()
    S->>C: recv() puis send()
    C->>S: shutdown(SHUT_WR) / close()  (FIN)
    S->>C: recv() == b"" (fin de flux) puis close()
```

États TCP à connaître pour le débogage : `LISTEN`, `SYN_SENT`, `ESTABLISHED`, `FIN_WAIT`, `CLOSE_WAIT` (le pair a fermé, **vous n'avez pas encore fermé** → fuite de sockets), `TIME_WAIT` (après fermeture active : bloque temporairement la réutilisation d'un port sans `SO_REUSEADDR`).

#### Formats d'adresses (`address`)

| Famille | Format Python | Remarques |
|---|---|---|
| `AF_INET` | `(host: str, port: int)` | `host=''` = toutes les interfaces IPv4 (`INADDR_ANY`) ; `'<broadcast>'` = diffusion ; `'0.0.0.0'` idem `''` |
| `AF_INET6` | `(host, port, flowinfo, scope_id)` — `(host, port)` accepté | `'::'` = toutes interfaces IPv6 ; `scope_id` pour les adresses **link-local** (`fe80::…%eth0`) |
| `AF_UNIX` Linux/macOS | `str` (chemin) ou `bytes` | Linux : nom **abstrait** si le premier octet est `\0` ; chemin ≲ 104–108 octets |
| `AF_PACKET` Linux | `(ifname, proto[, pkttype[, hatype[, addr]]])` | Trames Ethernet brutes (root) |
| `AF_NETLINK` Linux | `(pid, groups)` | Communication noyau |
| `AF_BLUETOOTH`, `AF_CAN`, `AF_VSOCK`, `AF_HYPERV`… | spécifiques | selon plateforme/version |

**Ports** : `0` = laisser le système choisir (**port éphémère**) ; ports **< 1024** privilégiés (root/administrateur sous Unix) ; plage éphémère typique : Linux `32768–60999` (`/proc/sys/net/ipv4/ip_local_port_range`), Windows `49152–65535`.

#### Ordre des octets

Les entiers « sur le fil » sont en **ordre réseau** (*big-endian*). `socket.htons/htonl/ntohs/ntohl` convertissent ; pour des protocoles complets : `struct` avec le préfixe `!` (voir le module [`socket`](#module-socket--programmation-réseau-bas-niveau)).

#### Résolution de noms et IPv6

Ne **jamais** écrire du code qui suppose IPv4. La fonction moderne est **`getaddrinfo`** : elle renvoie **toutes** les adresses (IPv6 et IPv4) utilisables ; `create_connection` essaie chacune en séquence ; pour un serveur, `create_server(..., family=AF_INET6, dualstack_ipv6=True)` accepte IPv4 et IPv6 sur un même socket (si la plateforme le permet).

#### Bloquant, avec délai, non bloquant

| Mode | Appel | Comportement |
|---|---|---|
| **Bloquant** (défaut) | `settimeout(None)` / `setblocking(True)` | `accept`/`recv`/`connect` attendent indéfiniment |
| **Avec délai** | `settimeout(secondes)` | Lève `TimeoutError` (alias `socket.timeout`) après le délai |
| **Non bloquant** | `settimeout(0.0)` / `setblocking(False)` | Retourne tout de suite ; lève `BlockingIOError` si l'opération ne peut pas aboutir immédiatement |

Pour **servir plusieurs clients** : un thread par client, `selectors` (multiplexage), ou `asyncio`.

#### Exceptions — hiérarchie utile

```
OSError  (alias socket.error)
├── socket.gaierror        (erreurs de getaddrinfo : nom inconnu, service inconnu…)
├── socket.herror          (erreurs d'adresse : gethostbyaddr, gethostbyname_ex…)
├── TimeoutError           (alias socket.timeout depuis 3.10)
├── ConnectionError
│   ├── ConnectionRefusedError   (ECONNREFUSED : personne n'écoute sur ce port)
│   ├── ConnectionResetError     (ECONNRESET : le pair a réinitialisé la connexion)
│   ├── ConnectionAbortedError   (ECONNABORTED)
│   └── BrokenPipeError          (EPIPE : écriture sur une connexion fermée)
├── BlockingIOError        (EAGAIN/EWOULDBLOCK/EINPROGRESS : mode non bloquant)
├── InterruptedError       (EINTR ; relancé automatiquement depuis 3.5, PEP 475)
├── FileNotFoundError, PermissionError (EACCES : port privilégié, raw sans droits), …
```

Codes `errno` fréquents (valeurs **différentes** entre systèmes → utiliser les noms de `errno`) :

| Nom | Linux | Windows (Winsock) | Sens |
|---|---|---|---|
| `errno.ECONNREFUSED` | 111 | 10061 | Connexion refusée |
| `errno.EADDRINUSE` | 98 | 10048 | Adresse/port déjà utilisé |
| `errno.EADDRNOTAVAIL` | 99 | 10049 | Adresse locale invalide pour `bind` |
| `errno.ETIMEDOUT` | 110 | 10060 | Délai TCP dépassé |
| `errno.EHOSTUNREACH` / `ENETUNREACH` | 113 / 101 | 10065 / 10051 | Hôte / réseau injoignable |
| `errno.EWOULDBLOCK` (= `EAGAIN` sous Linux) | 11 | 10035 | Opération non terminée (non bloquant) |
| `errno.EINPROGRESS` | 115 | 10036 | `connect` non bloquant en cours |
| `errno.ECONNRESET` | 104 | 10054 | Réinitialisation par le pair |
| `errno.EPIPE` | 32 | — (10053/10054) | Écriture sur connexion rompue |
| `errno.EACCES` | 13 | 10013 | Permission refusée |

### API complète et inventaire

#### Fonctions du module

| API | Signature | Dispo |
|---|---|---|
| `socket.socket` | `socket(family=AF_INET, type=SOCK_STREAM, proto=0, fileno=None)` | tous |
| `socket.create_connection` | `create_connection(address, timeout=GLOBAL_DEFAULT, source_address=None, *, all_errors=False)` | tous ; `all_errors` : 3.11 |
| `socket.create_server` | `create_server(address, *, family=AF_INET, backlog=None, reuse_port=False, dualstack_ipv6=False)` | **3.8** |
| `socket.has_dualstack_ipv6` | `has_dualstack_ipv6()` | 3.8 |
| `socket.socketpair` | `socketpair([family[, type[, proto]]])` | tous (Windows 3.5+) |
| `socket.fromfd` | `fromfd(fd, family, type, proto=0)` | tous |
| `socket.fromshare` | `fromshare(data)` | Windows 3.3 |
| `socket.gethostname` | `gethostname()` | tous |
| `socket.gethostbyname` | `gethostbyname(hostname)` (IPv4 seulement) | tous |
| `socket.gethostbyname_ex` | `gethostbyname_ex(hostname)` → `(nom, alias, [ip…])` | tous |
| `socket.gethostbyaddr` | `gethostbyaddr(ip_address)` → `(nom, alias, [ip…])` | tous |
| `socket.getaddrinfo` | `getaddrinfo(host, port, family=0, type=0, proto=0, flags=0)` | tous |
| `socket.getnameinfo` | `getnameinfo(sockaddr, flags)` → `(host, service)` | tous |
| `socket.getfqdn` | `getfqdn([name])` | tous |
| `socket.getservbyname` / `getservbyport` | `getservbyname(name[, proto])` / `getservbyport(port[, proto])` | tous |
| `socket.getprotobyname` | `getprotobyname(name)` | tous |
| `socket.getdefaulttimeout` / `setdefaulttimeout` | `(…)` | tous |
| `socket.sethostname` | `sethostname(name)` | Linux (privilèges) |
| `socket.if_nameindex`, `if_nametoindex`, `if_indextoname` | | Linux/macOS ; Windows 3.8 |
| `socket.inet_aton`, `inet_ntoa` | IPv4 ↔ 4 octets (**laxiste**) | tous |
| `socket.inet_pton`, `inet_ntop` | `(af, texte)` ↔ octets (**strict**) | Linux/macOS ; Windows 3.4 |
| `socket.htons`, `htonl`, `ntohs`, `ntohl` | Conversion d'ordre d'octets | tous |
| `socket.close(fd)` | Ferme un descripteur | 3.7 |
| `socket.CMSG_LEN`, `CMSG_SPACE` | Messages auxiliaires (`sendmsg`/`recvmsg`) | Unix |
| `socket.send_fds`, `recv_fds` | Passage de descripteurs par socket Unix | Linux/macOS 3.9 |

#### Méthodes et attributs d'un objet `socket`

| Catégorie | Éléments |
|---|---|
| Connexion | `bind`, `listen`, `accept`, `connect`, `connect_ex` |
| Envoi | `send`, `sendall`, `sendto`, `sendmsg`, `sendmsg_afalg`, `sendfile` |
| Réception | `recv`, `recv_into`, `recvfrom`, `recvfrom_into`, `recvmsg`, `recvmsg_into` |
| Fermeture | `shutdown`, `close`, `detach` |
| Duplication / descripteur | `dup`, `fileno`, `get_inheritable`, `set_inheritable` |
| Mode / délai | `setblocking`, `getblocking` (3.7), `settimeout`, `gettimeout` |
| Options | `setsockopt`, `getsockopt` |
| Informations | `getpeername`, `getsockname`, attributs `family`, `type`, `proto` |
| Fichier | `makefile` |
| Windows | `ioctl`, `share` |
| Protocole | `__enter__`/`__exit__` (contexte), `__del__` (avertit si non fermé) |

#### Constantes (par catégories)

| Catégorie | Constantes |
|---|---|
| Familles | `AF_INET`, `AF_INET6`, `AF_UNSPEC`, `AF_UNIX` Linux/macOS, `AF_PACKET` Linux, `AF_NETLINK` Linux, `AF_CAN`, `AF_BLUETOOTH`, `AF_VSOCK` (3.7), `AF_HYPERV` Windows (3.12) |
| Types | `SOCK_STREAM`, `SOCK_DGRAM`, `SOCK_RAW`, `SOCK_RDM`, `SOCK_SEQPACKET`, drapeaux `SOCK_NONBLOCK`, `SOCK_CLOEXEC` Linux |
| Protocoles IP | `IPPROTO_IP`, `IPPROTO_TCP`, `IPPROTO_UDP`, `IPPROTO_ICMP`, `IPPROTO_ICMPV6`, `IPPROTO_IPV6`, `IPPROTO_RAW` |
| Niveaux d'options | `SOL_SOCKET`, `SOL_IP`, `SOL_TCP`, `SOL_UDP` |
| Options `SOL_SOCKET` | `SO_REUSEADDR`, `SO_REUSEPORT` Linux/macOS, `SO_KEEPALIVE`, `SO_BROADCAST`, `SO_RCVBUF`, `SO_SNDBUF`, `SO_LINGER`, `SO_ERROR`, `SO_TYPE`, `SO_RCVTIMEO`, `SO_SNDTIMEO`, `SO_EXCLUSIVEADDRUSE` Windows, `SO_BINDTODEVICE` Linux |
| Options TCP | `TCP_NODELAY`, `TCP_KEEPIDLE`, `TCP_KEEPINTVL`, `TCP_KEEPCNT` (Linux ; Windows partiellement selon version), `TCP_KEEPALIVE` macOS, `TCP_USER_TIMEOUT` Linux, `TCP_FASTOPEN`, `TCP_QUICKACK` Linux, `TCP_CORK` Linux |
| Options IP/IPv6 | `IP_TTL`, `IP_TOS`, `IP_MULTICAST_TTL`, `IP_MULTICAST_LOOP`, `IP_MULTICAST_IF`, `IP_ADD_MEMBERSHIP`, `IP_DROP_MEMBERSHIP`, `IP_HDRINCL`, `IPV6_V6ONLY`, `IPV6_JOIN_GROUP`, `IPV6_LEAVE_GROUP`, `IPV6_UNICAST_HOPS`, `IPV6_MULTICAST_HOPS` |
| `shutdown` | `SHUT_RD`, `SHUT_WR`, `SHUT_RDWR` |
| Drapeaux `send`/`recv` | `MSG_PEEK`, `MSG_WAITALL`, `MSG_DONTWAIT`, `MSG_OOB`, `MSG_TRUNC`, `MSG_NOSIGNAL` Linux, `MSG_MORE` Linux |
| `getaddrinfo` | `AI_PASSIVE`, `AI_CANONNAME`, `AI_NUMERICHOST`, `AI_NUMERICSERV`, `AI_ADDRCONFIG`, `AI_V4MAPPED`, `AI_ALL` ; codes d'erreur `EAI_*` |
| `getnameinfo` | `NI_NUMERICHOST`, `NI_NUMERICSERV`, `NI_NAMEREQD`, `NI_DGRAM`, `NI_NOFQDN` |
| Adresses | `INADDR_ANY`, `INADDR_BROADCAST`, `INADDR_LOOPBACK` (entiers) |
| Divers | `SOMAXCONN`, `has_ipv6`, `SIO_RCVALL`/`RCVALL_ON`/`RCVALL_OFF` Windows, `SIO_KEEPALIVE_VALS` Windows, `SIO_LOOPBACK_FAST_PATH` Windows |

#### Exceptions

`socket.error` (= `OSError`), `socket.herror`, `socket.gaierror`, `socket.timeout` (= `TimeoutError` depuis 3.10), et les sous-classes d'`OSError` de [Exceptions — hiérarchie utile](#exceptions--hiérarchie-utile).

### Explication individuelle de chaque API

> Convention de ce module : les exemples utilisent la **boucle locale** (`127.0.0.1`, `::1`) ou les adresses de **documentation** (RFC 5737 : `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` ; RFC 3849 : `2001:db8::/32`). Les résolutions de noms publics (ex. `example.com`) nécessitent un accès réseau.

#### Créer des sockets

##### `socket.socket(family=AF_INET, type=SOCK_STREAM, proto=0, fileno=None)`

- **Description.** Crée un socket (non connecté).
- **Paramètres.**

| Paramètre | Type | Défaut | Rôle |
|---|---|---|---|
| `family` | `AddressFamily`/`int` | `AF_INET` | Famille d'adresses |
| `type` | `SocketKind`/`int` | `SOCK_STREAM` | TCP / UDP / raw… (peut être combiné avec `SOCK_NONBLOCK`/`SOCK_CLOEXEC` Linux) |
| `proto` | `int` | `0` | Protocole (0 = déduit ; requis pour raw : `IPPROTO_ICMP`…) |
| `fileno` | `int | None` | `None` | Reprend un descripteur existant (alors `family`/`type`/`proto` détectés automatiquement depuis 3.7) |

- **Retour.** Objet `socket.socket` ; **gestionnaire de contexte** (`with` → `close()` à la sortie).
- **Attributs.** `family`, `type`, `proto` : **énumérations** (`AddressFamily.AF_INET`, `SocketKind.SOCK_STREAM`).
- **Exceptions.** `OSError` : `EAFNOSUPPORT` (famille non supportée, ex. IPv6 désactivé), `EACCES`/`PermissionError` (raw sans privilèges), `EMFILE` (trop de descripteurs ouverts).
- **Non héritable** par défaut dans les processus enfants (3.4+).

```python
import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as tcp:        # TCP/IPv4
    print(tcp.family, tcp.type, tcp.proto, tcp.fileno())              # AddressFamily.AF_INET SocketKind.SOCK_STREAM 0 <n>
with socket.socket(socket.AF_INET6, socket.SOCK_DGRAM) as udp6:       # UDP/IPv6
    print(udp6.family.name, udp6.type.name)
```

**Erreurs fréquentes.** Ne pas fermer le socket (fuite de descripteurs ; `ResourceWarning` à la destruction) ; supposer IPv6 disponible (vérifier `socket.has_ipv6` ou capturer `OSError`) ; passer des entiers au lieu des constantes.

**Cas d'usage.** Contrôle total (options, protocole non standard) ; pour les cas simples, préférer `create_connection`/`create_server`.

##### `socket.create_connection(address, timeout=GLOBAL_DEFAULT, source_address=None, *, all_errors=False)`

- **Description.** Se connecte en **TCP** à `address=(host, port)` : résout le nom via `getaddrinfo`, **essaie chaque adresse** (IPv6 puis IPv4 selon le système) jusqu'au succès.
- **Paramètres.** `timeout` : délai **de la connexion et ensuite des opérations** sur ce socket (le délai reste actif après `connect`) ; `source_address=(host, port)` : adresse locale à lier ; `all_errors=True` (3.11) : en cas d'échec, lève un `ExceptionGroup` avec toutes les erreurs au lieu de la dernière seule.
- **Retour.** Socket **connecté**. `TCP_NODELAY` **n'est pas** activé automatiquement.
- **Exceptions.** `ConnectionRefusedError`, `TimeoutError`, `socket.gaierror` (nom non résolu), `OSError`.

```python
import socket

try:
    with socket.create_connection(("127.0.0.1", 9), timeout=2.0) as connection:     # port 9 : rarement ouvert
        connection.sendall(b"ping")
except ConnectionRefusedError:
    print("aucun service n'écoute sur 127.0.0.1:9")
except TimeoutError:
    print("délai dépassé")
except socket.gaierror as exc:
    print("résolution impossible :", exc)
```

**Erreurs fréquentes.** Oublier le `timeout` (blocage indéfini si l'hôte ne répond pas) ; capturer uniquement `ConnectionRefusedError` (oublie `TimeoutError`, `gaierror`, `OSError`).

##### `socket.create_server(address, *, family=AF_INET, backlog=None, reuse_port=False, dualstack_ipv6=False)` (3.8)

- **Description.** Raccourci qui fait `socket()` + options + `bind()` + `listen()`.
- **Paramètres.** `address` : adresse locale ; `family` ; `backlog` (`None` = valeur par défaut du système/`listen()` sans argument) ; `reuse_port=True` : `SO_REUSEPORT` (Linux ≥ 3.9, macOS ; non disponible Windows : `ValueError`) ; `dualstack_ipv6=True` : socket IPv6 acceptant aussi **IPv4** (désactive `IPV6_V6ONLY`) ; exige `family=AF_INET6` (sinon `ValueError`) et `socket.has_dualstack_ipv6()`.
- **Comportement.** Sous POSIX, active `SO_REUSEADDR` (évite `Address already in use` après un redémarrage). **Sous Windows, ne l'active pas** (voir [Options des sockets](#options-des-sockets) : sémantique dangereuse).
- **Retour.** Socket à l'écoute. **Exceptions.** `OSError` (`EADDRINUSE`, `EACCES` pour un port < 1024 sans droits, `EADDRNOTAVAIL`).

```python
import socket

with socket.create_server(("127.0.0.1", 0)) as server:          # port 0 = éphémère
    host, port = server.getsockname()
    print("écoute sur", host, port)

if socket.has_dualstack_ipv6():
    with socket.create_server(("::", 0), family=socket.AF_INET6, dualstack_ipv6=True) as server:
        print("IPv4 + IPv6 :", server.getsockname()[:2])
```

##### `socket.has_dualstack_ipv6()` (3.8) et `socket.has_ipv6`

`has_ipv6` : `True` si Python a été compilé avec le support IPv6 (≠ réseau IPv6 réellement configuré). `has_dualstack_ipv6()` : la plateforme accepte les sockets à double pile.

##### `socket.socketpair([family[, type[, proto]]])`

Retourne **deux sockets déjà connectés** entre eux (défaut : `AF_UNIX`/`SOCK_STREAM` sur Unix ; boucle locale TCP sous Windows depuis 3.5). Idéal pour la **communication interne** (réveil d'une boucle d'événements, tests).

```python
import socket
left, right = socket.socketpair()
with left, right:
    left.sendall(b"hello")
    print(right.recv(16))        # b'hello'
```

##### `socket.fromfd(fd, family, type, proto=0)` / `socket.fromshare(data)` Windows

`fromfd` **duplique** le descripteur et en fait un socket (utile pour des sockets hérités : `systemd`, `inetd`). `fromshare` + `sock.share(pid)` (Windows) transmettent un socket à un autre processus.

#### Noms, adresses, services (résolution)

> Ces fonctions **bloquent** pendant les requêtes DNS (jusqu'à plusieurs secondes) et ne sont **pas** asynchrones. Dans `asyncio` : `loop.getaddrinfo()`. Le délai par défaut (`setdefaulttimeout`) **ne s'applique pas** à la résolution.

##### `socket.gethostname()`

Nom de la machine (hostname). **Retour** `str`. Pas de requête réseau. (`platform.node()` équivaut.) Windows/Linux différent du **FQDN**.

##### `socket.gethostbyname(hostname)` — **IPv4 seulement**

`gethostbyname("example.com")` → `'93.184.216.34'`-like (valeur variable). `socket.gaierror` si non résolu. **N'accepte pas IPv6** ; préférer `getaddrinfo`. `gethostbyname("localhost")` → `'127.0.0.1'`.

##### `socket.gethostbyname_ex(hostname)` → `(nom_canonique, [alias], [adresses_ipv4])`

```python
print(socket.gethostbyname_ex("localhost"))      # ('localhost', [], ['127.0.0.1'])
```

##### `socket.gethostbyaddr(ip_address)` → `(nom, [alias], [adresses])`

Résolution **inverse** (requête PTR). `socket.herror` si aucune entrée ; accepte IPv4 et IPv6.

```python
try:
    print(socket.gethostbyaddr("127.0.0.1"))
except socket.herror as exc:
    print("pas de nom inverse :", exc)
```

 Un nom inverse est **déclaratif** (contrôlé par le propriétaire de l'IP) : ne jamais l'utiliser comme preuve d'identité sans **vérification aller-retour** (résoudre le nom obtenu et vérifier qu'il redonne l'IP).

##### `socket.getaddrinfo(host, port, family=0, type=0, proto=0, flags=0)` — **la fonction de référence**

- **Paramètres.** `host` : nom, adresse littérale, ou `None` (avec `AI_PASSIVE` → adresse « joker » pour un serveur) ; `port` : entier, **nom de service** (`"http"`) ou `None` ; `family` : `AF_UNSPEC` (0) = toutes ; `type` : filtrer `SOCK_STREAM`/`SOCK_DGRAM` (sinon une entrée par type) ; `flags` : combinaison de :

| Drapeau | Effet |
|---|---|
| `AI_PASSIVE` | Adresse pour `bind` (host `None` → `0.0.0.0`/`::`) |
| `AI_CANONNAME` | Remplit `canonname` (1er résultat) |
| `AI_NUMERICHOST` | `host` doit être une adresse **numérique** (aucune requête DNS ; utile pour valider sans réseau) |
| `AI_NUMERICSERV` | `port` doit être **numérique** |
| `AI_ADDRCONFIG` | Ne renvoie IPv4/IPv6 que si la machine a une adresse de ce type configurée |
| `AI_V4MAPPED`, `AI_ALL` | Adresses IPv4-mapped en IPv6 |

- **Retour.** Liste de 5-uplets `(family, type, proto, canonname, sockaddr)`.
- **Exceptions.** `socket.gaierror` (`EAI_NONAME` : nom inconnu ; `EAI_SERVICE` ; `EAI_AGAIN` : échec temporaire DNS ; `EAI_FAMILY`…).

```python
import socket

for family, kind, proto, canonical, sockaddr in socket.getaddrinfo("localhost", 80, type=socket.SOCK_STREAM):
    print(family.name, kind.name, sockaddr)                       # AF_INET6 ... ('::1', 80, 0, 0)  /  AF_INET ... ('127.0.0.1', 80)

# Adresses pour un SERVEUR (bind) :
for family, kind, proto, _, sockaddr in socket.getaddrinfo(None, 8080, type=socket.SOCK_STREAM, flags=socket.AI_PASSIVE):
    print(family.name, sockaddr)

# Validation d'adresse numérique SANS DNS :
def is_ip_literal(text: str) -> bool:
    try:
        socket.getaddrinfo(text, None, flags=socket.AI_NUMERICHOST)
        return True
    except socket.gaierror:
        return False
```

**Modèle de client robuste (ce que fait `create_connection`)** :

```python
import socket

def connect_any(host: str, port: int, timeout: float = 5.0) -> socket.socket:
    last_error: OSError | None = None
    for family, kind, proto, _, sockaddr in socket.getaddrinfo(host, port, type=socket.SOCK_STREAM):
        sock = socket.socket(family, kind, proto)
        try:
            sock.settimeout(timeout)
            sock.connect(sockaddr)
            return sock
        except OSError as exc:
            last_error = exc
            sock.close()
    raise last_error or OSError(f"aucune adresse pour {host}")
```

##### `socket.getnameinfo(sockaddr, flags)` → `(hôte, service)`

Opération **inverse** de `getaddrinfo` : `sockaddr` = `(ip, port)` (ou 4-uplet IPv6). `flags` : `NI_NUMERICHOST` (ne pas résoudre le nom), `NI_NUMERICSERV` (port numérique), `NI_NAMEREQD` (erreur si pas de nom), `NI_DGRAM` (service UDP), `NI_NOFQDN`.

```python
print(socket.getnameinfo(("127.0.0.1", 80), socket.NI_NUMERICHOST | socket.NI_NUMERICSERV))   # ('127.0.0.1', '80')
print(socket.getnameinfo(("127.0.0.1", 80), 0))                                               # ('localhost', 'http') (selon système)
```

##### `socket.getfqdn([name])`

Nom de domaine **pleinement qualifié** (`name` vide → machine locale). Peut effectuer des requêtes DNS inverses (lent) ; retourne le nom simple si rien de mieux.

##### `socket.getservbyname(servicename[, protocolname])` / `socket.getservbyport(port[, protocolname])`

Consultent la base de services (Linux `/etc/services` ; Windows `%SystemRoot%\System32\drivers\etc\services`). `OSError` si inconnu.

```python
print(socket.getservbyname("https", "tcp"), socket.getservbyname("domain", "udp"))   # 443 53
print(socket.getservbyport(22, "tcp"))                                              # 'ssh'
```

##### `socket.getprotobyname(protocolname)`

Numéro de protocole IP : `getprotobyname("tcp")` → `6`, `"udp"` → `17`, `"icmp"` → `1`. Utile pour `socket(AF_INET, SOCK_RAW, proto)`.

#### Conversions d'adresses et d'octets

##### `socket.inet_aton(ip_string)` → `bytes` (4) / `socket.inet_ntoa(packed_ip)` → `str`

Conversion IPv4 texte ↔ 4 octets. **`inet_aton` est laxiste** (comme la libc) : il accepte des formes **non standard** (`'127.1'`, `'0x7f.1'`, `'017700000001'`, entier décimal) ; **`inet_ntoa(b"\x7f\x00\x00\x01")`** → `'127.0.0.1'` (exige exactement 4 octets, `OSError` sinon).

```python
print(socket.inet_aton("127.1"))                        # b'\x7f\x00\x00\x01'  ← accepté !
print(socket.inet_aton("0x7f.1"), socket.inet_aton("2130706433"))
print(socket.inet_ntoa(b"\xc0\x00\x02\x01"))            # 192.0.2.1
```

 Ne pas utiliser `inet_aton` pour **valider** des entrées (voir [`ipaddress`](#module-ipaddress--adresses-ip-réseaux-et-subnetting) : `ipaddress` est strict).

##### `socket.inet_pton(address_family, ip_string)` / `socket.inet_ntop(address_family, packed_ip)`

Version **stricte** et **compatible IPv6** : `AF_INET` (4 octets) ou `AF_INET6` (16 octets). `OSError` pour une forme invalide.

```python
packed = socket.inet_pton(socket.AF_INET6, "2001:db8::1")
print(packed.hex(), socket.inet_ntop(socket.AF_INET6, packed))     # 20010db8000000000000000000000001  2001:db8::1
try:
    socket.inet_pton(socket.AF_INET, "127.1")
except OSError:
    print("forme non standard refusée")
```

##### `socket.htons(x)`, `htonl(x)`, `ntohs(x)`, `ntohl(x)`

16/32 bits, **hôte → réseau** (`h…`) et **réseau → hôte** (`n…`). Sur une machine petit-boutiste (x86/ARM courants), `htons(80)` = `20480` (`0x5000`). Sur machine grand-boutiste : identité. Préférer `struct.pack("!H", 80)`.

```python
import struct
print(socket.htons(80), struct.pack("!H", 80).hex(), struct.unpack("!H", struct.pack("!H", 80))[0])
```

#### Établir une communication

##### `sock.bind(address)`

Associe le socket à une **adresse locale** (adresse, port). `OSError` : `EADDRINUSE` (port pris), `EACCES` (port < 1024 sans privilège ; Windows aussi si exclusif), `EADDRNOTAVAIL` (IP non locale), `gaierror` (nom non résolu). `bind(("", 0))` / `("127.0.0.1", 0)` → port éphémère (lire `getsockname()`).

- **Adresse d'écoute et exposition** : `127.0.0.1` (**local seulement**), `0.0.0.0`/`''` (**toutes** interfaces IPv4 : exposé au réseau), `::` (IPv6), une IP précise (interface donnée).
- Pour un client, `bind` est **facultatif** (le système choisit le port source) ; utile pour imposer l'**interface** de sortie.

##### `sock.listen([backlog])`

Passe le socket **TCP** en écoute. `backlog` : taille de la file des connexions **en attente d'`accept`** (défaut raisonnable : `min(SOMAXCONN, 128)` ; optionnel depuis 3.5). Si la file est pleine, les nouveaux `SYN` sont ignorés/refusés (connexions lentes côté client). Ne s'applique pas à UDP.

##### `sock.accept()` → `(conn, address)`

Attend une connexion entrante ; retourne un **nouveau socket** `conn` (dédié au client) et l'adresse du client (`(ip, port)` ou 4-uplet IPv6). Le socket d'écoute reste disponible. `conn` est **non héritable**.

- **Mode du nouveau socket** : si le socket d'écoute avait un délai et que le délai par défaut du module est `None`, `conn` est créé en mode **bloquant** (sans délai) ; **définir explicitement** `conn.settimeout(...)` dès l'acceptation.
- **Exceptions.** `TimeoutError`, `BlockingIOError` (non bloquant), `OSError` (`EMFILE`, `ECONNABORTED`, `EINVAL` si le socket n'écoute pas, ou fermé depuis un autre thread).

```python
import socket

with socket.create_server(("127.0.0.1", 0)) as server:
    server.settimeout(0.5)
    try:
        conn, address = server.accept()
    except TimeoutError:
        print("aucun client dans le délai")
```

##### `sock.connect(address)`

Établit la connexion **TCP** (ou fixe la destination par défaut d'un socket **UDP** : `send`/`recv` sans adresse, et filtre des datagrammes provenant d'autres sources). Exceptions : `ConnectionRefusedError`, `TimeoutError`, `socket.gaierror`, `OSError` (`ENETUNREACH`, `EHOSTUNREACH`), `BlockingIOError` (non bloquant : connexion **en cours**). Un socket ne peut être connecté **qu'une fois** (réutilisation impossible après échec/fermeture : en créer un nouveau).

##### `sock.connect_ex(address)` → `int`

Comme `connect` mais **retourne** le code d'erreur (`0` = succès, sinon `errno`) au lieu de lever (sauf `gaierror`/erreurs d'hôte). Utile pour tester un port **sans exceptions** et pour les connexions **non bloquantes** (`EINPROGRESS`/`EWOULDBLOCK` = en cours).

```python
import errno, socket

def tcp_port_open(host: str, port: int, timeout: float = 1.0) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.settimeout(timeout)
        return probe.connect_ex((host, port)) == 0

print(tcp_port_open("127.0.0.1", 9))      # False (en général)
```

 Tester des ports **sur des hôtes qui ne vous appartiennent pas** est interdit/illégal dans de nombreux contextes : voir la rubrique [Sécurité](#securite-socket).

#### Envoyer et recevoir

##### `sock.send(bytes[, flags])` → `int`

Envoie **au plus** `len(data)` octets et retourne le nombre **effectivement envoyé** (peut être **inférieur**). Pour un envoi complet : **`sendall`**. `bytes` : objet de type octets (`bytes`, `bytearray`, `memoryview`) — **jamais `str`** (`TypeError: a bytes-like object is required`). Exceptions : `BrokenPipeError`, `ConnectionResetError`, `TimeoutError`, `BlockingIOError`.

##### `sock.sendall(bytes[, flags])` → `None`

Envoie **tout** (boucle interne). Avec un délai, c'est un **délai total**. Si une erreur survient en cours d'envoi, **on ne sait pas combien d'octets sont partis** : la connexion doit être considérée comme **cassée**. En mode non bloquant : déconseillé (utiliser `send` + attente d'écriture).

```python
data = "bonjour, monde\n".encode("utf-8")      # toujours encoder explicitement
sock.sendall(data)
```

##### `sock.recv(bufsize[, flags])` → `bytes`

Reçoit **au plus** `bufsize` octets (taille de **tampon maximum**, pas une garantie).

| Retour | Signification |
|---|---|
| `bytes` non vide | Données reçues (≤ `bufsize`) |
| **`b""`** (TCP) | Le pair a **fermé proprement** (fin de flux) → fermer aussi |
| `b""` (UDP) | Datagramme **vide** (rare ; n'indique pas la fermeture) |

- **Exceptions.** `TimeoutError`, `BlockingIOError` (rien à lire en non bloquant), `ConnectionResetError` (le pair a réinitialisé), `OSError`.
- **Drapeaux** : `MSG_PEEK` (lire sans consommer), `MSG_WAITALL` (attendre `bufsize` octets ; comportement dépendant de la plateforme), `MSG_DONTWAIT` (non bloquant ponctuel Linux).

 **Piège n° 1** : croire qu'un `recv(1024)` renvoie un message complet. TCP est un **flux** : lire **en boucle** jusqu'à avoir le nombre d'octets voulu :

```python
import socket

def recv_exactly(sock: socket.socket, count: int) -> bytes:
    """Lit exactement `count` octets ou lève ConnectionError si le pair ferme avant."""
    chunks: list[bytes] = []
    remaining = count
    while remaining:
        chunk = sock.recv(min(remaining, 65536))
        if not chunk:
            raise ConnectionError(f"connexion fermée avec {remaining} octets manquants")
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)
```

##### `sock.recv_into(buffer[, nbytes[, flags]])` → `int`

Comme `recv` mais **écrit dans un tampon existant** (`bytearray`, `memoryview`) : **évite des copies** ; retourne le nombre d'octets reçus (0 = fin de flux).

```python
buffer = bytearray(4096)
view = memoryview(buffer)
received = sock.recv_into(view)
payload = bytes(view[:received])
```

##### `sock.sendto(bytes, address)` / `sock.sendto(bytes, flags, address)` → `int` (UDP)

Envoie **un datagramme** à `address` (socket non connecté). Retourne le nombre d'octets envoyés. Exceptions : `OSError` (`EMSGSIZE` : trop grand ; `ENETUNREACH`…), `socket.gaierror`. Pour diffuser : activer `SO_BROADCAST` et utiliser l'adresse de diffusion.

##### `sock.recvfrom(bufsize[, flags])` → `(bytes, address)` (UDP)

Reçoit **un datagramme entier** (si `bufsize` est plus petit que le datagramme, **le surplus est perdu**) et l'adresse de l'expéditeur. `recvfrom_into(buffer[, nbytes[, flags]])` → `(nbytes, address)`.

```python
import socket

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as receiver, socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sender:
    receiver.bind(("127.0.0.1", 0))
    sender.sendto(b"ping", receiver.getsockname())
    data, address = receiver.recvfrom(2048)
    print(data, address)
    receiver.sendto(b"pong", address)
    print(sender.recvfrom(2048)[0])
```

 **UDP : l'adresse source est falsifiable** (usurpation d'IP) : ne jamais l'utiliser comme authentification.

##### `sock.sendfile(file, offset=0, count=None)` (3.5)

Envoie un **fichier** (ouvert en binaire) avec l'appel système `sendfile` si disponible (**zéro copie**), sinon par blocs. Retourne le nombre d'octets envoyés. Socket TCP bloquant.

##### `sock.sendmsg`, `recvmsg`, `recvmsg_into`, `sendmsg_afalg`

API avancées (**Unix**) : données **scatter/gather**, **messages auxiliaires** (passage de descripteurs via `SCM_RIGHTS`, informations de paquet `IP_PKTINFO`…). `socket.send_fds`/`recv_fds` (3.9) simplifient le passage de descripteurs entre processus via sockets Unix.

#### Fermer et dupliquer

##### `sock.shutdown(how)` — `SHUT_RD` (0), `SHUT_WR` (1), `SHUT_RDWR` (2)

Coupe **une ou deux directions** sans libérer le descripteur. **`SHUT_WR`** = « **j'ai fini d'envoyer** » : le pair reçoit une fin de flux (`recv() == b""`) mais **peut encore répondre** (*half-close*) — essentiel pour les protocoles « requête, réponse puis fermeture ». `OSError(ENOTCONN)` si non connecté.

```python
import socket
left, right = socket.socketpair()
with left, right:
    left.sendall(b"requête")
    left.shutdown(socket.SHUT_WR)               # fin d'envoi
    print(right.recv(100), right.recv(100))     # b'requête' b''   (fin de flux)
    right.sendall(b"réponse")                   # le pair peut encore répondre
    print(left.recv(100))
```

##### `sock.close()`

Libère le descripteur (idempotent). Le socket **ne doit plus être utilisé** ensuite (`OSError(EBADF)`). si le descripteur a été **dupliqué** (`dup`, `makefile`, processus enfants), la connexion ne se termine réellement que lorsque **toutes** les copies sont fermées : `shutdown` force la fermeture. Fermer un socket depuis un autre thread **pendant** un `accept/recv` bloquant est **non fiable** (comportement dépendant de l'OS) : préférer `shutdown` + délais, ou `asyncio`.

##### `sock.detach()` → `int`

Détache le descripteur **sans le fermer** (le socket devient « fermé » côté Python) ; retourne le descripteur brut.

##### `sock.dup()` → `socket`

Duplique le socket (nouveau descripteur, même connexion).

##### `sock.fileno()` → `int`

Descripteur du socket (Windows un `SOCKET` handle) : pour `select`, `selectors`, `os`. `-1` si fermé.

##### `sock.get_inheritable()` / `sock.set_inheritable(bool)` (3.4)

Héritage par les processus **enfants** (`exec`) ; **faux par défaut** (évite la fuite de sockets vers des programmes lancés).

#### Mode bloquant et délais

##### `sock.settimeout(value)` / `sock.gettimeout()`

| `value` | Mode |
|---|---|
| `None` | Bloquant sans limite |
| `0.0` (ou `0`) | **Non bloquant** |
| `> 0` (secondes, `float`) | Avec délai : `TimeoutError` (alias `socket.timeout`) si une opération dépasse |

`gettimeout()` → `float | None`. Le délai s'applique **à chaque** opération bloquante (`connect`, `accept`, `recv`, `send`) ; pour `sendall`, au total. Ce n'est **pas** un délai « d'inactivité » global de la connexion.

```python
import socket

with socket.create_server(("127.0.0.1", 0)) as server:
    server.settimeout(0.2)
    try:
        server.accept()
    except TimeoutError:
        print("timeout")
    print(server.gettimeout())            # 0.2
```

##### `sock.setblocking(flag)` / `sock.getblocking()` (3.7)

`setblocking(False)` ≡ `settimeout(0.0)` ; `setblocking(True)` ≡ `settimeout(None)` ; `getblocking()` → `bool` (`gettimeout() != 0`).

```python
left, right = socket.socketpair()
with left, right:
    left.setblocking(False)
    try:
        left.recv(10)
    except BlockingIOError:
        print("rien à lire pour l'instant")
```

##### `socket.setdefaulttimeout(timeout)` / `socket.getdefaulttimeout()`

Délai **par défaut** des **nouveaux** sockets du processus (`None` initial). Effet **global** (affecte aussi les bibliothèques) : l'éviter dans du code de bibliothèque. Ne couvre pas la résolution DNS.

#### Options des sockets

##### `sock.setsockopt(level, optname, value)` / `sock.setsockopt(level, optname, None, optlen)`

- `level` : `SOL_SOCKET`, `IPPROTO_TCP`, `IPPROTO_IP`, `IPPROTO_IPV6`…
- `value` : `int` (booléens : 0/1), `bytes`/`bytearray` (structures : `struct.pack`), ou `None` + `optlen` (3.6).
- **Exceptions.** `OSError` (`ENOPROTOOPT`, `EINVAL`).

##### `sock.getsockopt(level, optname[, buflen])`

Retourne un **`int`** (si `buflen` omis) ou des **octets** (structure de taille `buflen`).

| Option | Effet | Notes plateformes |
|---|---|---|
| `SO_REUSEADDR` | **POSIX** : permet de relier un port **malgré des connexions en `TIME_WAIT`** (redémarrage rapide de serveur). | Windows **sémantique différente et dangereuse** : autorise **plusieurs sockets à lier le même port** (détournement possible) → ne pas l'activer ; utiliser `SO_EXCLUSIVEADDRUSE` pour un serveur |
| `SO_REUSEPORT` | Plusieurs sockets/processus sur le **même port** avec répartition des connexions | Linux ≥ 3.9 ; macOS/BSD (sémantique un peu différente) ; absent Windows |
| `SO_KEEPALIVE` | Active les **sondes TCP keepalive** (détection de pairs disparus) | délais réglés par `TCP_KEEPIDLE`/`INTVL`/`CNT` (Linux), `TCP_KEEPALIVE` (macOS), `ioctl(SIO_KEEPALIVE_VALS)` (Windows) |
| `TCP_NODELAY` | Désactive l'algorithme de **Nagle** (petits paquets envoyés immédiatement ; latence réduite) | utile pour protocoles interactifs requête/réponse |
| `SO_RCVBUF`, `SO_SNDBUF` | Taille des tampons noyau | Linux le noyau **double** la valeur demandée (`getsockopt` retourne le double) |
| `SO_BROADCAST` | Autorise l'envoi à une adresse de diffusion (UDP) | requis |
| `SO_LINGER` | Comportement de `close` : attendre l'envoi / **réinitialiser** (RST) | structure `(onoff, linger)` : Linux/macOS `struct.pack("ii", …)` ; Windows `struct.pack("hh", …)` *(à vérifier)* |
| `SO_ERROR` | Lit (et efface) l'erreur en attente | après un `connect` non bloquant : `getsockopt(SOL_SOCKET, SO_ERROR)` |
| `IPV6_V6ONLY` | 1 = socket IPv6 **uniquement** ; 0 = double pile | défaut dépendant de l'OS |
| `IP_TTL`, `IP_MULTICAST_TTL`, `IP_ADD_MEMBERSHIP`, `IP_MULTICAST_LOOP` | TTL ; multicast | voir le module [`socket`](#module-socket--programmation-réseau-bas-niveau) |
| `TCP_USER_TIMEOUT` Linux | Délai max avant d'abandonner des données non acquittées (ms) | |

```python
import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    if hasattr(socket, "SO_REUSEADDR") and not hasattr(socket, "SO_EXCLUSIVEADDRUSE"):    # POSIX
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    elif hasattr(socket, "SO_EXCLUSIVEADDRUSE"):                                            # Windows
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
    sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    print(sock.getsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY))        # 1 (ou valeur non nulle)
    print(sock.getsockopt(socket.SOL_SOCKET, socket.SO_TYPE) == socket.SOCK_STREAM)
```

**Keepalive portable** :

```python
import socket

def enable_keepalive(sock: socket.socket, idle: int = 30, interval: int = 10, count: int = 5) -> None:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
    if hasattr(socket, "TCP_KEEPIDLE"):                      # Linux (et Windows récents)
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, idle)
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, interval)
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, count)
    elif hasattr(socket, "TCP_KEEPALIVE"):                   # macOS
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPALIVE, idle)
    elif hasattr(sock, "ioctl") and hasattr(socket, "SIO_KEEPALIVE_VALS"):   # Windows (anciennes versions)
        sock.ioctl(socket.SIO_KEEPALIVE_VALS, (1, idle * 1000, interval * 1000))
```

**Erreurs fréquentes.** Passer `True`/`False` (acceptés, équivalents à 1/0) ; oublier que certaines constantes n'existent pas sur toutes les plateformes (`AttributeError`) ; activer `SO_REUSEADDR` sous Windows.

#### Informations et flux de fichiers

##### `sock.getsockname()` → adresse **locale** ; `sock.getpeername()` → adresse **distante**

`getsockname()` donne le **port réellement attribué** après `bind(("", 0))`. `getpeername()` exige une connexion (`OSError(ENOTCONN)` sinon).

```python
with socket.create_connection(("127.0.0.1", port), timeout=2) as client:
    print("local :", client.getsockname(), "distant :", client.getpeername())
```

##### `sock.makefile(mode='r', buffering=None, *, encoding=None, errors=None, newline=None)`

Retourne un **objet fichier** (`io.*`) lié au socket : `readline()`, itération par lignes, `write()`, `flush()`. Modes `'r'`, `'w'`, `'rb'`, `'wb'`, `'rw'`. Le socket doit être **bloquant** ou avec délai (pas non bloquant). Ne pas **mélanger** `recv` et lecture bufferisée sur le même socket (le tampon de l'objet fichier peut avoir consommé des octets) ; fermer l'objet fichier **et** le socket. L'objet fichier garde une référence : la connexion n'est vraiment fermée que lorsque tous sont fermés.

```python
import socket
a, b = socket.socketpair()
with a, b:
    b.sendall("ligne 1\nligne 2\n".encode("utf-8"))
    b.shutdown(socket.SHUT_WR)
    with a.makefile("r", encoding="utf-8", newline="\n") as reader:
        for line in reader:
            print(line.rstrip())
```

##### `sock.ioctl(control, option)` Windows / `sock.share(process_id)` Windows

`ioctl` : `SIO_RCVALL` (mode *promiscuous*, nécessite droits administrateur), `SIO_KEEPALIVE_VALS`, `SIO_LOOPBACK_FAST_PATH`. `share` : transmettre le socket à un autre processus (voir `fromshare`).

#### Constantes d'usage courant

##### `AF_INET`, `AF_INET6`, `AF_UNIX`

`AF_INET` IPv4 ; `AF_INET6` IPv6 ; `AF_UNIX` : **sockets locaux** par chemin du système de fichiers (Linux/macOS ; non exposé sous Windows par Python *(à vérifier)*) — latence faible, **permissions du fichier** comme contrôle d'accès, `SO_PEERCRED` (Linux) pour connaître l'UID du pair.

##### `SOCK_STREAM`, `SOCK_DGRAM`, `SOCK_RAW`

Flux TCP ; datagrammes UDP ; **brut** (en-têtes IP/ICMP à construire ; privilèges root/administrateur ; plus de restrictions sous Windows). Voir le module [`socket`](#module-socket--programmation-réseau-bas-niveau) pour un usage **de laboratoire autorisé**.

##### `SOL_SOCKET`, `SO_REUSEADDR`, `SO_KEEPALIVE`, `TCP_NODELAY`

Voir [Options des sockets](#options-des-sockets).

##### `SHUT_RD`, `SHUT_WR`, `SHUT_RDWR`

Voir [Fermer et dupliquer](#fermer-et-dupliquer).

##### `socket.has_ipv6`

Booléen : support IPv6 **compilé** (pas la connectivité).

#### Exceptions

##### `socket.error`

Alias d'`OSError` (depuis 3.3) : `except socket.error` ≡ `except OSError`. Attributs de l'exception : `errno`, `strerror`, `winerror` (Windows), `filename`.

##### `socket.gaierror`

Sous-classe d'`OSError` pour `getaddrinfo`/`getnameinfo`/`gethostbyname` ; `exc.errno` ∈ `socket.EAI_*` (`EAI_NONAME`, `EAI_AGAIN`, `EAI_FAIL`, `EAI_SERVICE`, `EAI_FAMILY`, `EAI_SOCKTYPE`, `EAI_MEMORY`, `EAI_BADFLAGS`…) ; `exc.args[1]` : message.

```python
try:
    socket.getaddrinfo("ce-nom-n-existe-pas.invalid", 80)
except socket.gaierror as exc:
    print(exc.errno == socket.EAI_NONAME, exc)
```

##### `socket.herror`

Sous-classe d'`OSError` pour les erreurs d'**adresse** de `gethostbyaddr`/`gethostbyname_ex` (ex. pas de PTR).

##### `socket.timeout`

Alias de `TimeoutError` depuis **3.10** (avant : sous-classe distincte d'`OSError`). `except TimeoutError` fonctionne dans toutes les versions récentes ; `except socket.timeout` reste compatible partout.

##### Sous-classes d'`OSError` rencontrées avec les sockets

| Exception | Quand |
|---|---|
| `ConnectionRefusedError` | `connect` : rien n'écoute (ou pare-feu avec REJECT) |
| `ConnectionResetError` | Le pair a envoyé `RST` (fermeture brutale, données non lues) |
| `ConnectionAbortedError` | Connexion interrompue localement (Windows : réseau/logiciel) |
| `BrokenPipeError` | Écriture après fermeture par le pair (Linux `SIGPIPE` est ignoré par Python → exception) |
| `BlockingIOError` | Non bloquant : opération impossible **maintenant** |
| `TimeoutError` | Délai dépassé (`settimeout`, ou `ETIMEDOUT` système) |
| `PermissionError` | `EACCES`/`EPERM` : ports privilégiés, raw sans droits, pare-feu |
| `FileNotFoundError` | Chemin `AF_UNIX` inexistant |
| `OSError(errno.EADDRINUSE)` | Port déjà utilisé |
| `OSError(errno.EMFILE)` | Trop de descripteurs ouverts (fuite de sockets) |

Schéma de gestion recommandé :

```python
import errno
import socket

try:
    with socket.create_connection((host, port), timeout=5) as connection:
        connection.sendall(request)
        response = connection.recv(65536)
except socket.gaierror as exc:
    print(f"nom ou service introuvable : {exc}")
except ConnectionRefusedError:
    print("connexion refusée : service arrêté ou mauvais port")
except TimeoutError:
    print("délai dépassé")
except ConnectionResetError:
    print("connexion réinitialisée par le pair")
except OSError as exc:
    if exc.errno in (errno.ENETUNREACH, errno.EHOSTUNREACH):
        print("réseau/hôte injoignable")
    else:
        raise
```

#### Interfaces réseau (`if_*`)

##### `socket.if_nameindex()` → `[(index, nom), …]` ; `socket.if_nametoindex(nom)` → `int` ; `socket.if_indextoname(index)` → `str`

Correspondance nom ↔ index d'interface (Linux/macOS ; Windows depuis 3.8). Utile pour les adresses IPv6 **link-local** avec `scope_id` (`fe80::1%eth0`) et le multicast.

```python
print(socket.if_nameindex())                 # [(1, 'lo'), (2, 'eth0')]
scope = socket.if_nametoindex("lo") if hasattr(socket, "if_nametoindex") else 0
```

Pour les **adresses** des interfaces : `psutil.net_if_addrs()` / `netifaces` (volet « Bibliothèques réseau externes » (à venir)) — `socket` ne les liste pas.

#### Utilitaires système

##### `socket.sethostname(name)` Linux

Change le nom d'hôte (privilèges requis). Rarement utilisé en Python.

##### `socket.close(fd)` (3.7)

Ferme un descripteur de socket **brut** (entier) — équivalent d'`os.close` portable (Windows : `closesocket`).

##### `socket.CMSG_LEN(length)`, `socket.CMSG_SPACE(length)`

Calculent les tailles de **messages auxiliaires** pour `sendmsg`/`recvmsg` (Unix).

### Exemples pratiques — projets progressifs

> Niveau croissant : **écho TCP** → **serveur robuste** → **protocole à longueur préfixée** → **protocole à lignes** → **client HTTP minimal** → **UDP** → **multi-clients (threads)** → **multi-clients (`selectors`)** → **connexion non bloquante** → **IPv6 / double pile** → **sockets Unix** → **ICMP brut (laboratoire)** → **vérificateur de ports autorisé** → **débogage**.

#### Écho TCP (un client à la fois)

```python
#!/usr/bin/env python3
"""echo.py — serveur/client d'écho TCP minimal.

Serveur : python echo.py server --port 5000
Client  : python echo.py client --port 5000 "bonjour"
"""
from __future__ import annotations

import argparse
import socket


def run_server(host: str, port: int) -> None:
    with socket.create_server((host, port)) as server:
        print(f"écoute sur {server.getsockname()}")
        while True:
            connection, address = server.accept()          # bloque jusqu'à un client
            with connection:                               # fermeture garantie
                print("connexion de", address)
                while data := connection.recv(4096):       # b"" = le client a fermé
                    connection.sendall(data)               # sendall : envoi complet
                print("fin de", address)


def run_client(host: str, port: int, text: str) -> None:
    with socket.create_connection((host, port), timeout=5.0) as sock:
        sock.sendall(text.encode("utf-8"))                 # toujours des octets
        sock.shutdown(socket.SHUT_WR)                      # « j'ai fini d'envoyer » (demi-fermeture)
        chunks = []
        while chunk := sock.recv(4096):                    # lit jusqu'à la fermeture du serveur
            chunks.append(chunk)
    print(b"".join(chunks).decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["server", "client"])
    parser.add_argument("message", nargs="?", default="bonjour")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()
    try:
        if args.mode == "server":
            run_server(args.host, args.port)
        else:
            run_client(args.host, args.port, args.message)
    except KeyboardInterrupt:
        print("\narrêt")
    except OSError as exc:
        print(f"erreur réseau : {exc}")


if __name__ == "__main__":
    main()
```

**Lancement.** Terminal 1 : `python echo.py server`. Terminal 2 : `python echo.py client "bonjour"` → affiche `bonjour`.
**Limites.** Un seul client à la fois ; pas de délai ; pas de limite de taille. **Points clés** : `recv() == b""` = fin de flux ; `shutdown(SHUT_WR)` permet au serveur de savoir que le client a terminé.

#### Serveur plus robuste (délais, erreurs, arrêt propre)

```python
from __future__ import annotations

import logging
import socket

LOG = logging.getLogger("echo")
IDLE_TIMEOUT = 15.0
MAX_BYTES_PER_CONNECTION = 10 * 1024 * 1024


def handle(connection: socket.socket, address) -> None:
    connection.settimeout(IDLE_TIMEOUT)                       # explicitement : ne pas hériter d'un mode inconnu
    received = 0
    try:
        while data := connection.recv(4096):
            received += len(data)
            if received > MAX_BYTES_PER_CONNECTION:
                LOG.warning("%s : quota dépassé", address)
                break
            connection.sendall(data)
    except TimeoutError:
        LOG.info("%s : inactivité", address)
    except (ConnectionResetError, BrokenPipeError):
        LOG.info("%s : connexion rompue", address)
    except OSError as exc:
        LOG.warning("%s : erreur %s", address, exc)


def serve(host: str = "127.0.0.1", port: int = 5000) -> None:
    with socket.create_server((host, port), backlog=64) as server:
        server.settimeout(1.0)                                # permet de réagir à Ctrl-C et aux arrêts
        LOG.info("écoute sur %s", server.getsockname())
        try:
            while True:
                try:
                    connection, address = server.accept()
                except TimeoutError:
                    continue
                except OSError as exc:                        # ex. EMFILE : trop de descripteurs
                    LOG.error("accept : %s", exc)
                    continue
                with connection:
                    handle(connection, address)
        except KeyboardInterrupt:
            LOG.info("arrêt demandé")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    serve()
```

Remarque : `except TimeoutError` **avant** `except OSError` (le premier est une sous-classe du second).

#### Protocole à **longueur préfixée** (messages JSON)

TCP est un flux ; chaque message est précédé de sa longueur (entier non signé 32 bits, **ordre réseau**).

```python
"""framing.py — messages délimités par une longueur (4 octets big-endian) + JSON."""
from __future__ import annotations

import json
import socket
import struct
import threading

HEADER = struct.Struct("!I")                 # 4 octets, ordre réseau
MAX_MESSAGE = 1_000_000                      # limite : refuse les annonces absurdes


class ProtocolError(Exception):
    pass


def recv_exactly(sock: socket.socket, count: int) -> bytes:
    buffer = bytearray()
    while len(buffer) < count:
        chunk = sock.recv(count - len(buffer))
        if not chunk:
            if not buffer:
                raise EOFError("fermeture propre")           # aucune donnée de ce message : fin normale
            raise ConnectionError("fermeture au milieu d'un message")
        buffer += chunk
    return bytes(buffer)


def send_message(sock: socket.socket, payload: bytes) -> None:
    if len(payload) > MAX_MESSAGE:
        raise ValueError("message trop grand")
    sock.sendall(HEADER.pack(len(payload)) + payload)


def recv_message(sock: socket.socket) -> bytes:
    (length,) = HEADER.unpack(recv_exactly(sock, HEADER.size))
    if length > MAX_MESSAGE:
        raise ProtocolError(f"longueur annoncée excessive : {length}")
    return recv_exactly(sock, length)


def send_json(sock: socket.socket, obj) -> None:
    send_message(sock, json.dumps(obj, ensure_ascii=False).encode("utf-8"))


def recv_json(sock: socket.socket):
    try:
        return json.loads(recv_message(sock).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ProtocolError(f"corps invalide : {exc}") from exc


# --- démonstration autonome ---
def serve_one(server: socket.socket) -> None:
    connection, _ = server.accept()
    with connection:
        connection.settimeout(5.0)
        try:
            while True:
                request = recv_json(connection)
                if request.get("op") == "add":
                    send_json(connection, {"ok": True, "result": request["a"] + request["b"]})
                else:
                    send_json(connection, {"ok": False, "error": "opération inconnue"})
        except EOFError:
            pass


if __name__ == "__main__":
    with socket.create_server(("127.0.0.1", 0)) as server:
        port = server.getsockname()[1]
        worker = threading.Thread(target=serve_one, args=(server,))
        worker.start()
        with socket.create_connection(("127.0.0.1", port), timeout=5.0) as client:
            send_json(client, {"op": "add", "a": 2, "b": 3})
            print(recv_json(client))                     # {'ok': True, 'result': 5}
            send_json(client, {"op": "inconnue"})
            print(recv_json(client))
        worker.join()
```

**Pourquoi** `recv_exactly` : un `recv(n)` peut renvoyer moins de `n` octets ; **pourquoi** `MAX_MESSAGE` : sans limite, un client annonçant « 4 Gio » ferait allouer/attendre indéfiniment le serveur.

#### Protocole à **lignes** (délimiteur `\n`)

```python
from __future__ import annotations

import socket


class LineReader:
    """Lit des lignes terminées par \\n (ou \\r\\n) sur un socket, avec tampon et limite de longueur."""

    def __init__(self, sock: socket.socket, max_line: int = 65536) -> None:
        self._sock = sock
        self._buffer = bytearray()
        self._max_line = max_line

    def readline(self) -> bytes | None:
        """Retourne la ligne suivante (sans terminateur) ou None si le pair a fermé proprement."""
        while True:
            index = self._buffer.find(b"\n")
            if index >= 0:
                line = bytes(self._buffer[:index])
                del self._buffer[: index + 1]
                return line.rstrip(b"\r")
            if len(self._buffer) > self._max_line:
                raise ValueError("ligne trop longue")
            chunk = self._sock.recv(4096)
            if not chunk:
                if self._buffer:
                    raise ConnectionError("ligne incomplète à la fermeture")
                return None
            self._buffer += chunk


def send_line(sock: socket.socket, text: str) -> None:
    if "\n" in text or "\r" in text:                       # injection de commandes dans le protocole
        raise ValueError("saut de ligne interdit dans une ligne")
    sock.sendall(text.encode("utf-8") + b"\r\n")
```

Variante : `sock.makefile("rb")` + `readline(limite)` (voir [Informations et flux de fichiers](#informations-et-flux-de-fichiers)) — plus court mais attention au mélange avec `recv`.

#### Client HTTP/1.1 minimal (pour comprendre HTTP)

```python
"""http_min.py — GET HTTP/1.1 « à la main » (sans TLS). En production : requests/httpx/urllib."""
from __future__ import annotations

import http.server
import socket
import threading


def http_get(host: str, port: int, path: str = "/", timeout: float = 5.0, max_bytes: int = 5_000_000):
    if any(ch in path for ch in "\r\n ") or not path.startswith("/"):
        raise ValueError("chemin invalide")                   # pas d'injection CRLF / d'en-têtes
    request = (
        f"GET {path} HTTP/1.1\r\n"
        f"Host: {host}:{port}\r\n"
        "User-Agent: socket-demo/1.0\r\n"
        "Accept: */*\r\n"
        "Connection: close\r\n"
        "\r\n"
    ).encode("ascii")
    chunks: list[bytes] = []
    total = 0
    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.sendall(request)
        while chunk := sock.recv(65536):
            total += len(chunk)
            if total > max_bytes:
                raise ValueError("réponse trop volumineuse")
            chunks.append(chunk)
    raw = b"".join(chunks)
    head, _, body = raw.partition(b"\r\n\r\n")
    status_line, *header_lines = head.decode("iso-8859-1").split("\r\n")
    headers = {}
    for line in header_lines:
        name, _, value = line.partition(":")
        headers[name.strip().lower()] = value.strip()
    if headers.get("transfer-encoding", "").lower() == "chunked":
        raise NotImplementedError("transfert fragmenté non géré dans cet exemple")
    return status_line, headers, body


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"bonjour depuis le serveur local"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):          # silence
        pass


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    port = server.server_address[1]
    status, headers, body = http_get("127.0.0.1", port, "/")
    print(status)                                          # HTTP/1.0 200 OK  (le serveur de test parle HTTP/1.0)
    print(headers["content-type"], len(body))
    print(body.decode("utf-8"))
    server.shutdown()
    server.server_close()
```

HTTP réel complique : **chunked**, `Content-Length`, **keep-alive**, redirections, compression, HTTPS (`ssl`, [module associé](#module-ssl--tls-et-connexions-sécurisées)), HTTP/2. À retenir : c'est du **texte sur TCP**.

#### UDP : écho, délais, nouvelles tentatives, diffusion

```python
from __future__ import annotations

import socket


def udp_server(host: str = "127.0.0.1", port: int = 5001) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind((host, port))
        print("UDP en écoute sur", sock.getsockname())
        while True:
            data, address = sock.recvfrom(2048)
            reply = data.upper()[:len(data)]                  # réponse ≤ requête : pas d'amplification
            sock.sendto(reply, address)


def udp_request(host: str, port: int, payload: bytes, retries: int = 3, timeout: float = 1.0) -> bytes:
    """Envoie un datagramme et attend la réponse ; réessaie (UDP ne garantit rien)."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(timeout)
        for _ in range(retries):
            sock.sendto(payload, (host, port))
            try:
                data, address = sock.recvfrom(2048)
            except TimeoutError:
                continue
            if address[:2] == (host, port):                   # ignorer les paquets d'autres sources
                return data
        raise TimeoutError(f"aucune réponse après {retries} tentatives")
```

**Diffusion (LAN seulement)** :

```python
import socket
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    sock.settimeout(1.0)
    sock.sendto(b"DISCOVER?", ("255.255.255.255", 5002))       # ou l'adresse de diffusion du sous-réseau
    try:
        while True:
            data, address = sock.recvfrom(2048)
            print("réponse de", address, data)
    except TimeoutError:
        pass
```

**Multicast IPv4 (réception)** :

```python
import socket, struct
GROUP, PORT = "239.255.0.1", 5003                              # plage 239/8 : usage administratif local
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # (POSIX : plusieurs récepteurs sur le même port)
    sock.bind(("", PORT))
    membership = struct.pack("4s4s", socket.inet_aton(GROUP), socket.inet_aton("0.0.0.0"))
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, membership)
    sock.settimeout(5.0)
    try:
        print(sock.recvfrom(2048))
    except TimeoutError:
        print("rien reçu")
```

 UDP : taille de datagramme ≤ ~1 400 octets (sécurité MTU) ; ordre/perte/doublons possibles ; **adresse source falsifiable**.

#### Serveur multi-clients par **threads**

```python
from __future__ import annotations

import socket
import threading


class ThreadedEchoServer:
    """Un thread par connexion, avec plafond de clients, délai d'inactivité et arrêt propre."""

    def __init__(self, host: str = "127.0.0.1", port: int = 0, max_clients: int = 100, idle_timeout: float = 30.0):
        self._server = socket.create_server((host, port), backlog=128)
        self._server.settimeout(0.5)                          # pour vérifier régulièrement l'événement d'arrêt
        self._slots = threading.BoundedSemaphore(max_clients)
        self._stop = threading.Event()
        self._idle_timeout = idle_timeout

    @property
    def address(self):
        return self._server.getsockname()

    def serve_forever(self) -> None:
        while not self._stop.is_set():
            try:
                connection, address = self._server.accept()
            except TimeoutError:
                continue
            except OSError:                                   # socket d'écoute fermé par stop()
                break
            if not self._slots.acquire(blocking=False):       # plafond atteint : refuser poliment
                with connection:
                    try:
                        connection.sendall(b"serveur occupe\n")
                    except OSError:
                        pass
                continue
            threading.Thread(target=self._handle, args=(connection, address), daemon=True).start()

    def _handle(self, connection: socket.socket, address) -> None:
        try:
            with connection:
                connection.settimeout(self._idle_timeout)
                while data := connection.recv(4096):
                    connection.sendall(data)
        except OSError:                                       # délai, reset, etc.
            pass
        finally:
            self._slots.release()

    def stop(self) -> None:
        self._stop.set()
        self._server.close()


if __name__ == "__main__":
    server = ThreadedEchoServer(port=5000)
    print("écoute sur", server.address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.stop()
```

**Points d'attention** : un thread par client **ne passe pas à l'échelle** (milliers de clients) ; le GIL n'est pas un problème pour des E/S mais la mémoire par thread l'est ; **toujours** borner le nombre de clients.

#### Serveur multi-clients **non bloquant** avec `selectors`

```python
"""selector_echo.py — écho multiplexé : un seul thread, N clients, contre-pression."""
from __future__ import annotations

import selectors
import socket
from dataclasses import dataclass, field

MAX_OUTBOUND = 1 << 20                                       # 1 Mio de données en attente d'envoi par client


@dataclass
class Client:
    sock: socket.socket
    address: tuple
    outbound: bytearray = field(default_factory=bytearray)


def wanted_events(client: Client) -> int:
    if not client.outbound:
        return selectors.EVENT_READ
    if len(client.outbound) >= MAX_OUTBOUND:
        return selectors.EVENT_WRITE                          # contre-pression : on arrête de lire ce client
    return selectors.EVENT_READ | selectors.EVENT_WRITE


def run_echo(host: str = "127.0.0.1", port: int = 5000) -> None:
    selector = selectors.DefaultSelector()                    # epoll (Linux), kqueue (macOS/BSD), select (Windows)
    server = socket.create_server((host, port), backlog=256)
    server.setblocking(False)
    selector.register(server, selectors.EVENT_READ, data=None)
    print("écoute sur", server.getsockname())

    def close_client(client: Client) -> None:
        try:
            selector.unregister(client.sock)
        except (KeyError, ValueError):
            pass
        client.sock.close()

    try:
        while True:
            for key, mask in selector.select(timeout=1.0):
                if key.data is None:                          # socket d'écoute : nouvelle connexion
                    try:
                        connection, address = server.accept()
                    except BlockingIOError:
                        continue
                    connection.setblocking(False)
                    selector.register(connection, selectors.EVENT_READ, data=Client(connection, address))
                    continue
                client: Client = key.data
                try:
                    if mask & selectors.EVENT_READ:
                        data = client.sock.recv(65536)
                        if not data:                          # le client a fermé
                            close_client(client)
                            continue
                        client.outbound += data
                    if mask & selectors.EVENT_WRITE and client.outbound:
                        sent = client.sock.send(client.outbound)
                        del client.outbound[:sent]            # envois partiels : on garde le reste
                except BlockingIOError:
                    pass
                except OSError:
                    close_client(client)
                    continue
                selector.modify(client.sock, wanted_events(client), client)
    except KeyboardInterrupt:
        pass
    finally:
        for key in list(selector.get_map().values()):
            key.fileobj.close()
        selector.close()


if __name__ == "__main__":
    run_echo()
```

`selectors` est étudié en détail en [module associé](#module-selectors--multiplexage-des). Retenir : en mode non bloquant, `recv`/`send` peuvent lever `BlockingIOError` et **`send` peut n'envoyer qu'une partie** → tampon de sortie + intérêt `EVENT_WRITE` seulement quand il y a des données.

#### Connexion **non bloquante** avec délai

```python
from __future__ import annotations

import errno
import os
import select
import socket

IN_PROGRESS = {errno.EINPROGRESS, errno.EWOULDBLOCK, errno.EALREADY}   # Windows : EWOULDBLOCK = WSAEWOULDBLOCK


def connect_nonblocking(host: str, port: int, timeout: float = 5.0) -> socket.socket:
    family, kind, proto, _, sockaddr = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)[0]
    sock = socket.socket(family, kind, proto)
    try:
        sock.setblocking(False)
        code = sock.connect_ex(sockaddr)
        if code == 0:
            sock.setblocking(True)
            return sock
        if code not in IN_PROGRESS:
            raise OSError(code, os.strerror(code))
        _, writable, failed = select.select([], [sock], [sock], timeout)   # Windows : l'échec apparaît dans « failed »
        if not writable and not failed:
            raise TimeoutError(f"connexion à {host}:{port} : délai dépassé")
        error = sock.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR)       # 0 = succès, sinon code d'erreur
        if error:
            raise OSError(error, os.strerror(error))
        sock.setblocking(True)
        return sock
    except BaseException:
        sock.close()
        raise


if __name__ == "__main__":
    for target in (("127.0.0.1", 9), ("203.0.113.1", 80)):                # port fermé ; adresse de documentation
        try:
            connect_nonblocking(*target, timeout=2.0).close()
            print(target, "connecté")
        except ConnectionRefusedError:
            print(target, "refusé")
        except TimeoutError as exc:
            print(target, exc)
        except OSError as exc:
            print(target, "erreur :", exc)
```

(`203.0.113.1` : plage TEST-NET-3, normalement non routable → généralement un **délai dépassé** ou « réseau injoignable ».)

#### IPv6 et double pile

```python
from __future__ import annotations

import socket
import threading


def dual_stack_demo() -> None:
    if not (socket.has_ipv6 and socket.has_dualstack_ipv6()):
        print("double pile indisponible sur cette machine")
        return
    with socket.create_server(("::", 0), family=socket.AF_INET6, dualstack_ipv6=True) as server:
        port = server.getsockname()[1]

        def accept_two() -> None:
            for _ in range(2):
                connection, address = server.accept()
                with connection:
                    print("  serveur : connexion de", address[0])      # un client IPv4 apparaît « ::ffff:127.0.0.1 »
                    connection.sendall(b"ok")

        threading.Thread(target=accept_two, daemon=True).start()
        for target in ("127.0.0.1", "::1"):
            try:
                with socket.create_connection((target, port), timeout=2.0) as client:
                    print(target, "->", client.recv(2), client.family.name)
            except OSError as exc:
                print(target, "échec :", exc)


def link_local_example(interface: str = "eth0") -> None:
    """Adresse link-local : le scope (interface) est obligatoire."""
    for family, kind, proto, _, sockaddr in socket.getaddrinfo(f"fe80::1%{interface}", 80, type=socket.SOCK_STREAM):
        print(sockaddr)                                          # ('fe80::1%eth0', 80, 0, <index>) → 4-uplet
    # Ou construire le 4-uplet soi-même : (adresse, port, flowinfo, scope_id)
    # scope_id = socket.if_nametoindex(interface)


if __name__ == "__main__":
    dual_stack_demo()
```

**Bonnes pratiques IPv6** : utiliser `getaddrinfo`/`create_connection` plutôt que `gethostbyname` ; **ne jamais coder `AF_INET` en dur** pour un client ; pour un serveur public, écouter sur `::` en double pile ou deux sockets distincts ; utiliser le **4-uplet** `sockaddr` retourné par `getaddrinfo` tel quel.

#### Sockets **Unix** (communication locale)

```python
"""unix_demo.py — serveur/client AF_UNIX avec permissions strictes (Linux/macOS)."""
from __future__ import annotations

import os
import socket
import struct
import tempfile
import threading
from pathlib import Path


def remove_stale_socket(path: str) -> None:
    """Supprime un fichier socket orphelin ; refuse s'il y a un serveur actif."""
    if not os.path.exists(path):
        return
    probe = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        probe.connect(path)
    except ConnectionRefusedError:
        os.unlink(path)                                       # fichier périmé : personne n'écoute
    else:
        raise RuntimeError(f"un serveur écoute déjà sur {path}")
    finally:
        probe.close()


def serve_once(server: socket.socket) -> None:
    connection, _ = server.accept()
    with connection:
        if hasattr(socket, "SO_PEERCRED"):                    # Linux : identité du pair (fournie par le noyau)
            pid, uid, gid = struct.unpack("3i", connection.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize("3i")))
            print(f"  serveur : pair pid={pid} uid={uid} gid={gid}")
        connection.sendall(connection.recv(1024).upper())


if __name__ == "__main__":
    if not hasattr(socket, "AF_UNIX"):
        raise SystemExit("AF_UNIX indisponible sur cette plateforme")
    with tempfile.TemporaryDirectory() as directory:          # dossier privé (0o700)
        path = str(Path(directory) / "demo.sock")
        remove_stale_socket(path)
        previous = os.umask(0o177)                            # le fichier socket naît en 0o600
        try:
            server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            server.bind(path)
        finally:
            os.umask(previous)
        with server:
            server.listen()
            worker = threading.Thread(target=serve_once, args=(server,))
            worker.start()
            with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
                client.connect(path)
                client.sendall(b"bonjour")
                print(client.recv(1024))                      # b'BONJOUR'
            worker.join()
```

**Pourquoi des sockets Unix** : pas de port réseau exposé ; **permissions du système de fichiers** comme contrôle d'accès ; identification du pair (`SO_PEERCRED`) ; plus rapides que TCP en boucle locale ; **passage de descripteurs** (`send_fds`). Linux : **espace de noms abstrait** (`bind("\0nom")`, pas de fichier à nettoyer).

#### **ICMP brut** : un « ping » de laboratoire (privilèges requis)

> À exécuter **sur la boucle locale ou votre réseau de test**. Nécessite Linux `root` ou la capacité `CAP_NET_RAW` ; Windows un terminal **administrateur** (et des restrictions Windows sur les sockets raw ; ICMP fonctionne).

```python
"""icmp_ping.py — requête d'écho ICMP (type 8) avec calcul manuel du checksum (laboratoire)."""
from __future__ import annotations

import os
import socket
import struct
import time


def internet_checksum(data: bytes) -> int:
    """Somme de contrôle Internet (RFC 1071) : complément à 1 de la somme des mots de 16 bits."""
    if len(data) % 2:
        data += b"\x00"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def build_echo_request(identifier: int, sequence: int, payload: bytes = b"lab-ping") -> bytes:
    header = struct.pack("!BBHHH", 8, 0, 0, identifier, sequence)          # type 8, code 0, checksum 0
    checksum = internet_checksum(header + payload)
    return struct.pack("!BBHHH", 8, 0, checksum, identifier, sequence) + payload


def ping_once(host: str, timeout: float = 2.0) -> float:
    destination = socket.gethostbyname(host)                               # IPv4
    identifier = os.getpid() & 0xFFFF
    packet = build_echo_request(identifier, sequence=1)
    with socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP) as raw:
        raw.settimeout(timeout)
        started = time.perf_counter()
        raw.sendto(packet, (destination, 0))
        while True:
            data, (source, _) = raw.recvfrom(1024)                         # l'en-tête IP est INCLUS à la réception
            elapsed = time.perf_counter() - started
            header_length = (data[0] & 0x0F) * 4
            icmp_type, _, _, reply_id, sequence = struct.unpack("!BBHHH", data[header_length:header_length + 8])
            if icmp_type == 0 and reply_id == identifier and sequence == 1 and source == destination:
                return elapsed * 1000.0                                     # millisecondes


if __name__ == "__main__":
    try:
        print(f"réponse en {ping_once('127.0.0.1'):.2f} ms")
    except PermissionError:
        print("privilèges insuffisants (root / CAP_NET_RAW / administrateur requis)")
    except TimeoutError:
        print("pas de réponse")
```

**Explications.** Sur un socket raw ICMP, on reçoit **tous** les paquets ICMP de la machine : d'où le filtrage `type == 0` (réponse d'écho), `identifier`, `sequence`, `source`. Propriété de contrôle : le checksum d'un paquet **valide** (checksum inclus) vaut `0` → `internet_checksum(paquet) == 0`.
**Alternatives sans privilèges** : Linux sockets ICMP « datagramme » (`SOCK_DGRAM` + `IPPROTO_ICMP`) si `net.ipv4.ping_group_range` l'autorise *(à vérifier)* ; la commande `ping` ; `ping3`/`scapy` (volet « Bibliothèques réseau externes » (à venir)).
**Capture/injection de trames Ethernet** (`AF_PACKET` Linux, `SIO_RCVALL` Windows) : réservées à un laboratoire autorisé ; préférer `scapy`/`tcpdump`/Wireshark (volet « Bibliothèques réseau externes » (à venir)).

#### Vérificateur de ports TCP **limité aux réseaux autorisés**

```python
"""portcheck.py — teste des ports TCP UNIQUEMENT sur des hôtes dont l'adresse est dans une liste autorisée."""
from __future__ import annotations

import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor

DEFAULT_ALLOWED = [ipaddress.ip_network(net) for net in (
    "127.0.0.0/8", "::1/128", "10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "fc00::/7",
)]
MAX_PORTS = 1024                                               # garde-fou contre des balayages massifs


def resolve_authorized(host: str, allowed=DEFAULT_ALLOWED) -> list:
    infos = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    addresses = {ipaddress.ip_address(info[4][0].split("%")[0]) for info in infos}
    refused = [a for a in addresses if not any(a in network for network in allowed if network.version == a.version)]
    if refused:
        raise PermissionError(f"cible hors des réseaux autorisés : {', '.join(map(str, refused))}")
    return sorted(addresses, key=lambda a: (a.version, int(a)))


def is_open(address, port: int, timeout: float) -> bool:
    family = socket.AF_INET6 if address.version == 6 else socket.AF_INET
    with socket.socket(family, socket.SOCK_STREAM) as probe:
        probe.settimeout(timeout)
        return probe.connect_ex((str(address), port)) == 0


def check_ports(host: str, ports: list[int], allowed=DEFAULT_ALLOWED, workers: int = 20, timeout: float = 0.5) -> dict[int, bool]:
    if not ports or len(ports) > MAX_PORTS or any(not 1 <= p <= 65535 for p in ports):
        raise ValueError(f"liste de ports invalide (1..65535, au plus {MAX_PORTS})")
    address = resolve_authorized(host, allowed)[0]
    with ThreadPoolExecutor(max_workers=min(workers, 50)) as pool:
        results = pool.map(lambda port: is_open(address, port, timeout), ports)
        return dict(zip(ports, results))


if __name__ == "__main__":
    try:
        report = check_ports("127.0.0.1", [22, 80, 443, 5000])
        for port, opened in report.items():
            print(f"{port:5} {'ouvert' if opened else 'fermé/filtré'}")
        check_ports("8.8.8.8", [53])                           # refusé : adresse publique non autorisée
    except PermissionError as exc:
        print("refus :", exc)
```

Ce module est la **base du « scanner de ports autorisés »** du projet final (volet « Projet final : Python System & Network Toolkit » (à venir)) : connexion TCP complète (`connect_ex`), **liste blanche** d'adresses, plafonds de ports et de parallélisme, délais courts.

#### Débogage réseau

| Symptôme | Cause probable | Vérification |
|---|---|---|
| `ConnectionRefusedError` | Rien n'écoute (service arrêté, mauvais port/adresse) | Linux `ss -ltnp` ; Windows `netstat -ano \| findstr :PORT` |
| `OSError: Address already in use` | Port pris, ou `TIME_WAIT` sans `SO_REUSEADDR` | `ss -tanp \| grep :PORT` ; `create_server` |
| Blocage à `connect` | Pare-feu qui **abandonne** les paquets ; hôte éteint | `tcpdump`/Wireshark : SYN sans SYN-ACK ; ajouter un `timeout` |
| `TimeoutError` à `recv` | Pair silencieux ; données non envoyées ; Nagle | Journaliser ; `TCP_NODELAY` ; `tcpdump` |
| `recv()` retourne moins que prévu | Flux TCP sans frontières | Protocole à longueur/délimiteur ([Protocole à longueur préfixée (messages JSON)](#protocole-à-longueur-préfixée-messages-json), [Protocole à lignes (délimiteur `\n`)](#protocole-à-lignes-délimiteur-n)) |
| `recv() == b""` immédiat | Le pair a fermé | Journaux du pair |
| `ConnectionResetError` | Le pair a fermé avec des données non lues, ou un pare-feu a envoyé `RST` | Capture de paquets |
| `BrokenPipeError` | Écriture après fermeture du pair | Gérer l'exception |
| `Too many open files` (`EMFILE`) | Fuite de sockets / limite `ulimit -n` | `lsof -p PID` ; fermer via `with` |
| Nombreuses connexions `CLOSE_WAIT` | Le programme **ne ferme pas** après que le pair a fermé | `ss -tan state close-wait` ; corriger le code |
| Fonctionne en local, échoue à distance | Écoute sur `127.0.0.1` seulement ; pare-feu ; NAT | `ss -ltn` (adresse d'écoute) ; règles de pare-feu |

Outils : Linux `ss -tulpn`, `lsof -i :PORT`, `tcpdump -i lo -n port 5000 -X`, `nc` (netcat), `strace -f -e trace=network` ; Windows `netstat -ano`, `Get-NetTCPConnection`, `Test-NetConnection host -Port N`, Wireshark/`pktmon` ; multiplateforme : **Wireshark** (filtre `tcp.port == 5000`), `python -X dev` (affiche les `ResourceWarning` des sockets non fermés).

```python
def hexdump(data: bytes, width: int = 16) -> str:
    """Affichage hexadécimal + ASCII pour tracer le trafic."""
    lines = []
    for offset in range(0, len(data), width):
        chunk = data[offset:offset + width]
        hexa = " ".join(f"{byte:02x}" for byte in chunk)
        text = "".join(chr(byte) if 32 <= byte < 127 else "." for byte in chunk)
        lines.append(f"{offset:08x}  {hexa:<{width * 3}} {text}")
    return "\n".join(lines)


print(hexdump("Bonjour, é!\r\n".encode("utf-8")))
```

Bonnes habitudes : journaliser **adresse, taille, motif de fermeture** ; activer des **délais** partout ; reproduire avec `nc 127.0.0.1 5000` ; tester les **cas limites** (clients lents, déconnexions brutales, gros volumes).

### Cas d'utilisation réels

Services internes (RPC maison, files de messages), outils d'administration (agents de supervision, commandes à distance **authentifiées**), détection de services (`connect_ex`), clients de protocoles (SMTP, Redis, MQTT… souvent via bibliothèques), jeux et temps réel (UDP), communication inter-processus (Unix, `socketpair`), proxys et relais (TCP), diagnostic (ICMP/ping, traceroute de laboratoire), tests d'intégration (serveurs factices), cartes/IoT (UDP/TCP simples).

### Spécificités Windows

- **Winsock** : codes d'erreur WSA (10048, 10061…) ; utiliser `errno.*`/`exc.winerror`.
- **`SO_REUSEADDR`** : autorise **plusieurs sockets sur le même port** (détournement) → **ne pas l'utiliser** ; `SO_EXCLUSIVEADDRUSE` pour un serveur. `create_server` **n'active pas** `SO_REUSEADDR` sous Windows pour cette raison.
- **`SO_REUSEPORT`** absent.
- **`AF_UNIX`** : non exposé par Python sur Windows *(à vérifier selon version)* ; utiliser TCP boucle locale ou *named pipes* (`multiprocessing.connection`, `pywin32`).
- **`select`/`selectors`** : seulement des **sockets** (pas de fichiers/tubes) ; limite par défaut de **512** descripteurs pour `select` (`FD_SETSIZE`) ; `DefaultSelector` = `SelectSelector` ; **IOCP** via `asyncio` (`ProactorEventLoop`, défaut depuis 3.8).
- **Pare-feu Windows** : une application qui écoute déclenche une invite ; règles par programme/port.
- **Sockets raw** : fortement restreints (pas d'envoi TCP/UDP brut arbitraire) ; ICMP OK avec droits administrateur ; `SIO_RCVALL` pour capter le trafic (admin).
- **`ioctl(SIO_KEEPALIVE_VALS)`** pour le keepalive ; `TCP_KEEPIDLE`/`TCP_KEEPINTVL` selon version de Windows/Python.
- **Délais** : `connect` vers un hôte muet peut durer ~21 s par défaut → **toujours** `timeout=`.
- **Fermeture** : `ConnectionResetError (WinError 10054)` fréquent à la fermeture brutale ; `ConnectionAbortedError (10053)`.
- **`socketpair`** : émulé par une paire de sockets TCP en boucle locale (3.5+).
- **Ports éphémères** : 49152–65535.

### Spécificités Linux

- **Outils** : `ss`, `ip`, `nft`/`iptables`, `tcpdump`, `strace`, `lsof`.
- **Ports < 1024** : privilèges ; solutions **sans root** : `setcap 'cap_net_bind_service=+ep' python3` (s'applique à tout script Python), **activation par socket systemd** (`systemd.socket` : le port est lié par systemd, le service reçoit le descripteur 3 → `socket.fromfd`), redirection de port (nftables/`iptables`), ou conteneur/proxy inverse.
- **`SO_REUSEPORT`** (≥ 3.9) : plusieurs processus sur le même port, répartition des connexions par le noyau (serveurs multi-processus).
- **Limites** : `ulimit -n` (descripteurs), `net.core.somaxconn` (taille max de `listen`), `net.ipv4.ip_local_port_range`, `net.ipv4.tcp_tw_reuse`, `net.ipv4.tcp_keepalive_*` (valeurs par défaut : keepalive après 7200 s).
- **Abstract namespace** pour `AF_UNIX` (`\0nom`).
- **Raw/`AF_PACKET`** : `CAP_NET_RAW` ; `ping_group_range` pour ICMP sans privilège.
- **Signaux** : `SIGPIPE` ignoré par Python (→ `BrokenPipeError`) ; `EINTR` géré (PEP 475).
- **Conteneurs** : réseau partagé/isolé ; écouter sur `0.0.0.0` à l'intérieur du conteneur pour la publication de ports ; `localhost` du conteneur ≠ hôte.
- macOS : macOS : comportements BSD (`SO_REUSEPORT` différent, `TCP_KEEPALIVE` pour l'inactivité, `kqueue`).

### Sécurité {#securite-socket}

1. **Exposition** : écouter sur `127.0.0.1` par défaut ; `0.0.0.0`/`::` **seulement** si nécessaire, derrière un pare-feu. Un service de débogage sur `0.0.0.0` est une faille classique.
2. **Aucun chiffrement ni authentification** dans `socket` : tout transite **en clair** et sans identité du pair. Pour tout trafic hors boucle locale : **TLS** (`ssl`, [module associé](#module-ssl--tls-et-connexions-sécurisées)) avec validation de certificats ; authentification (jetons, mTLS) ; ne jamais inventer sa cryptographie.
3. **Valider toutes les entrées** : longueurs maximales (`MAX_MESSAGE`), nombre de champs, encodages ; **ne jamais** désérialiser avec `pickle` des données réseau (exécution de code) ; préférer JSON/MessagePack/Protocol Buffers + schéma.
4. **Déni de service** : délais **partout** (anti-« Slowloris »), plafond de **connexions simultanées** et **par adresse IP**, plafond de **mémoire par connexion**, contre-pression (tampons bornés), gestion de `EMFILE` dans la boucle d'`accept`.
5. **UDP** : adresse source **falsifiable** ; ne pas construire de **réflecteur/amplificateur** (réponse plus grande que la requête vers une source non authentifiée) ; limiter le débit ; authentifier les messages (HMAC avec nonce/horodatage contre la rejouabilité).
6. **Injection de protocole** : refuser `\r`/`\n` dans les valeurs insérées dans un protocole texte (en-têtes HTTP, SMTP, commandes) — voir `send_line`, `http_get`.
7. **`SO_REUSEADDR` sous Windows** : permet le détournement de port ; utiliser `SO_EXCLUSIVEADDRUSE`.
8. **Privilèges** : ne **pas** exécuter un serveur en root pour lier un port < 1024 (capacités, activation par socket systemd, redirection) ; si inévitable : lier puis **abandonner les privilèges** (`os.setuid`).
9. **Sockets Unix** : permissions du fichier (`0o600`), dossier privé, vérification du pair (`SO_PEERCRED`), nettoyage du fichier orphelin **avec contrôle** (`remove_stale_socket`), attention aux conditions de course (TOCTOU) sur `/tmp`.
10. **Résolution DNS** : latence bloquante (DoS), réponses malveillantes, **SSRF** : valider l'IP **résolue** et s'y connecter **directement** (voir [Sûreté : filtre « adresse publique » pour une fonction qui effectue des requêtes (anti-SSRF)](#sûreté--filtre--adresse-publique--pour-une-fonction-qui-effectue-des-requêtes-anti-ssrf)) ; ne pas faire confiance au DNS inverse.
11. **Sockets raw / sniffing** : outils **dual-use** ; usage uniquement autorisé ; journaliser ; privilèges minimaux (`CAP_NET_RAW` plutôt que root).
12. **Journalisation** : ne pas écrire de secrets ; échapper/limiter les données reçues (injection de journaux).
13. **Fuite de descripteurs** : sockets non héritables par défaut ; vérifier avant `exec`/`subprocess` (`close_fds`).
14. **Scan de ports** : peut être **illégal** sans autorisation ; liste blanche d'adresses ([Vérificateur de ports TCP limité aux réseaux autorisés](#vérificateur-de-ports-tcp-limité-aux-réseaux-autorisés)), limites de débit, documentation du périmètre.
15. **Erreurs bavardes** : ne pas renvoyer les traces Python au client ; messages d'erreur génériques.
16. **Réseaux de confiance** : le contrôle d'accès par adresse IP source n'est pas une authentification (usurpation, NAT, proxys).

### Performance

- **Envois** : regrouper les petits envois (`b"".join` / un seul `sendall`) ; l'**algorithme de Nagle** + ACK différés peut ajouter ~40 ms de latence sur de petits échanges requête/réponse → `TCP_NODELAY` pour les protocoles interactifs (et **écrire en un seul appel** pour éviter les paquets minuscules).
- **Réceptions** : lire par blocs de 16–256 Kio ; `recv_into` + `memoryview` évite des copies ; éviter la concaténation `+=` de `bytes` en boucle (quadratique) → `bytearray`/liste + `join`.
- **Fichiers** : `sock.sendfile()` (zéro copie).
- **Modèles de concurrence** : un thread par client (simple, ~10³ clients max), `selectors`/`asyncio` (10⁴+ clients, un seul thread), multi-processus + `SO_REUSEPORT` (multi-cœurs). Le GIL est libéré pendant les E/S : les threads aident pour l'attente réseau, pas pour le calcul.
- **Tampons noyau** : `SO_RCVBUF`/`SO_SNDBUF` pour les liaisons à fort produit débit×latence ; réglage automatique par défaut (Linux).
- **Backlog** : `listen(backlog)` ≥ rafale de connexions attendue ; limité par `somaxconn`.
- **Connexions** : réutiliser (keep-alive, pools) plutôt que d'ouvrir/fermer ; coût du handshake TCP (+ TLS).
- **Épuisement des ports éphémères** : trop de connexions sortantes vers la même destination (`TIME_WAIT`) → pools, `SO_REUSEADDR`/`tcp_tw_reuse` (Linux, avec précaution).
- **Unix sockets** : plus rapides que TCP en boucle locale.
- **Mesure** : `iperf3`, `time.perf_counter`, `tcpdump`, `ss -ti` (rtt, cwnd).
- **DNS** : mettre en cache les résultats de `getaddrinfo` ; la résolution est bloquante.

### Alternatives

| Besoin | Outil |
|---|---|
| Serveurs TCP/UDP simples (threads/processus) | `socketserver` (`ThreadingTCPServer`, `ForkingTCPServer`) — volet « Réseau complémentaire » (à venir) |
| E/S asynchrone haut niveau | `asyncio` (`open_connection`, `start_server`, protocoles/transports) — [module associé](#module-asyncio--programmation-asynchrone) |
| Multiplexage manuel | `selectors`, `select` — [module associé](#module-selectors--multiplexage-des) |
| Chiffrement TLS | `ssl` (`wrap_socket`/`SSLContext`) — [module associé](#module-ssl--tls-et-connexions-sécurisées) |
| HTTP | `http.client`, `urllib`, `requests`, `httpx`, `aiohttp` — volet « Réseau complémentaire » (à venir) et volet « Web, HTTP et API » (à venir) |
| SSH | `paramiko`, `asyncssh` — volet « Bibliothèques réseau externes » (à venir) |
| Paquets bruts / sniffing | `scapy`, `dpkt`, `pyshark` — volet « Bibliothèques réseau externes » (à venir) |
| Messagerie / RPC | ZeroMQ (`pyzmq`), gRPC, MQTT (`paho-mqtt`), Redis, RabbitMQ, `multiprocessing.connection` |
| Concurrence structurée | `trio`, `anyio` |
| Frameworks réseau | `Twisted`, `Tornado` |

### Comparaisons

| Critère | Threads | `selectors` | `asyncio` | Multi-processus (`SO_REUSEPORT`) |
|---|---|---|---|---|
| Complexité du code | **faible** | élevée | moyenne | moyenne |
| Passage à l'échelle (clients) | ~10³ | **10⁴+** | **10⁴+** | selon nombre de processus |
| Multi-cœurs | limité (GIL, hors E/S) | non | non (un cœur par processus) | **oui** |
| État partagé | verrous nécessaires | simple (un thread) | simple | difficile (IPC) |
| Bloquer dans un gestionnaire | n'affecte qu'un client | **gèle tout** | **gèle tout** | n'affecte qu'un processus |

| Critère | TCP | UDP | Unix (`AF_UNIX`) |
|---|---|---|---|
| Fiabilité/ordre | oui | non | oui (stream) |
| Frontières de messages | non | **oui** | non (stream) / oui (dgram) |
| Portée | réseau | réseau | **machine locale** |
| Contrôle d'accès | externe (pare-feu, TLS) | externe | **permissions du fichier + `SO_PEERCRED`** |
| Surcoût | handshake | minimal | minimal |

| Choix | Quand |
|---|---|
| `create_connection` / `create_server` | Cas courants (IPv4+IPv6, délais) |
| `socket.socket(...)` + options | Contrôle fin (raw, options, familles particulières) |
| `asyncio` | Beaucoup de connexions simultanées, code moderne |
| `socketserver` | Petits serveurs pédagogiques |

### Références officielles

**Références** : https://docs.python.org/3/library/socket.html · https://docs.python.org/3/howto/sockets.html · https://docs.python.org/3/library/selectors.html · https://beej.us/guide/bgnet/ · RFC 793/9293 (TCP), RFC 768 (UDP), RFC 792 (ICMP), RFC 1071 (checksum Internet), RFC 3493 (API sockets de base pour IPv6)

## Module `ssl` : TLS et connexions sécurisées

> **Note de vérification.** Rédigé à partir de la documentation officielle (https://docs.python.org/3/library/ssl.html) telle que je la connais, sans relecture en ligne pendant la rédaction ; les exemples n'ont **pas été exécutés**. `ssl` évolue vite (retraits en 3.12, dépréciations en 3.10/3.7) et dépend de la **version d'OpenSSL** liée à votre Python : vérifiez avec `ssl.OPENSSL_VERSION`. Points incertains marqués *(à vérifier)*.

> **Notes sur l'API (retraits importants).**
> - `ssl.wrap_socket()` (fonction du module) est **supprimée en 3.12** : utiliser `SSLContext.wrap_socket()`.
> - `ssl.match_hostname()` est **supprimée en 3.12** : la vérification du nom d'hôte est faite par `SSLContext.check_hostname`.
> - Les constantes `PROTOCOL_TLSv1`, `PROTOCOL_TLSv1_1`, `PROTOCOL_TLSv1_2`, `PROTOCOL_SSLv23` et les options `OP_NO_TLSv1*`/`OP_NO_SSLv*` sont **dépréciées** ; on règle `minimum_version`/`maximum_version`.
> - `SSLContext()` **sans argument** est **déprécié (3.10)** : utiliser `create_default_context()` ou `SSLContext(PROTOCOL_TLS_CLIENT / PROTOCOL_TLS_SERVER)`.

### Présentation

`ssl` ajoute **TLS** (*Transport Layer Security*, successeur de SSL) aux sockets : **chiffrement**, **intégrité** et **authentification** (du serveur, et éventuellement du client) sur TCP. C'est une enveloppe autour d'**OpenSSL**. HTTPS = HTTP sur TLS ; SMTPS, IMAPS, FTPS, MQTTS, bases de données (PostgreSQL, MySQL, Redis TLS) utilisent aussi TLS ; `http.client`, `urllib`, `smtplib`, `ftplib`, `asyncio` s'appuient sur ce module.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Serveur
    C->>S: ClientHello (versions, suites, SNI, ALPN, share de clé)
    S->>C: ServerHello + certificat + signature + Finished
    Note over C: Vérifie la chaîne de certificats,<br/>la validité, le NOM D'HÔTE
    C->>S: Finished
    C->>S: Données applicatives chiffrées
    S->>C: Données applicatives chiffrées
    C->>S: close_notify (fin propre)
```

Ce que TLS **garantit** (si correctement configuré) : **confidentialité** (écoute impossible), **intégrité** (modification détectée), **authenticité du serveur** (le certificat prouve que l'on parle au détenteur du nom). Ce qu'il **ne garantit pas** : l'honnêteté du serveur, la sécurité de l'application, ni l'anonymat (l'IP et souvent le nom `SNI` restent visibles).

### Objectif

- Écrire un **client TLS sûr** (vérification de chaîne **et** de nom d'hôte).
- Écrire un **serveur TLS** (certificats, versions, authentification client — **mTLS**).
- Lire et interpréter un **certificat** (`getpeercert`), surveiller les **expirations**.
- Diagnostiquer les erreurs de vérification (`SSLCertVerificationError`).
- Utiliser SNI, ALPN, reprise de session, handshake non bloquant, `wrap_bio`.
- Connaître les **erreurs classiques** (désactiver la vérification, versions obsolètes) et les éviter.

### Installation

Module intégré ; nécessite **OpenSSL** (embarqué dans les distributions Python officielles Windows/macOS, lié au système sous Linux). Outils utiles :

```bash
openssl version                      # outil en ligne de commande (génération de certificats, diagnostic)
python -m pip install certifi        # bundle de certificats racine de Mozilla (optionnel)
python -m pip install truststore     # utiliser le magasin de certificats du système (optionnel)
python -m pip install trustme        # certificats de TEST (optionnel)
python -m pip install cryptography   # générer/analyser des certificats (Partie 18)
```

### Importation

```python
import socket
import ssl
```

### Architecture et fonctionnement

#### Les objets

| Objet | Rôle |
|---|---|
| **`ssl.SSLContext`** | **Politique** : versions, vérification, certificats, suites, ALPN… **Un contexte configure N connexions** (à créer une fois et réutiliser). |
| **`ssl.SSLSocket`** | Socket **chiffré** (sous-classe de `socket.socket`), obtenu via `context.wrap_socket(...)`. Ne se crée **pas** directement. |
| **`ssl.SSLObject`** | Version **sans socket** (via `MemoryBIO`) : `context.wrap_bio(...)` ; sert à `asyncio` et aux E/S personnalisées. |
| **`ssl.MemoryBIO`** | Tampon mémoire de données chiffrées (entrée/sortie). |
| **`ssl.SSLSession`** | Session TLS réutilisable (reprise sans nouvelle négociation complète). |

#### Vérification : les trois piliers

Pour qu'une connexion cliente soit **réellement sûre** il faut **simultanément** :
1. **Valider la chaîne** de certificats jusqu'à une autorité racine **de confiance** (`verify_mode = CERT_REQUIRED` + magasin de CA chargé).
2. **Vérifier le nom d'hôte** (`check_hostname = True` + argument `server_hostname`) : le certificat doit être valide **pour le nom (ou l'IP) auquel on veut se connecter** (champ **SAN** — *Subject Alternative Name* ; le CN seul n'est plus utilisé).
3. **Vérifier la validité temporelle** (`notBefore` / `notAfter`) — fait automatiquement.

`ssl.create_default_context()` active tout cela. **Désactiver l'un d'eux** annule la protection contre l'attaque de l'**homme du milieu** (MITM).

#### Les valeurs de `verify_mode`

| Constante | Côté client | Côté serveur |
|---|---|---|
| `CERT_NONE` | **Aucune vérification** (Attention dangereux) | Ne demande pas de certificat client |
| `CERT_OPTIONAL` | Vérifie si le serveur en présente un (peu pertinent) | Demande un certificat client, **accepte** son absence |
| `CERT_REQUIRED` | **Exige** un certificat valide (défaut des contextes clients sûrs) | **Exige** un certificat client valide (**mTLS**) |

#### Versions de TLS

| Version | Statut |
|---|---|
| SSL 2/3 | **Cassés** ; désactivés/retirés |
| TLS 1.0 / 1.1 | **Obsolètes** (RFC 8996, 2021) ; à ne pas autoriser |
| **TLS 1.2** | Acceptable ; minimum recommandé |
| **TLS 1.3** | **Préféré** (handshake 1-RTT, suites modernes uniquement, confidentialité persistante obligatoire) |

Réglage : `context.minimum_version = ssl.TLSVersion.TLSv1_2` ; `context.maximum_version`. Les contextes `create_default_context()` et `PROTOCOL_TLS_CLIENT/SERVER` ont un **minimum de TLS 1.2** dans les versions récentes (selon OpenSSL et la politique de sécurité du système).

#### Certificats et chaîne de confiance

```
Certificat racine (CA, auto-signé, installé dans le magasin de confiance)
   └── Certificat intermédiaire (CA)
          └── Certificat « feuille » (serveur) : CN/SAN = nom du site, clé publique, dates, signature
```

- Le **serveur doit envoyer la chaîne complète** (feuille + intermédiaires) ; le client possède les racines.
- **X.509** : champs `subject`, `issuer`, `serialNumber`, `notBefore`, `notAfter`, `subjectAltName` (SAN), extensions (`basicConstraints`, `keyUsage`, `extendedKeyUsage`).
- **Révocation** (CRL, OCSP) : **non vérifiée par défaut** par Python (`verify_flags` permet CRL si vous les chargez) ; OCSP stapling n'est pas exposé.
- **Autosigné** : le certificat est son propre émetteur ; sûr **uniquement** si le client le connaît à l'avance (charge ce certificat comme CA, ou épingle son empreinte).
- **Let's Encrypt** (ACME) : certificats gratuits renouvelés automatiquement.

#### Où se trouvent les CA de confiance ?

| OS | Source par défaut de `load_default_certs()` |
|---|---|
| Linux | Chemins OpenSSL du système (`/etc/ssl/certs`, `/etc/pki/tls/certs`…) ; variables `SSL_CERT_FILE`, `SSL_CERT_DIR` |
| Windows | Magasins système `CA` et `ROOT` (via `ssl.enum_certificates`) |
| macOS | Python **python.org** : **bundle `certifi` à installer** (exécuter `Install Certificates.command`) ; Homebrew : OpenSSL de Homebrew |
| Tous | `certifi.where()` : bundle Mozilla, fourni par le paquet `certifi` ; `truststore` : utilise le magasin natif de l'OS |

#### SNI et ALPN

- **SNI** (*Server Name Indication*) : le client indique **le nom** demandé dans le `ClientHello` (en clair en TLS ≤ 1.3 sans ECH) → un serveur héberge plusieurs sites/certificats sur une IP. Côté client, c'est l'argument `server_hostname`.
- **ALPN** (*Application-Layer Protocol Negotiation*) : le client propose `["h2", "http/1.1"]`, le serveur choisit ; `selected_alpn_protocol()`.

#### Exceptions

```
OSError
└── ssl.SSLError                         (attributs : library, reason)
    ├── ssl.SSLZeroReturnError           (fermeture TLS propre : close_notify reçu)
    ├── ssl.SSLWantReadError             (non bloquant : attendre de pouvoir LIRE)
    ├── ssl.SSLWantWriteError            (non bloquant : attendre de pouvoir ÉCRIRE)
    ├── ssl.SSLSyscallError              (erreur système pendant l'opération)
    ├── ssl.SSLEOFError                  (fin de flux violant le protocole : tronqué)
    └── ssl.SSLCertVerificationError     (aussi ValueError ; verify_code, verify_message)
        = ssl.CertificateError (alias)
```

Codes de vérification OpenSSL fréquents (`exc.verify_code`) :

| Code | Signification |
|---|---|
| 10 | Certificat **expiré** |
| 18 | Certificat **autosigné** (feuille) |
| 19 | Autosigné **dans la chaîne** |
| 20 | **Émetteur introuvable** (CA inconnue / chaîne incomplète) |
| 62 | **Nom d'hôte** ne correspond pas (`HOSTNAME_MISMATCH`) |
| 64 | **Adresse IP** ne correspond pas |

### API complète et inventaire

#### Fonctions et constantes d'information

| API | Rôle |
|---|---|
| `ssl.create_default_context(purpose=Purpose.SERVER_AUTH, *, cafile=None, capath=None, cadata=None)` | Contexte **sûr** par défaut |
| `ssl.SSLContext(protocol=None)` | Contexte manuel (préférer `PROTOCOL_TLS_CLIENT`/`PROTOCOL_TLS_SERVER`) |
| `ssl.get_default_verify_paths()` | Chemins CA par défaut (`DefaultVerifyPaths`) |
| `ssl.get_server_certificate(addr, ssl_version=…, ca_certs=None, timeout=…)` | Récupère le certificat PEM d'un serveur (Attention sans vérification si `ca_certs` absent) |
| `ssl.cert_time_to_seconds(cert_time)` | Date de certificat → secondes epoch |
| `ssl.DER_cert_to_PEM_cert(der)` / `PEM_cert_to_DER_cert(pem)` | Conversions DER ↔ PEM |
| `ssl.enum_certificates(store_name)` / `ssl.enum_crls(store_name)` Windows | Lister le magasin Windows (`"CA"`, `"ROOT"`, `"MY"`) |
| `ssl.RAND_bytes(n)`, `RAND_status()`, `RAND_add(bytes, entropy)` | Générateur aléatoire OpenSSL (préférer `secrets`/`os.urandom`) |
| `ssl.OPENSSL_VERSION`, `OPENSSL_VERSION_INFO`, `OPENSSL_VERSION_NUMBER` | Version d'OpenSSL |
| `ssl.HAS_SNI`, `HAS_ALPN`, `HAS_TLSv1_3`, `HAS_ECDH`, `HAS_NEVER_CHECK_COMMON_NAME`, `HAS_NPN` (obsolète), `HAS_SSLv2`, `HAS_SSLv3`, `HAS_TLSv1`, `HAS_TLSv1_1`, `HAS_TLSv1_2`, `HAS_PSK` (3.13) | Fonctionnalités disponibles |
| ~~`ssl.wrap_socket`~~, ~~`ssl.match_hostname`~~ | **Supprimées en 3.12** |

#### `SSLContext` — attributs

| Attribut | Rôle |
|---|---|
| `protocol` | Protocole du contexte |
| `check_hostname` | Vérification du nom d'hôte (`bool`) |
| `verify_mode` | `CERT_NONE` / `CERT_OPTIONAL` / `CERT_REQUIRED` |
| `verify_flags` | `VERIFY_DEFAULT`, `VERIFY_CRL_CHECK_LEAF`, `VERIFY_CRL_CHECK_CHAIN`, `VERIFY_X509_STRICT`, `VERIFY_ALLOW_PROXY_CERTS`, `VERIFY_X509_TRUSTED_FIRST`, `VERIFY_X509_PARTIAL_CHAIN` |
| `minimum_version`, `maximum_version` | `ssl.TLSVersion.{MINIMUM_SUPPORTED, TLSv1_2, TLSv1_3, MAXIMUM_SUPPORTED, …}` (3.7) |
| `options` | `OP_NO_COMPRESSION`, `OP_CIPHER_SERVER_PREFERENCE`, `OP_NO_TICKET`, `OP_NO_RENEGOTIATION`, `OP_ENABLE_MIDDLEBOX_COMPAT`, `OP_SINGLE_DH_USE`, `OP_SINGLE_ECDH_USE`… |
| `keylog_filename` | Fichier de clés de session pour **Wireshark** (3.8) — Sécurité débogage uniquement |
| `sni_callback` | Fonction appelée côté serveur selon le nom SNI |
| `post_handshake_auth` | Authentification du client après le handshake (TLS 1.3) |
| `num_tickets` | Nombre de tickets de session TLS 1.3 (serveur) |
| `security_level` | Niveau de sécurité OpenSSL (3.10) |
| `hostname_checks_common_name` | Fallback sur le CN (désactivé par défaut) |

#### `SSLContext` — méthodes

`load_cert_chain(certfile, keyfile=None, password=None)`, `load_default_certs(purpose=SERVER_AUTH)`, `load_verify_locations(cafile=None, capath=None, cadata=None)`, `set_default_verify_paths()`, `get_ca_certs(binary_form=False)`, `cert_store_stats()`, `set_ciphers(ciphers)`, `get_ciphers()`, `set_alpn_protocols(protocols)`, `set_ecdh_curve(curve)`, `load_dh_params(dhfile)`, `set_servername_callback(callback)`, `session_stats()`, `wrap_socket(sock, server_side=False, do_handshake_on_connect=True, suppress_ragged_eofs=True, server_hostname=None, session=None)`, `wrap_bio(incoming, outgoing, server_side=False, server_hostname=None, session=None)`, `set_psk_client_callback`/`set_psk_server_callback` (3.13).

#### `SSLSocket` — méthodes et attributs

`read(len=1024, buffer=None)`, `write(buf)`, `recv`, `send`, `sendall`, `do_handshake()`, `getpeercert(binary_form=False)`, `cipher()`, `shared_ciphers()`, `compression()`, `version()`, `selected_alpn_protocol()`, `get_channel_binding(cb_type="tls-unique")`, `pending()`, `verify_client_post_handshake()`, `unwrap()`, `session`, `session_reused`, `context`, `server_side`, `server_hostname`.

#### `SSLObject`, `MemoryBIO`, `SSLSession`

`SSLObject` : `read`, `write`, `getpeercert`, `selected_alpn_protocol`, `cipher`, `shared_ciphers`, `compression`, `pending`, `do_handshake`, `unwrap`, `get_channel_binding`, `version`, `context`, `server_side`, `server_hostname`, `session`, `session_reused`. `MemoryBIO` : `read(n=-1)`, `write(b)`, `write_eof()`, `pending`, `eof`. `SSLSession` : `id`, `time`, `timeout`, `ticket_lifetime_hint`, `has_ticket`.

#### Énumérations et constantes

`ssl.Purpose` (`SERVER_AUTH`, `CLIENT_AUTH`), `ssl.VerifyMode`, `ssl.VerifyFlags`, `ssl.Options`, `ssl.TLSVersion`, `ssl.AlertDescription`, `ssl.SSLErrorNumber` (`SSL_ERROR_WANT_READ`, `SSL_ERROR_WANT_WRITE`, `SSL_ERROR_EOF`, `SSL_ERROR_SSL`, `SSL_ERROR_ZERO_RETURN`…), `ssl.CHANNEL_BINDING_TYPES`, `ssl.PROTOCOL_TLS_CLIENT`, `ssl.PROTOCOL_TLS_SERVER`, `ssl.PROTOCOL_TLS` (déprécié), `PROTOCOL_SSLv23`/`TLSv1*` (dépréciés), `ssl.CERT_NONE/OPTIONAL/REQUIRED`.

### Explication individuelle de chaque API

#### `ssl.create_default_context(purpose=Purpose.SERVER_AUTH, *, cafile=None, capath=None, cadata=None)`

- **Description.** Fabrique un `SSLContext` avec des **réglages sûrs**.
- **Paramètres.**

| Paramètre | Rôle |
|---|---|
| `purpose` | `Purpose.SERVER_AUTH` (défaut) : contexte **client** qui authentifie des serveurs ; `Purpose.CLIENT_AUTH` : contexte **serveur** (par défaut sans exigence de certificat client) |
| `cafile` / `capath` / `cadata` | Si **l'un d'eux est fourni**, **seuls ces certificats** sont approuvés (le magasin système **n'est pas** chargé) ; sinon les CA par défaut du système sont chargées |

- **Réglages obtenus (client).** `verify_mode = CERT_REQUIRED`, `check_hostname = True`, CA système, version minimale TLS 1.2, compression désactivée, suites modernes ; l'environnement variable `SSLKEYLOGFILE` est honorée (voir 12).
- **Retour.** `SSLContext`. **Exceptions.** `FileNotFoundError`/`ssl.SSLError` (fichier CA illisible).

```python
import ssl

client_context = ssl.create_default_context()                                  # système
pinned_context = ssl.create_default_context(cafile="mon_ca.pem")                # SEULEMENT cette CA
server_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)           # serveur (puis load_cert_chain)
print(client_context.verify_mode, client_context.check_hostname, client_context.minimum_version)
```

**Erreurs fréquentes.** Passer `cafile=` en croyant **ajouter** une CA au système (elle **remplace**) ; utiliser un contexte `CLIENT_AUTH` côté client ; oublier `load_cert_chain` côté serveur.

#### `ssl.SSLContext(protocol=None)` et `PROTOCOL_TLS_CLIENT` / `PROTOCOL_TLS_SERVER`

```python
import ssl

client = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)     # check_hostname=True, verify_mode=CERT_REQUIRED, AUCUNE CA chargée
client.load_default_certs()                          # → charger le magasin système

server = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)     # verify_mode=CERT_NONE ; à compléter par load_cert_chain
server.minimum_version = ssl.TLSVersion.TLSv1_2
```

`PROTOCOL_TLS_CLIENT`/`SERVER` négocient **la meilleure version commune** (c'est le sens moderne de « TLS » ; le nom `PROTOCOL_SSLv23` est trompeur et déprécié). Utiliser `create_default_context()` est préférable pour les clients.

#### Attributs de politique : `check_hostname`, `verify_mode`, `verify_flags`

- `check_hostname` : exige `server_hostname` à `wrap_socket` (sinon `ValueError: check_hostname requires server_hostname`). Pour passer à `False`, il faut **d'abord** mettre `verify_mode = CERT_NONE`... (l'ordre inverse lève `ValueError`) — et c'est **à proscrire** hors tests.
- `verify_mode` : voir [Les valeurs de `verify_mode`](#les-valeurs-de-verify_mode).
- `verify_flags` : par exemple `context.verify_flags |= ssl.VERIFY_X509_STRICT` (contrôles RFC plus stricts ; actif par défaut dans les versions récentes *(à vérifier)*) ; `VERIFY_CRL_CHECK_LEAF` exige d'avoir **chargé des CRL** (sinon échec de toutes les vérifications).

#### `minimum_version`, `maximum_version`, `options`

```python
import ssl

context = ssl.create_default_context()
context.minimum_version = ssl.TLSVersion.TLSv1_3        # n'accepter que TLS 1.3
context.maximum_version = ssl.TLSVersion.MAXIMUM_SUPPORTED
context.options |= ssl.OP_NO_COMPRESSION                # déjà actif par défaut (CRIME)
print(context.minimum_version, ssl.HAS_TLSv1_3)
```

Définir `minimum_version` plutôt que combiner `OP_NO_TLSv1`, `OP_NO_TLSv1_1`… (dépréciées). `maximum_version` sert aux tests de compatibilité.

#### Charger des certificats : `load_default_certs`, `load_verify_locations`, `load_cert_chain`, `set_default_verify_paths`

| Méthode | Usage |
|---|---|
| `load_default_certs(purpose=SERVER_AUTH)` | CA système (OpenSSL paths + Windows magasins `ROOT`/`CA`) |
| `set_default_verify_paths()` | Chemins OpenSSL par défaut (`ssl.get_default_verify_paths()`) |
| `load_verify_locations(cafile=None, capath=None, cadata=None)` | **Ajoute** des CA de confiance : `cafile` (fichier PEM, possiblement plusieurs certificats), `capath` (dossier haché OpenSSL), `cadata` (`str` PEM ou `bytes` DER) |
| `load_cert_chain(certfile, keyfile=None, password=None)` | **Identité** de cette extrémité : certificat (+ intermédiaires) et clé privée ; `password` : `str`/`bytes` ou **fonction** retournant le mot de passe de la clé |

```python
import ssl

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain("server.pem", "server.key")                         # clé séparée
# context.load_cert_chain("fullchain.pem")                                   # clé dans le même fichier
# context.load_cert_chain("server.pem", "server.key", password=lambda: input("phrase secrète : "))
```

`FileNotFoundError`, `ssl.SSLError` (`KEY_VALUES_MISMATCH` : la clé ne correspond pas au certificat ; `bad decrypt` : mauvaise phrase secrète). Protéger la clé privée : droits `0o600`, propriétaire dédié, ne jamais la committer.

#### Inspection du magasin : `get_ca_certs`, `cert_store_stats`, `ssl.get_default_verify_paths`

```python
import ssl

context = ssl.create_default_context()
print(context.cert_store_stats())                 # {'x509_ca': N, 'crl': 0, 'x509': N}
print(len(context.get_ca_certs()))                # certificats CA chargés (sous Linux avec capath : ceux utilisés/chargés paresseusement)
print(ssl.get_default_verify_paths())             # cafile, capath, openssl_cafile_env, …
```

#### Suites de chiffrement : `set_ciphers`, `get_ciphers`, `set_ecdh_curve`, `load_dh_params`

- `set_ciphers("ECDHE+AESGCM:ECDHE+CHACHA20")` : chaîne au format OpenSSL ; **n'agit que sur TLS ≤ 1.2** (les suites de TLS 1.3 ne se règlent pas par cette méthode). `ssl.SSLError: No cipher can be selected` si la liste est vide.
- `get_ciphers()` : liste de dictionnaires (`name`, `protocol`, `strength_bits`…).
- **Ne personnalisez pas** sans raison de conformité : les défauts de Python/OpenSSL sont plus sûrs que la plupart des listes manuelles.
- `set_ecdh_curve("prime256v1")`, `load_dh_params("dh.pem")` : paramètres avancés (suites DHE).

```python
for suite in ssl.create_default_context().get_ciphers()[:5]:
    print(suite["name"], suite["protocol"], suite["strength_bits"])
```

#### `SSLContext.wrap_socket(sock, server_side=False, do_handshake_on_connect=True, suppress_ragged_eofs=True, server_hostname=None, session=None)`

| Paramètre | Rôle |
|---|---|
| `sock` | Socket TCP **connecté** (client) ou socket **accepté** (serveur) — il est **détaché** (utiliser l'`SSLSocket` retourné) |
| `server_side` | `True` côté serveur |
| `do_handshake_on_connect` | `True` : handshake **immédiat** (bloquant, ou soumis au délai du socket) ; `False` : appeler `do_handshake()` plus tard (non bloquant) |
| `suppress_ragged_eofs` | `True` (défaut) : une fin de flux **sans** `close_notify` est traitée comme un EOF normal (`recv()` → `b""`) ; `False` : lève `SSLEOFError` → **permet de détecter une troncature** |
| `server_hostname` | **Nom attendu** (SNI + vérification) : obligatoire pour un client avec `check_hostname=True` |
| `session` | `SSLSession` à reprendre |

**Retour.** `SSLSocket`. **Exceptions.** `ssl.SSLCertVerificationError`, `ssl.SSLError`, `ValueError`, `TimeoutError`, `OSError`.

**Client sûr minimal :**

```python
import socket
import ssl

host = "example.com"
context = ssl.create_default_context()
with socket.create_connection((host, 443), timeout=5.0) as raw:
    with context.wrap_socket(raw, server_hostname=host) as tls:        # handshake + vérifications ICI
        print(tls.version(), tls.cipher())
        tls.sendall(f"HEAD / HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n".encode("ascii"))
        print(tls.recv(200).decode("iso-8859-1").splitlines()[0])
```

**Serveur (socket d'écoute puis enveloppe par connexion) :**

```python
import socket
import ssl
import threading


def handle(context: ssl.SSLContext, raw: socket.socket, address) -> None:
    raw.settimeout(10.0)                                    # le handshake est soumis à ce délai
    try:
        with context.wrap_socket(raw, server_side=True) as tls:      # handshake DANS le thread du client
            tls.settimeout(30.0)
            while data := tls.recv(4096):
                tls.sendall(data)
    except (ssl.SSLError, OSError) as exc:
        print(f"{address} : {exc}")


def serve(host: str, port: int, certfile: str, keyfile: str) -> None:
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certfile, keyfile)
    with socket.create_server((host, port)) as server:
        while True:
            raw, address = server.accept()                  # accept sur le socket NON chiffré
            threading.Thread(target=handle, args=(context, raw, address), daemon=True).start()
```

> Pourquoi accepter **avant** d'envelopper ? Si on enveloppe le **socket d'écoute** (`context.wrap_socket(server, server_side=True)`), `accept()` effectue le **handshake dans la boucle d'acceptation** : un client lent ou malveillant **bloque tous les autres**. Envelopper par connexion (avec délai) évite ce déni de service.

#### Informations sur la connexion : `version`, `cipher`, `shared_ciphers`, `compression`, `selected_alpn_protocol`, `session`, `session_reused`

```python
tls.version()                    # 'TLSv1.3'
tls.cipher()                     # ('TLS_AES_256_GCM_SHA384', 'TLSv1.3', 256)  : (nom, version, bits)
tls.shared_ciphers()             # côté serveur : suites communes avec le client
tls.compression()                # None (désactivée)
tls.selected_alpn_protocol()     # 'h2', 'http/1.1' ou None
tls.session_reused               # True si reprise de session
tls.context, tls.server_hostname, tls.server_side
```

#### `getpeercert(binary_form=False)`

- Retourne le certificat **du pair** :
  - `binary_form=False` (défaut) : un **`dict`** si le certificat a été **validé** ; `{}` (dictionnaire vide) si la vérification est désactivée (`CERT_NONE`) ou si le pair n'a pas présenté de certificat (client sans cert côté serveur).
  - `binary_form=True` : certificat **DER** (`bytes`), toujours disponible.
- Clés du dictionnaire : `subject`, `issuer`, `version`, `serialNumber`, `notBefore`, `notAfter`, `subjectAltName`, éventuellement `OCSP`, `caIssuers`, `crlDistributionPoints`.

```python
import socket
import ssl

host = "example.com"
context = ssl.create_default_context()
with socket.create_connection((host, 443), timeout=5.0) as raw, context.wrap_socket(raw, server_hostname=host) as tls:
    cert = tls.getpeercert()
    subject = dict(item[0] for item in cert["subject"])             # tuple de tuples de tuples → dict
    issuer = dict(item[0] for item in cert["issuer"])
    print("sujet     :", subject.get("commonName"))
    print("émetteur  :", issuer.get("organizationName"))
    print("SAN       :", [value for kind, value in cert.get("subjectAltName", ()) if kind == "DNS"][:5])
    print("expire    :", cert["notAfter"], "->", ssl.cert_time_to_seconds(cert["notAfter"]))
    der = tls.getpeercert(binary_form=True)                          # pour empreinte/épinglage
```

#### Utilitaires de certificats

- `ssl.cert_time_to_seconds("Jun  1 12:00:00 2026 GMT")` → secondes epoch (UTC).
- `ssl.DER_cert_to_PEM_cert(der)` → `str` PEM ; `ssl.PEM_cert_to_DER_cert(pem)` → `bytes`.
- `ssl.get_server_certificate(("example.com", 443), ca_certs=None, timeout=5.0)` → `str` PEM. **sans `ca_certs`, aucune validation** (il sert à **inspecter**, jamais à décider d'une confiance). Pour analyser un PEM (extensions, dates précises…), utiliser `cryptography` (`x509.load_pem_x509_certificate`, volet « Cryptographie et sécurité » (à venir)).
- `ssl.enum_certificates("ROOT")` Windows : liste `(cert_der, encoding, trust)`.

```python
import hashlib, ssl
pem = ssl.get_server_certificate(("example.com", 443), timeout=5.0)           # PEM, NON validé
der = ssl.PEM_cert_to_DER_cert(pem)
print("SHA-256 :", hashlib.sha256(der).hexdigest())
```

#### Exceptions : `SSLError` et sous-classes

```python
import socket
import ssl

def describe_failure(host: str, port: int = 443) -> str:
    context = ssl.create_default_context()
    try:
        with socket.create_connection((host, port), timeout=5.0) as raw, context.wrap_socket(raw, server_hostname=host) as tls:
            return f"OK {tls.version()}"
    except ssl.SSLCertVerificationError as exc:          # AVANT SSLError (sous-classe)
        return f"certificat refusé : code {exc.verify_code} — {exc.verify_message}"
    except ssl.SSLError as exc:
        return f"erreur TLS : {exc.reason} ({exc.library})"
    except socket.gaierror as exc:
        return f"résolution impossible : {exc}"
    except TimeoutError:
        return "délai dépassé"
    except OSError as exc:
        return f"erreur réseau : {exc}"
```

**Messages TLS usuels** (`exc.reason`) : `CERTIFICATE_VERIFY_FAILED` (chaîne/nom/date invalides), `WRONG_VERSION_NUMBER` (le serveur ne parle pas TLS sur ce port : on a contacté un port HTTP **clair** ou inversement), `TLSV1_ALERT_PROTOCOL_VERSION`/`UNSUPPORTED_PROTOCOL` (versions incompatibles), `SSLV3_ALERT_HANDSHAKE_FAILURE`/`NO_SHARED_CIPHER` (aucune suite commune), `UNEXPECTED_EOF_WHILE_READING` (fermeture sans `close_notify`), `TLSV1_ALERT_UNKNOWN_CA` (le **pair** ne fait pas confiance à notre certificat : typique d'un mTLS), `CERTIFICATE_REQUIRED`/`TLSV13_ALERT_CERTIFICATE_REQUIRED` (le serveur exige un certificat client), `SSLV3_ALERT_BAD_CERTIFICATE`.

#### Lecture/écriture et fermeture : `read`, `write`, `recv`, `send`, `sendall`, `pending`, `unwrap`

- `recv`, `send`, `sendall` : comme pour `socket` (les drapeaux `flags` non nuls sont **refusés**). `read(len, buffer)`/`write(data)` : variantes. `recv_into` fonctionne.
- `pending()` : nombre d'octets **déjà déchiffrés** en attente dans le tampon TLS. Avec `select`/`selectors`, un socket TLS peut avoir des données **disponibles sans que le descripteur soit lisible** : après chaque lecture, **boucler** tant que `pending() > 0`.
- `unwrap()` : envoie `close_notify`, attend celui du pair et **retourne le socket TCP sous-jacent** (pour continuer en clair, ex. `STARTTLS` inverse).
- **Fermeture propre** : `tls.close()` ne garantit pas l'envoi de `close_notify` dans tous les cas ; pour des protocoles où la **fin** doit être authentique, utiliser `unwrap()` et `suppress_ragged_eofs=False` pour détecter les troncatures (attaque : un intermédiaire coupe la connexion et fait croire à une fin légitime).

#### Mode non bloquant : `do_handshake`, `SSLWantReadError`, `SSLWantWriteError`

```python
import select
import socket
import ssl

def nonblocking_handshake(tls: ssl.SSLSocket, timeout: float = 5.0) -> None:
    tls.setblocking(False)
    while True:
        try:
            tls.do_handshake()
            return
        except ssl.SSLWantReadError:
            ready = select.select([tls], [], [], timeout)[0]
        except ssl.SSLWantWriteError:
            ready = select.select([], [tls], [], timeout)[1]
        if not ready:
            raise TimeoutError("handshake TLS : délai dépassé")


context = ssl.create_default_context()
raw = socket.create_connection(("example.com", 443), timeout=5.0)
tls = context.wrap_socket(raw, server_hostname="example.com", do_handshake_on_connect=False)
nonblocking_handshake(tls)
print(tls.version())
tls.close()
```

Même principe pour `recv`/`send` en non bloquant : `SSLWantReadError` signifie « attends que le **socket soit lisible** », `SSLWantWriteError` « attends qu'il soit **inscriptible** » (indépendamment de l'opération demandée).

#### `wrap_bio`, `SSLObject`, `MemoryBIO`

Pour intégrer TLS dans **votre propre boucle d'E/S** (c'est ce que fait `asyncio`) : on échange des octets **chiffrés** via deux `MemoryBIO` et on traite les clairs via un `SSLObject`.

```python
import ssl

context = ssl.create_default_context()
incoming, outgoing = ssl.MemoryBIO(), ssl.MemoryBIO()                   # octets chiffrés reçus / à envoyer
tls = context.wrap_bio(incoming, outgoing, server_hostname="example.com")
try:
    tls.do_handshake()
except ssl.SSLWantReadError:
    hello = outgoing.read()                                              # ClientHello à envoyer sur VOTRE transport
    print(len(hello), "octets à transmettre ; réponses à injecter avec incoming.write(...)")
```

`MemoryBIO` : `write(b)` (injecter des octets reçus), `read(n=-1)` (récupérer des octets à envoyer), `write_eof()`, `pending`, `eof`. `SSLObject` n'a **pas** de méthodes de socket (`recv`, `send`) : `read`/`write` + gestion des `WantRead/WantWrite`.

#### SNI côté serveur : `sni_callback` / `set_servername_callback`

```python
import ssl

context_a = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); context_a.load_cert_chain("a.pem", "a.key")
context_b = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); context_b.load_cert_chain("b.pem", "b.key")
by_name = {"a.example.test": context_a, "b.example.test": context_b}

def choose_context(tls: ssl.SSLSocket, server_name: str | None, initial_context: ssl.SSLContext):
    if server_name in by_name:
        tls.context = by_name[server_name]            # change de contexte (donc de certificat) pour CETTE connexion
    return None                                       # None = continuer ; sinon un code ssl.ALERT_DESCRIPTION_*

default = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
default.load_cert_chain("default.pem", "default.key")
default.sni_callback = choose_context
```

`server_name` peut valoir `None` (client sans SNI). Valider/normaliser le nom ; ne pas lever d'exception dans le rappel.

#### ALPN : `set_alpn_protocols`, `selected_alpn_protocol`

```python
client_context = ssl.create_default_context()
client_context.set_alpn_protocols(["h2", "http/1.1"])            # préférence décroissante
# ... après wrap_socket :
# protocol = tls.selected_alpn_protocol()                         # 'h2' si le serveur le supporte, None si pas d'ALPN
```

Côté serveur : `server_context.set_alpn_protocols(["http/1.1"])`. `HAS_ALPN` indique la disponibilité. Si aucun protocole n'est commun, le handshake peut échouer (`NO_APPLICATION_PROTOCOL`).

#### Authentification mutuelle (**mTLS**)

Serveur : exiger un certificat client signé par **votre** CA.

```python
import ssl

server_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
server_context.load_cert_chain("server.pem", "server.key")
server_context.verify_mode = ssl.CERT_REQUIRED
server_context.load_verify_locations(cafile="client_ca.pem")        # CA qui signe les certificats clients

# après accept + wrap_socket(server_side=True) :
# peer = tls.getpeercert()                                           # dict (client validé)
# client_cn = dict(item[0] for item in peer["subject"])["commonName"]  # identité du client
```

Client :

```python
client_context = ssl.create_default_context(cafile="server_ca.pem")
client_context.load_cert_chain("client.pem", "client.key")           # présente SON certificat
```

L'identité authentifiée est celle du **certificat** (champ `subject`/`SAN`) : à mettre en correspondance avec des **autorisations** applicatives ; la **révocation** (clé compromise) doit être gérée (CRL, certificats de courte durée).

#### Épinglage (*pinning*) d'empreinte

```python
import hashlib
import hmac
import socket
import ssl

def connect_pinned(host: str, port: int, expected_sha256_hex: str, context: ssl.SSLContext) -> ssl.SSLSocket:
    raw = socket.create_connection((host, port), timeout=5.0)
    tls = context.wrap_socket(raw, server_hostname=host)             # vérification normale D'ABORD
    fingerprint = hashlib.sha256(tls.getpeercert(binary_form=True)).hexdigest()
    if not hmac.compare_digest(fingerprint, expected_sha256_hex.lower()):
        tls.close()
        raise ssl.SSLError(f"empreinte inattendue : {fingerprint}")
    return tls
```

L'épinglage **complète** la validation (ne la remplace pas) ; il complique les **renouvellements** de certificats (épingler la **clé publique** ou prévoir une empreinte de secours).

#### Reprise de session

```python
context = ssl.create_default_context()
with socket.create_connection((host, 443), timeout=5) as raw, context.wrap_socket(raw, server_hostname=host) as first:
    first.sendall(b"...")                    # TLS 1.3 : le ticket arrive APRÈS le handshake : lire des données d'abord
    first.recv(1)
    session = first.session
with socket.create_connection((host, 443), timeout=5) as raw, context.wrap_socket(raw, server_hostname=host, session=session) as second:
    print("session reprise :", second.session_reused)
```

Gain : handshake abrégé (latence et CPU). Les sessions reposent sur des clés de tickets du serveur (rotation recommandée).

#### Canal de liaison : `get_channel_binding(cb_type="tls-unique")`

Retourne des octets liés à **cette** connexion TLS (`ssl.CHANNEL_BINDING_TYPES`, ex. `"tls-unique"`) ; utilisés par certains mécanismes d'authentification (SCRAM-PLUS, Kerberos) pour **lier** l'identité applicative au canal TLS et empêcher le relais par un intermédiaire. (`tls-unique` n'est pas défini pour TLS 1.3 : prudence *(à vérifier)*.)

#### Aléa OpenSSL : `RAND_bytes`, `RAND_status`, `RAND_add`

`ssl.RAND_bytes(16)` → 16 octets sûrs ; `ssl.RAND_status()` → `True` si la source est correctement initialisée. En pratique : **`secrets`/`os.urandom`** (volet « Cryptographie et sécurité » (à venir)) suffisent et sont plus simples.

#### Informations de version et fonctionnalités

```python
import ssl
print(ssl.OPENSSL_VERSION, ssl.OPENSSL_VERSION_INFO)                 # 'OpenSSL 3.0.13 30 Jan 2024', (3, 0, 0, 13, 0)
print({name: getattr(ssl, name) for name in ("HAS_SNI", "HAS_ALPN", "HAS_TLSv1_3", "HAS_ECDH", "HAS_NEVER_CHECK_COMMON_NAME")})
print(ssl.get_default_verify_paths())
```

### Exemples pratiques

#### Générer des certificats de test (OpenSSL)

```bash
# Certificat AUTOSIGNÉ pour localhost (SAN indispensable : Python ignore le CN pour vérifier le nom)
openssl req -x509 -newkey rsa:2048 -nodes -keyout key.pem -out cert.pem -days 365 \
    -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
chmod 600 key.pem                     # Linux/macOS : protéger la clé privée
openssl x509 -in cert.pem -noout -text | head -n 30      # inspecter le certificat
```

- Les options `-addext` exigent **OpenSSL ≥ 1.1.1** ; Windows : `openssl` est fourni avec Git for Windows ou à installer à part.
- Alternatives : `mkcert` (CA locale de développement), Python `trustme`/`cryptography` (volet « Cryptographie et sécurité » (à venir)).

#### Écho TLS complet (serveur + client, certificat autosigné de confiance)

```python
#!/usr/bin/env python3
"""tls_echo.py — écho TLS.

Serveur : python tls_echo.py server --cert cert.pem --key key.pem
Client  : python tls_echo.py client --cafile cert.pem --host localhost "bonjour"
"""
from __future__ import annotations

import argparse
import socket
import ssl
import threading


def handle(context: ssl.SSLContext, raw: socket.socket, address) -> None:
    raw.settimeout(10.0)
    try:
        with context.wrap_socket(raw, server_side=True) as tls:
            print(f"{address} : {tls.version()} {tls.cipher()[0]}")
            tls.settimeout(30.0)
            while data := tls.recv(4096):
                tls.sendall(data)
    except (ssl.SSLError, OSError) as exc:
        print(f"{address} : {exc}")


def run_server(host: str, port: int, cert: str, key: str) -> None:
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(cert, key)
    with socket.create_server((host, port)) as server:
        print("TLS en écoute sur", server.getsockname())
        while True:
            raw, address = server.accept()
            threading.Thread(target=handle, args=(context, raw, address), daemon=True).start()


def run_client(host: str, port: int, cafile: str, text: str) -> None:
    context = ssl.create_default_context(cafile=cafile)          # fait confiance UNIQUEMENT à ce certificat
    with socket.create_connection((host, port), timeout=5.0) as raw:
        with context.wrap_socket(raw, server_hostname=host) as tls:   # nom vérifié contre le SAN
            print("connecté :", tls.version(), tls.cipher())
            tls.sendall(text.encode("utf-8"))
            print(tls.recv(4096).decode("utf-8"))                 # écho (message court : un seul recv suffit ici)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["server", "client"])
    parser.add_argument("message", nargs="?", default="bonjour")
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=8443)
    parser.add_argument("--cert", default="cert.pem")
    parser.add_argument("--key", default="key.pem")
    parser.add_argument("--cafile", default="cert.pem")
    args = parser.parse_args()
    try:
        if args.mode == "server":
            run_server(args.host if args.host != "localhost" else "127.0.0.1", args.port, args.cert, args.key)
        else:
            run_client(args.host, args.port, args.cafile, args.message)
    except KeyboardInterrupt:
        pass
    except ssl.SSLCertVerificationError as exc:
        print(f"certificat refusé ({exc.verify_code}) : {exc.verify_message}")
    except (ssl.SSLError, OSError) as exc:
        print("erreur :", exc)


if __name__ == "__main__":
    main()
```

Remarque : en TLS, `shutdown(SHUT_WR)` n'a pas le même sens qu'en TCP clair (la demi-fermeture TLS n'est pas portable) ; concevoir le protocole avec des **messages délimités** (le module [`socket`](#module-socket--programmation-réseau-bas-niveau)).

#### Surveiller l'expiration de certificats

```python
from __future__ import annotations

import socket
import ssl
import time
from concurrent.futures import ThreadPoolExecutor


def days_until_expiry(host: str, port: int = 443, timeout: float = 5.0) -> float:
    context = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=timeout) as raw:
        with context.wrap_socket(raw, server_hostname=host) as tls:
            cert = tls.getpeercert()
    return (ssl.cert_time_to_seconds(cert["notAfter"]) - time.time()) / 86400.0


def check(host: str) -> tuple[str, str]:
    try:
        days = days_until_expiry(host)
        status = "OK" if days > 30 else "À RENOUVELER" if days > 0 else "EXPIRÉ"
        return host, f"{status} ({days:.0f} jours)"
    except ssl.SSLCertVerificationError as exc:                  # un certificat expiré est refusé ICI
        return host, f"INVALIDE : {exc.verify_message}"
    except (ssl.SSLError, OSError) as exc:
        return host, f"ERREUR : {exc}"


if __name__ == "__main__":
    hosts = ["example.com", "localhost"]                         # vos propres services
    with ThreadPoolExecutor(max_workers=8) as pool:
        for host, result in pool.map(check, hosts):
            print(f"{host:30} {result}")
```

#### Diagnostic d'un échec de vérification

```python
import socket
import ssl

VERIFY_HELP = {
    10: "certificat expiré : renouveler côté serveur",
    18: "certificat autosigné : le charger comme CA (cafile=) ou épingler son empreinte",
    19: "autosigné dans la chaîne : CA racine inconnue du client",
    20: "émetteur introuvable : chaîne incomplète (le serveur doit envoyer les intermédiaires) ou CA absente du magasin",
    62: "le nom ne figure pas dans le SAN du certificat (vérifier server_hostname et le SAN)",
    64: "l'adresse IP ne figure pas dans le SAN",
}

def diagnose(host: str, port: int = 443) -> None:
    context = ssl.create_default_context()
    try:
        with socket.create_connection((host, port), timeout=5.0) as raw, context.wrap_socket(raw, server_hostname=host):
            print(host, ": OK")
    except ssl.SSLCertVerificationError as exc:
        print(host, ":", exc.verify_message, "->", VERIFY_HELP.get(exc.verify_code, "voir la documentation OpenSSL"))
    except ssl.SSLError as exc:
        print(host, ": erreur TLS :", exc.reason)
    except OSError as exc:
        print(host, ": erreur réseau :", exc)
```

 **Anti-modèle à ne jamais copier** (désactive toute sécurité, rend le MITM trivial) :

```python
# NE FAITES PAS CELA en production
context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE
# ou : ssl._create_unverified_context()
```

La bonne réponse à une erreur de certificat est de **corriger la cause** (installer la CA, corriger le SAN, renouveler le certificat, `cafile=`), pas de **désactiver la vérification**. Pour des **tests locaux** : génération d'un certificat avec SAN ([Générer des certificats de test (OpenSSL)](#générer-des-certificats-de-test-openssl)) et `cafile=`.

#### mTLS — commandes de génération (laboratoire)

```bash
# 1) CA de laboratoire
openssl req -x509 -newkey rsa:2048 -nodes -keyout ca.key -out ca.pem -days 365 -subj "/CN=Lab CA"
# 2) Certificat serveur signé par la CA (avec SAN)
printf "subjectAltName=DNS:localhost,IP:127.0.0.1\n" > server.ext
openssl req -newkey rsa:2048 -nodes -keyout server.key -out server.csr -subj "/CN=localhost"
openssl x509 -req -in server.csr -CA ca.pem -CAkey ca.key -CAcreateserial -out server.pem -days 365 -extfile server.ext
# 3) Certificat client signé par la même CA
openssl req -newkey rsa:2048 -nodes -keyout client.key -out client.csr -subj "/CN=client1"
openssl x509 -req -in client.csr -CA ca.pem -CAkey ca.key -CAcreateserial -out client.pem -days 365
```

Serveur : `verify_mode = CERT_REQUIRED`, `load_verify_locations("ca.pem")`, `load_cert_chain("server.pem", "server.key")` ; client : `create_default_context(cafile="ca.pem")` + `load_cert_chain("client.pem", "client.key")`. Sans certificat client, le handshake échoue (`CERTIFICATE_REQUIRED` côté client / `PEER_DID_NOT_RETURN_A_CERTIFICATE` côté serveur).

#### Utiliser un contexte avec les bibliothèques standard

```python
import http.client
import smtplib
import ssl
import urllib.request

context = ssl.create_default_context(cafile="mon_ca.pem")

conn = http.client.HTTPSConnection("intranet.example.test", context=context, timeout=10)        # Partie 8.F
with urllib.request.urlopen("https://intranet.example.test/", context=context, timeout=10) as response:
    print(response.status)

with smtplib.SMTP("smtp.example.test", 587, timeout=10) as smtp:
    smtp.starttls(context=context)                       # STARTTLS : le chiffrement démarre APRÈS le dialogue en clair
    smtp.ehlo()
```

- `requests`/`httpx` : `verify="mon_ca.pem"` ; `requests` utilise son **propre** bundle (`certifi`) et honore `REQUESTS_CA_BUNDLE`/`CURL_CA_BUNDLE`.
- `truststore.inject_into_ssl()` : fait utiliser le **magasin de l'OS** par `ssl`/`urllib`/`requests` (utile derrière un proxy d'entreprise qui réécrit les certificats).

#### Écrire un test avec des certificats jetables (`trustme`)

```python
import ssl
import trustme                      # pip install trustme

ca = trustme.CA()
server_cert = ca.issue_cert("localhost", "127.0.0.1")
server_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
server_cert.configure_cert(server_context)       # charge certificat + clé
client_context = ssl.create_default_context()
ca.configure_trust(client_context)               # le client fait confiance à cette CA de test
```

Idéal pour des tests automatisés sans fichiers ni `openssl`.

### Cas d'utilisation réels

Clients HTTPS (`urllib`, `requests`, `httpx`), serveurs internes (API, supervision) avec certificats d'entreprise, **mTLS** entre microservices, surveillance de **dates d'expiration**, `STARTTLS` (SMTP, IMAP, FTP), connexions chiffrées aux bases de données, outils d'audit (versions TLS supportées par un serveur **autorisé**), tunnels et relais TLS, protocoles IoT (MQTT sur TLS).

### Spécificités Windows

- Le magasin de confiance est le **magasin Windows** (`ROOT`, `CA`) : `load_default_certs()` l'utilise via `enum_certificates` ; les CA ajoutées par l'entreprise (proxy d'inspection) y figurent.
- Chargement **paresseux** : certains certificats racine ne sont ajoutés au magasin Windows que lorsqu'ils sont **demandés** (Windows Update) ; une erreur « émetteur introuvable » peut disparaître après une première visite d'un site avec navigateur/PowerShell.
- `openssl` n'est pas livré : l'obtenir (Git for Windows, Chocolatey/winget, `choco install openssl`), ou utiliser `mkcert`/`trustme`/`cryptography`.
- Les fichiers de clés n'ont pas de droits Unix : utiliser les **ACL** NTFS (`icacls`) ; les clés non exportables restent dans le magasin Windows (non utilisables directement par `ssl`).
- Chemins avec `\` : préférer `pathlib`/chaînes brutes pour `cafile`.
- `Schannel` (API TLS native de Windows) n'est **pas** utilisée par `ssl` (OpenSSL embarqué dans Python).

### Spécificités Linux

- Magasin : `/etc/ssl/certs/ca-certificates.crt` (Debian/Ubuntu), `/etc/pki/tls/certs/ca-bundle.crt` (RHEL/Fedora) ; ajouter une CA d'entreprise : copier dans `/usr/local/share/ca-certificates/` puis `update-ca-certificates` (Debian) ou `/etc/pki/ca-trust/source/anchors/` + `update-ca-trust` (RHEL). Variables : `SSL_CERT_FILE`, `SSL_CERT_DIR`.
- Python **lié à l'OpenSSL du système** (ou `pyenv` compilé contre une version donnée : installer `libssl-dev` **avant** de compiler, sinon `ModuleNotFoundError: No module named '_ssl'`).
- Politique de sécurité système (**`SECLEVEL`**, crypto-policies sous RHEL/Fedora) : peut interdire TLS 1.0/1.1, certaines suites et signatures SHA-1 même si vous les autorisez.
- Droits des clés privées : `0o600`, propriétaire du service (`root` n'est pas nécessaire) ; `systemd` : `LoadCredential=`.
- Conteneurs/images minimales : installer `ca-certificates`.
- macOS : macOS : Python.org → exécuter `Install Certificates.command` (installe `certifi`) ; Homebrew : `ca-certificates`.

### Sécurité

1. **Ne jamais désactiver la vérification** (`CERT_NONE`, `check_hostname=False`, `_create_unverified_context`, `verify=False` dans `requests`) : rend le MITM trivial. Résoudre la cause réelle.
2. **Toujours** `server_hostname` (nom attendu) côté client ; certificats **avec SAN** ; pour une **IP**, le certificat doit contenir une entrée `IP:` dans le SAN.
3. **Versions** : minimum **TLS 1.2** (idéalement 1.3) ; pas de SSLv2/3, TLS 1.0/1.1 ; ne pas réactiver la compression (CRIME) ni la renégociation côté serveur.
4. **Suites** : conserver les valeurs par défaut ; si nécessaire, n'autoriser que des suites **AEAD** à **confidentialité persistante** (ECDHE + AES-GCM/ChaCha20).
5. **Clés privées** : droits stricts, hors dépôt, rotation, mots de passe via mécanisme sécurisé ; ne pas les envoyer par e-mail/chat ; stockage matériel (HSM) pour des usages critiques.
6. **Certificats autosignés** : acceptables **uniquement** si chaque client est **configuré** pour le connaître (`cafile=` ou épinglage), jamais par désactivation de la vérification ; autorités internes : certificats de **courte durée**, procédure de **révocation**.
7. **Déni de service** : handshake dans le thread/la tâche de la connexion avec **délais** ([`SSLContext.wrap_socket(…)`](#sslcontextwrap_socketsock-server_sidefalse-do_handshake_on_connecttrue-suppress_ragged_eofstrue-server_hostnamenone-sessionnone)) ; plafonner les connexions ; limiter le renouvellement/renégociation.
8. **Troncature** : `suppress_ragged_eofs=False` + `unwrap()` quand la **fin du flux** doit être authentique ; messages avec longueur/signature.
9. **`SSLKEYLOGFILE` / `keylog_filename`** : écrit les **secrets de session** (déchiffrement par Wireshark) : réservé au **débogage local** ; vérifier que la variable d'environnement n'est pas définie en production (`create_default_context()` la lit).
10. **Épinglage** : utile pour des clients maîtrisés ; prévoir la rotation (sinon coupure de service) ; ne pas épingler un certificat feuille de CA publique sans plan de secours.
11. **Révocation** : non vérifiée par défaut ; un certificat compromis reste accepté jusqu'à expiration ; durées de vie courtes (Let's Encrypt : 90 jours).
12. **Proxys d'inspection** (entreprise) : ils rompent la chaîne de confiance de bout en bout ; la CA du proxy doit être explicitement installée ; ne **pas** désactiver la vérification pour « faire passer » le proxy.
13. **STARTTLS** : vulnérable au **retrait** (*downgrade*) si l'on accepte la poursuite en clair après échec : **exiger** TLS et échouer sinon ; préférer TLS implicite (ports SMTPS/IMAPS) quand possible.
14. **Mémoire/journaux** : ne pas journaliser certificats privés, clés, jetons ; limiter les messages d'erreur détaillés vers l'extérieur.
15. **Canaux dérivés** : l'indicateur **SNI** révèle le nom visité (ECH n'est pas supporté par `ssl` standard *(à vérifier)*).
16. **Mises à jour** : OpenSSL et Python **à jour** (correctifs de sécurité fréquents) ; surveiller `ssl.OPENSSL_VERSION`.
17. **Bibliothèques tierces** : vérifier qu'elles utilisent la vérification par défaut (`verify=True`) ; rechercher les options `verify=False` dans le code reçu (revue de code).

### Performance

- **Réutiliser** le `SSLContext` (la création charge le magasin de CA : plusieurs ms) et les **connexions** (keep-alive, pools) : le handshake complet coûte 1–2 RTT (TLS 1.3 : 1 RTT) + CPU.
- **Reprise de session** (`session=`) et tickets : handshake abrégé.
- **TLS 1.3** : moins d'allers-retours ; suites modernes.
- **Algorithmes** : ECDSA (P-256) / ECDHE plus rapides que RSA-2048 côté serveur ; AES-GCM accéléré par le matériel (AES-NI), ChaCha20-Poly1305 meilleur sans accélération (mobiles).
- **Débit** : lire/écrire par gros blocs (16 Ko = taille d'un enregistrement TLS) ; `sendfile` **n'est pas zéro-copie** avec TLS (repli par blocs) sauf *kTLS* du noyau.
- **Terminaison TLS** par un **proxy inverse** (nginx, HAProxy, Caddy) : décharge CPU, certificats centralisés, ALPN/HTTP2.
- `asyncio` + TLS : `loop.start_tls`, `ssl=` sur `open_connection`/`start_server` (module [`asyncio`](#module-asyncio--programmation-asynchrone)).
- **Mesure** : `openssl s_time`, `curl -w`, `time.perf_counter`.

### Alternatives

| Besoin | Outil |
|---|---|
| Terminaison TLS devant votre appli | nginx, HAProxy, Caddy, Traefik, `stunnel` |
| Analyse/génération de certificats | `cryptography` (volet « Cryptographie et sécurité » (à venir)), `pyOpenSSL` |
| CA de développement | `mkcert`, `trustme`, `step-ca`, `easy-rsa` |
| Magasin de confiance de l'OS | `truststore` |
| Bundle Mozilla | `certifi` |
| Obtention automatique de certificats | `certbot`, `acme.sh`, `lego`, `acme` (bibliothèque) |
| Canal chiffré sans PKI | SSH (`paramiko`), WireGuard, Noise (`noiseprotocol`) |
| HTTP chiffré haut niveau | `requests`, `httpx`, `aiohttp` (utilisent `ssl`) |
| TLS dans `asyncio` | paramètre `ssl=` des API asyncio |

### Comparaisons

| Critère | `CERT_NONE` | `CERT_OPTIONAL` | `CERT_REQUIRED` |
|---|---|---|---|
| Chaîne vérifiée | non | si présentée | **oui** |
| Résistance au MITM | **aucune** | partielle | **oui** (avec `check_hostname`) |
| Usage | tests jetables uniquement | rare | **par défaut** |

| Critère | `wrap_socket` | `wrap_bio` |
|---|---|---|
| Transport | socket réel | tampons mémoire (transport libre) |
| Complexité | faible | élevée |
| Usage | clients/serveurs classiques | `asyncio`, E/S personnalisées, tests |

| Critère | `ssl` | `pyOpenSSL` | `cryptography` |
|---|---|---|---|
| Rôle | TLS sur sockets | API OpenSSL plus complète (historique) | primitives cryptographiques/X.509 |
| Dans la stdlib | Oui | Non | Non |
| Création de certificats | non | oui | **oui** |

### Références officielles

**Références** : https://docs.python.org/3/library/ssl.html · https://docs.python.org/3/library/ssl.html#security-considerations · https://cryptography.io/ · https://www.openssl.org/docs/ · https://datatracker.ietf.org/doc/html/rfc8446 (TLS 1.3) · RFC 5280 (X.509) · RFC 6125 (vérification de l'identité de service) · RFC 8996 (obsolescence de TLS 1.0/1.1) · https://wiki.mozilla.org/Security/Server_Side_TLS

---

# Entrées/sorties concurrentes, programmation asynchrone et signaux

Cette catégorie prolonge la programmation réseau : multiplexage d'E/S (`selectors`), boucle d'événements et coroutines (`asyncio`), puis gestion des signaux (`signal`). Elle suppose les notions de `socket` acquises.

## Module `selectors` : multiplexage d'E/S

### Présentation

`selectors` fournit un **multiplexage d'E/S de haut niveau** : attendre, **avec un seul thread**, que plusieurs descripteurs (sockets, tubes) soient **prêts en lecture ou écriture**. Il choisit automatiquement le **meilleur mécanisme du système** (`epoll` sous Linux, `kqueue` sous macOS/BSD, `poll`, `select`) derrière une API unique. C'est le socle de `asyncio` et des serveurs à très nombreuses connexions.

```mermaid
flowchart LR
    R[register socket A,B,C…] --> S{selector.select timeout}
    S -->|prêts : A lecture, C écriture| H[Traiter A puis C, sans bloquer]
    H --> S
    S -->|délai écoulé| T[Tâches périodiques / délais d'inactivité]
    T --> S
```

Le modèle : **boucle d'événements** (*event loop*) : on enregistre des intérêts, on attend, on traite les événements prêts par des opérations **non bloquantes**, on recommence.

### Objectif

Construire des **serveurs/clients non bloquants** multi-connexions ; comprendre la **boucle d'événements**, la **contre-pression**, les **délais**, et les limites par plateforme ; savoir **quand préférer `asyncio`**.

### Installation

Aucune (stdlib). Module bas niveau associé : `select` (`select.select`, `poll`, `epoll`, `kqueue`).

### Importation

```python
import selectors
import select            # niveau inférieur (optionnel)
import socket
```

### Architecture et fonctionnement

#### Choix du sélecteur (`DefaultSelector`)

| Plateforme | Implémentation retenue (par ordre de préférence) |
|---|---|
| macOS / BSD | `KqueueSelector` |
| Linux | `EpollSelector` |
| Solaris | `DevpollSelector` |
| Autres Unix | `PollSelector` |
| Windows | `SelectSelector` (`select()` : **uniquement des sockets**) |

Classes disponibles : `BaseSelector` (abstraite), `SelectSelector`, `PollSelector`, `EpollSelector`, `DevpollSelector`, `KqueueSelector` (selon la plateforme : tester avec `hasattr(selectors, "EpollSelector")`).

#### Complexité et limites

| Mécanisme | Coût par appel | Limite de descripteurs |
|---|---|---|
| `select` | O(n) | Linux `FD_SETSIZE` = **1024** (numéro de descripteur ≥ 1024 → `ValueError`) ; Windows 64 par défaut dans l'API C, **512** dans CPython |
| `poll` | O(n) | pas de limite fixe |
| `epoll` / `kqueue` | **O(prêts)** | élevée (limitée par `ulimit -n` / mémoire) |

#### Sémantique : déclenchement **par niveau**

`selectors` signale « prêt » **tant que la condition persiste** (*level-triggered*) : si un socket est lisible et que vous ne **consommez pas** les données, l'événement se **répète** à chaque `select()`. Conséquence : une lecture par événement suffit ; ne pas oublier de lire (sinon boucle active à 100 % CPU).

- **`EVENT_READ`** : données à lire, **ou** connexion à `accept`, **ou** fin de flux (`recv` → `b""`), **ou** erreur.
- **`EVENT_WRITE`** : de la place dans le tampon d'envoi (presque **toujours vrai** → ne s'inscrire en écriture **que s'il y a des données à envoyer**).
- Erreurs/déconnexions (`EPOLLERR`/`EPOLLHUP`) sont rapportées comme lecture **et/ou** écriture : la tentative d'E/S révèle l'erreur.

#### Fichiers ordinaires : non supportés

Les **fichiers réguliers** sont « toujours prêts » : `epoll` les **refuse** (`PermissionError: [Errno 1] Operation not permitted`) ; Windows `select` n'accepte **que des sockets** (`OSError: [WinError 10038]`). Pour des fichiers/tubes : threads, `asyncio` (Proactor sous Windows), ou bibliothèques dédiées.

#### Exceptions

| Exception | Cas |
|---|---|
| `KeyError` | `register` d'un objet **déjà enregistré** ; `unregister`/`modify`/`get_key` d'un objet **inconnu** |
| `ValueError` | masque d'événements invalide (`0`, bits inconnus) ; objet de fichier invalide / descripteur négatif / hors limite (`select`) |
| `OSError` / `PermissionError` | descripteur fermé (`EBADF`), fichier non supporté par `epoll` |
| `RuntimeError` | utilisation d'un sélecteur **fermé** |

### API complète et inventaire

| API | Signature | Rôle |
|---|---|---|
| `selectors.EVENT_READ` / `EVENT_WRITE` | constantes (1 / 2) | Masques d'événements (combinables avec `|`) |
| `selectors.DefaultSelector` | classe | Meilleur sélecteur disponible |
| `selectors.SelectSelector`, `PollSelector`, `EpollSelector`, `DevpollSelector`, `KqueueSelector` | classes | Implémentations |
| `selectors.BaseSelector` | classe abstraite | Interface commune |
| `selectors.SelectorKey` | tuple nommé | `fileobj`, `fd`, `events`, `data` |
| `selector.register(fileobj, events, data=None)` | → `SelectorKey` | Enregistre un intérêt |
| `selector.unregister(fileobj)` | → `SelectorKey` | Retire |
| `selector.modify(fileobj, events, data=None)` | → `SelectorKey` | Change événements et/ou données |
| `selector.select(timeout=None)` | → `list[(SelectorKey, events)]` | Attend les événements |
| `selector.get_key(fileobj)` | → `SelectorKey` | Clé d'un objet enregistré |
| `selector.get_map()` | → mapping `fileobj → SelectorKey` | Tous les enregistrements |
| `selector.close()` | | Libère le sélecteur (gestionnaire de contexte supporté) |
| `selector.fileno()` | | Descripteur du sélecteur (`epoll`/`kqueue`/`devpoll`) *(selon implémentation)* |

Module `select` (niveau inférieur) : `select.select(rlist, wlist, xlist[, timeout])`, `select.poll()` (`register`, `modify`, `unregister`, `poll(timeout_ms)` ; constantes `POLLIN`, `POLLOUT`, `POLLERR`, `POLLHUP`, `POLLNVAL`, `POLLPRI`), `select.epoll()` (`register`, `modify`, `unregister`, `poll`, `close`, `fileno`, `fromfd` ; `EPOLLIN`, `EPOLLOUT`, `EPOLLERR`, `EPOLLHUP`, `EPOLLET` (**déclenchement sur front**), `EPOLLONESHOT`, `EPOLLEXCLUSIVE`), `select.kqueue`/`select.kevent` (BSD/macOS), `select.devpoll`.

### Explication individuelle de chaque API

#### `selectors.DefaultSelector()`

Crée le sélecteur optimal. Utilisable en **gestionnaire de contexte** (`close()` à la sortie).

```python
import selectors
with selectors.DefaultSelector() as selector:
    print(type(selector).__name__)            # EpollSelector (Linux), KqueueSelector (macOS), SelectSelector (Windows)
```

#### `EVENT_READ`, `EVENT_WRITE`

Masques de bits : `selectors.EVENT_READ | selectors.EVENT_WRITE`. Tester un événement : `if mask & selectors.EVENT_READ:`. Valeur `0` invalide.

#### `selector.register(fileobj, events, data=None)`

- `fileobj` : objet avec `fileno()` (socket, `subprocess` pipe Linux…) **ou** entier (descripteur).
- `events` : masque non nul.
- `data` : **n'importe quel objet** de votre choix (état de connexion, fonction de rappel, étiquette) retrouvé dans `key.data`.
- Retour : `SelectorKey(fileobj, fd, events, data)`.
- `KeyError` si déjà enregistré ; `ValueError` si invalide.

```python
import selectors, socket

selector = selectors.DefaultSelector()
server = socket.create_server(("127.0.0.1", 0))
server.setblocking(False)                                   # OBLIGATOIRE pour des sockets multiplexés
key = selector.register(server, selectors.EVENT_READ, data="écoute")
print(key.fileobj is server, key.fd == server.fileno(), key.events, key.data)
```

#### `selector.select(timeout=None)`

- `timeout=None` : **bloque** jusqu'à un événement ; `0` : **sondage immédiat** ; `> 0` : délai en secondes.
- Retourne une **liste** de `(key, mask)` — **vide** si le délai expire (ou si un signal interrompt l'attente, puis reprise automatique depuis 3.5 sauf si le gestionnaire lève une exception).
- `key.data` : vos données ; `mask` : `EVENT_READ`, `EVENT_WRITE` ou les deux.

```python
for key, mask in selector.select(timeout=1.0):
    if mask & selectors.EVENT_READ:
        ...                                                  # lecture non bloquante
    if mask & selectors.EVENT_WRITE:
        ...                                                  # écriture non bloquante
```

#### `selector.modify(fileobj, events, data=None)`

Change les événements surveillés **et/ou** `data` (plus efficace qu'un `unregister` + `register` lorsque seuls les événements changent). `KeyError` si non enregistré.

```python
selector.modify(sock, selectors.EVENT_READ | selectors.EVENT_WRITE, data=state)    # on a des données à envoyer
selector.modify(sock, selectors.EVENT_READ, data=state)                             # tampon vidé : on cesse de surveiller l'écriture
```

#### `selector.unregister(fileobj)`

Retire l'objet (**avant** de le fermer : sinon, selon le mécanisme, des entrées périmées restent dans les structures internes). `KeyError` si absent.

```python
def close_connection(selector: selectors.BaseSelector, sock: socket.socket) -> None:
    try:
        selector.unregister(sock)
    except (KeyError, ValueError):
        pass
    sock.close()
```

#### `selector.get_key(fileobj)`, `selector.get_map()`, `selector.close()`

```python
key = selector.get_key(sock)                      # KeyError si inconnu
print(len(selector.get_map()), "descripteurs surveillés")
for registered in list(selector.get_map().values()):      # list(...) : le mapping change quand on désenregistre
    registered.fileobj.close()
selector.close()                                          # ensuite : toute utilisation → RuntimeError
```

#### `SelectorKey`

Tuple nommé **immuable** : `fileobj` (objet **tel qu'enregistré**), `fd` (entier), `events`, `data`. `modify` retourne une **nouvelle** clé.

#### Patron « rappels » (le plus lisible)

On place dans `data` la **fonction** à appeler :

```python
"""selectors_callbacks.py — écho multi-clients avec le patron « rappels »."""
from __future__ import annotations

import selectors
import socket

selector = selectors.DefaultSelector()


def accept(server: socket.socket, mask: int) -> None:
    while True:                                             # vider la file d'attente d'acceptation
        try:
            connection, address = server.accept()
        except BlockingIOError:
            return
        connection.setblocking(False)
        selector.register(connection, selectors.EVENT_READ, read)
        print("connexion de", address)


def read(connection: socket.socket, mask: int) -> None:
    try:
        data = connection.recv(4096)
    except BlockingIOError:
        return
    except OSError:
        data = b""
    if not data:                                            # fin de flux ou erreur
        selector.unregister(connection)
        connection.close()
        return
    try:
        connection.send(data)                               # envoi « optimiste » (ce programme ne gère pas les envois partiels : voir 8.1)
    except (BlockingIOError, OSError):
        pass


def main(host: str = "127.0.0.1", port: int = 5000) -> None:
    server = socket.create_server((host, port), backlog=256)
    server.setblocking(False)
    selector.register(server, selectors.EVENT_READ, accept)
    print("écoute sur", server.getsockname())
    try:
        while True:
            for key, mask in selector.select():
                callback = key.data
                callback(key.fileobj, mask)
    except KeyboardInterrupt:
        pass
    finally:
        selector.close()
        server.close()


if __name__ == "__main__":
    main()
```

 Ce simple écho ignore les **envois partiels** (`send` peut n'envoyer qu'une partie) : le serveur complet avec tampon de sortie et contre-pression est en [Serveur d'écho complet : tampon de sortie, envois partiels, contre-pression, délais d'inactivité](#serveur-décho-complet--tampon-de-sortie-envois-partiels-contre-pression-délais-dinactivité).

#### Patron « objet d'état »

`data` contient un **objet par connexion** (tampons, état de protocole, dernière activité) ; la boucle dispatche selon `mask`. C'est le patron du serveur du module [`socket`](#module-socket--programmation-réseau-bas-niveau) ([Serveur multi-clients non bloquant avec `selectors`](#serveur-multi-clients-non-bloquant-avec-selectors)) et de [Serveur d'écho complet : tampon de sortie, envois partiels, contre-pression, délais d'inactivité](#serveur-décho-complet--tampon-de-sortie-envois-partiels-contre-pression-délais-dinactivité) ci-dessous.

#### Le module `select` (niveau inférieur)

```python
import select, socket

a, b = socket.socketpair()
b.sendall(b"x")
readable, writable, errors = select.select([a], [a], [], 1.0)       # (listes d'objets prêts)
print(a in readable, a in writable)

if hasattr(select, "epoll"):                                         # Linux
    ep = select.epoll()
    ep.register(a.fileno(), select.EPOLLIN)
    print(ep.poll(timeout=0.5))                                       # [(fd, événements)]
    ep.close()

if hasattr(select, "poll"):                                          # Unix
    p = select.poll()
    p.register(a.fileno(), select.POLLIN)
    print(p.poll(500))                                                # timeout en MILLISECONDES
```

`selectors` est préférable : API homogène, même code sur toutes les plateformes. `epoll` **par front** (`EPOLLET`) exige de lire **jusqu'à `BlockingIOError`** à chaque notification (non exposé par `selectors`).

### Exemples pratiques

#### Serveur d'écho complet : tampon de sortie, envois partiels, contre-pression, délais d'inactivité

```python
"""selector_server.py — serveur multi-clients non bloquant, un seul thread."""
from __future__ import annotations

import selectors
import socket
import time
from dataclasses import dataclass, field

MAX_OUTBOUND = 1 << 20          # 1 Mio en attente d'envoi par client
IDLE_TIMEOUT = 30.0             # secondes d'inactivité avant déconnexion
RECV_SIZE = 65536


@dataclass
class Client:
    sock: socket.socket
    address: tuple
    outbound: bytearray = field(default_factory=bytearray)
    last_activity: float = field(default_factory=time.monotonic)


def wanted(client: Client) -> int:
    if not client.outbound:
        return selectors.EVENT_READ
    if len(client.outbound) >= MAX_OUTBOUND:
        return selectors.EVENT_WRITE                            # contre-pression : on cesse de lire
    return selectors.EVENT_READ | selectors.EVENT_WRITE


def serve(host: str = "127.0.0.1", port: int = 5000) -> None:
    selector = selectors.DefaultSelector()
    server = socket.create_server((host, port), backlog=256)
    server.setblocking(False)
    selector.register(server, selectors.EVENT_READ, data=None)
    last_sweep = time.monotonic()

    def drop(client: Client) -> None:
        try:
            selector.unregister(client.sock)
        except (KeyError, ValueError):
            pass
        client.sock.close()

    try:
        while True:
            for key, mask in selector.select(timeout=1.0):
                if key.data is None:                            # socket d'écoute
                    while True:
                        try:
                            conn, address = server.accept()
                        except BlockingIOError:
                            break
                        conn.setblocking(False)
                        selector.register(conn, selectors.EVENT_READ, data=Client(conn, address))
                    continue
                client: Client = key.data
                try:
                    if mask & selectors.EVENT_READ:
                        data = client.sock.recv(RECV_SIZE)
                        if not data:
                            drop(client)
                            continue
                        client.last_activity = time.monotonic()
                        client.outbound += data                 # écho : on remet en file
                    if (mask & selectors.EVENT_WRITE or client.outbound) and client.outbound:
                        sent = client.sock.send(client.outbound)    # envoi « optimiste » ; partiel possible
                        del client.outbound[:sent]
                except BlockingIOError:
                    pass
                except OSError:
                    drop(client)
                    continue
                selector.modify(client.sock, wanted(client), client)

            now = time.monotonic()
            if now - last_sweep >= 1.0:                          # balayage des clients inactifs
                last_sweep = now
                for registered in list(selector.get_map().values()):
                    client = registered.data
                    if client is not None and now - client.last_activity > IDLE_TIMEOUT:
                        drop(client)
    except KeyboardInterrupt:
        pass
    finally:
        for registered in list(selector.get_map().values()):
            registered.fileobj.close()
        selector.close()


if __name__ == "__main__":
    serve()
```

Points clés : **accepter en boucle** jusqu'à `BlockingIOError` ; **ne jamais** s'abonner en écriture sans données ; **tampon de sortie borné** ; balayage périodique des **inactifs** ; fermeture ordonnée.

#### Une mini-boucle d'événements avec **minuteries**

```python
"""miniloop.py — boucle d'événements : sélecteur + minuteries (call_later)."""
from __future__ import annotations

import heapq
import itertools
import selectors
import socket
import time


class MiniLoop:
    def __init__(self) -> None:
        self.selector = selectors.DefaultSelector()
        self._timers: list[tuple[float, int, object, tuple]] = []     # tas : (échéance, ordre, rappel, arguments)
        self._order = itertools.count()
        self._running = False

    def register(self, fileobj, events: int, callback) -> None:
        self.selector.register(fileobj, events, callback)

    def unregister(self, fileobj) -> None:
        self.selector.unregister(fileobj)

    def call_later(self, delay: float, callback, *args) -> None:
        heapq.heappush(self._timers, (time.monotonic() + delay, next(self._order), callback, args))

    def stop(self) -> None:
        self._running = False

    def run(self) -> None:
        self._running = True
        while self._running:
            timeout = None
            if self._timers:
                timeout = max(0.0, self._timers[0][0] - time.monotonic())     # attendre au plus jusqu'à la prochaine minuterie
            elif not self.selector.get_map():
                break                                                          # rien à attendre
            for key, mask in self.selector.select(timeout):
                try:
                    key.data(key.fileobj, mask)
                except Exception as exc:                                       # une erreur de rappel ne doit pas tuer la boucle
                    print("erreur dans un rappel :", exc)
            now = time.monotonic()
            while self._timers and self._timers[0][0] <= now:
                _, _, callback, args = heapq.heappop(self._timers)
                try:
                    callback(*args)
                except Exception as exc:
                    print("erreur dans une minuterie :", exc)


if __name__ == "__main__":
    left, right = socket.socketpair()
    loop = MiniLoop()

    def on_readable(sock: socket.socket, mask: int) -> None:
        print("reçu :", sock.recv(100))
        loop.stop()

    loop.register(left, selectors.EVENT_READ, on_readable)
    loop.call_later(0.5, right.sendall, "réveil".encode("utf-8"))
    loop.call_later(0.2, print, "minuterie à 0,2 s")
    loop.run()
    left.close()
    right.close()
```

C'est, en miniature, **ce que fait `asyncio`** : sélecteur + file de minuteries + rappels (module [`asyncio`](#module-asyncio--programmation-asynchrone)).

#### Réveiller la boucle depuis un autre thread (tube auto-référent)

```python
import selectors, socket, threading

selector = selectors.DefaultSelector()
wake_receiver, wake_sender = socket.socketpair()
wake_receiver.setblocking(False)
selector.register(wake_receiver, selectors.EVENT_READ, "réveil")


def worker() -> None:
    wake_sender.send(b"x")                    # n'importe quel thread peut « réveiller » select()


threading.Timer(0.5, worker).start()
for key, mask in selector.select(timeout=5):
    if key.data == "réveil":
        wake_receiver.recv(1024)              # vider
        print("réveillé par un autre thread")
```

Utile pour **arrêter** proprement la boucle, ou lui transmettre du travail depuis des threads (`asyncio.call_soon_threadsafe` fait cela).

#### Lire stdout et stderr d'un sous-processus **sans blocage** (Unix)

```python
import os
import selectors
import subprocess
import sys


def run_streaming(command: list[str]) -> int:
    if os.name != "posix":
        raise NotImplementedError("select() sur des tubes : Unix seulement (Windows : threads ou asyncio)")
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as process, selectors.DefaultSelector() as selector:
        selector.register(process.stdout, selectors.EVENT_READ, "stdout")
        selector.register(process.stderr, selectors.EVENT_READ, "stderr")
        open_streams = 2
        while open_streams:
            for key, _ in selector.select():
                chunk = os.read(key.fd, 4096)                         # os.read : pas de tampon Python
                if chunk:
                    target = sys.stdout if key.data == "stdout" else sys.stderr
                    target.write(chunk.decode("utf-8", errors="replace"))
                    target.flush()
                else:
                    selector.unregister(key.fileobj)
                    open_streams -= 1
        return process.wait()


if __name__ == "__main__":
    print("code retour :", run_streaming([sys.executable, "-c", "import sys; print('sortie'); print('erreur', file=sys.stderr)"]))
```

Pourquoi : lire séquentiellement `stdout` puis `stderr` peut **bloquer** (interblocage si l'autre tube se remplit). `subprocess.run(capture_output=True)`/`communicate()` (volet « Processus et commandes » (à venir)) font déjà cela de manière portable.

#### Connexion **client** non bloquante avec `selectors`

```python
import errno
import selectors
import socket


def connect_with_selector(host: str, port: int, timeout: float = 5.0) -> socket.socket:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setblocking(False)
    code = sock.connect_ex((host, port))
    if code not in (0, errno.EINPROGRESS, errno.EWOULDBLOCK):
        sock.close()
        raise OSError(code, "échec immédiat de connect")
    with selectors.DefaultSelector() as selector:
        selector.register(sock, selectors.EVENT_WRITE)
        if not selector.select(timeout):
            sock.close()
            raise TimeoutError("connexion : délai dépassé")
    error = sock.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR)           # 0 = succès
    if error:
        sock.close()
        raise OSError(error, "échec de connexion")
    sock.setblocking(True)
    return sock
```

(Windows : un échec de connexion peut apparaître comme « exception » plutôt que « écriture » avec `select` ; voir [Connexion non bloquante avec délai](#connexion-non-bloquante-avec-délai).)

### Cas d'utilisation réels

Serveurs de discussion/jeux/IoT à nombreuses connexions, proxys/relais TCP, clients parallèles (récupération de nombreuses ressources), agents de supervision, bus de messages internes, supervision de sous-processus, implémentation d'une boucle d'événements spécialisée, tests de protocoles.

### Spécificités Windows

- `DefaultSelector` = `SelectSelector` : **sockets uniquement** (pas de tubes, fichiers, entrée standard) ; **limite de 512** descripteurs par appel (`FD_SETSIZE` dans CPython) ; pas d'`epoll`.
- Pour de nombreuses connexions ou des tubes : **`asyncio`** (`ProactorEventLoop`, IOCP, défaut depuis 3.8) ; `selectors` n'est pas adapté.
- Un échec de connexion non bloquante est signalé dans la liste « exceptions » de `select()` (`SelectSelector` le traduit en événements ; vérifier `SO_ERROR`).
- Les gestionnaires de signaux ne réveillent pas `select()` sous Windows de la même manière : utiliser un **délai** court ou un socket de réveil ([Réveiller la boucle depuis un autre thread (tube auto-référent)](#réveiller-la-boucle-depuis-un-autre-thread-tube-auto-référent)).

### Spécificités Linux

- `epoll` : **O(prêts)**, des dizaines de milliers de connexions ; limites : `ulimit -n` (descripteurs), `fs.file-max`, `net.core.somaxconn`.
- `epoll` **refuse les fichiers réguliers** (`EPERM`).
- Multi-cœurs : un processus par cœur avec `SO_REUSEPORT` (le module [`socket`](#module-socket--programmation-réseau-bas-niveau)) plutôt que des threads partageant une boucle.
- macOS : macOS/BSD : `kqueue` (supporte aussi fichiers/signaux/processus via l'API `select.kqueue` brute).
- `signal.set_wakeup_fd()` (module [`signal`](#module-signal--signaux-unix-et-windows)) permet de réveiller `select()` lors d'un signal.

### Sécurité

1. **Déni de service** : délais d'inactivité (*slowloris*), plafond de **connexions simultanées** et **par IP**, plafond de **mémoire par connexion** (tampons entrants/sortants), contre-pression.
2. **Un rappel qui bloque bloque tout** : jamais d'E/S bloquante, de calcul lourd, de `time.sleep` ni de résolution DNS bloquante (`getaddrinfo`) dans la boucle → threads (`run_in_executor`) ou `asyncio`.
3. **Exceptions dans les rappels** : les intercepter (une exception non gérée interrompt la boucle → déni de service pour tous).
4. **Épuisement de descripteurs** (`EMFILE`) : gérer l'erreur d'`accept` (suspendre l'acceptation un instant) ; fermer systématiquement (`unregister` puis `close`).
5. **Fuites d'état** : retirer **toute** référence à une connexion fermée ; ne pas réutiliser un descripteur recyclé sans mise à jour.
6. **Équité** : limiter le travail par événement (une connexion bavarde ne doit pas affamer les autres).
7. **Validation d'entrée** : mêmes règles que pour tout serveur (longueurs, format) ; ne pas désérialiser de données non fiables avec `pickle`.
8. **TLS** : `ssl` non bloquant avec `selectors` exige de gérer `SSLWantRead/WriteError` et `pending()` ([Lecture/écriture et fermeture : `read`, `write`, `recv`, `send`, `sendall`, `pending`, `unwrap`](#lectureécriture-et-fermeture--read-write-recv-send-sendall-pending-unwrap)–[Mode non bloquant : `do_handshake`, `SSLWantReadError`, `SSLWantWriteError`](#mode-non-bloquant--do_handshake-sslwantreaderror-sslwantwriteerror) du module [`ssl`](#module-ssl--tls-et-connexions-sécurisées)) ; sinon des données restent bloquées dans le tampon TLS.
9. **Journalisation** : ne pas journaliser le contenu sensible ; limiter le volume (déni de service par journaux).

### Performance

- Utiliser `epoll`/`kqueue` (automatique) ; **vider** la file d'acceptation ; lire par blocs de 16–64 Kio ; `recv_into` + `memoryview` pour réduire les allocations.
- **Envoi optimiste** : tenter `send` immédiatement ; ne s'inscrire en écriture que si l'envoi est partiel (réduit les appels `modify`).
- Limiter le nombre d'appels `modify` (un seul par événement traité).
- Ne pas recalculer `time.monotonic()` pour chaque connexion : un seul par tour de boucle.
- Pour utiliser tous les cœurs : plusieurs **processus** (un sélecteur chacun) + `SO_REUSEPORT`.
- Au-delà d'une logique simple : `asyncio` (+ `uvloop` sous Linux/macOS, nettement plus rapide).
- Mesure : `strace -c`, `perf`, `py-spy`, `iperf`, `wrk`.

### Alternatives

| Besoin | Outil |
|---|---|
| E/S asynchrones haut niveau (`async`/`await`) | **`asyncio`** (utilise `selectors`) |
| Boucle plus rapide | `uvloop` (Linux/macOS) |
| Concurrence structurée | `trio`, `anyio` |
| Un thread par connexion (simple) | `threading`, `socketserver.ThreadingMixIn` |
| Frameworks réseau événementiels | `Twisted`, `Tornado` |
| Multi-processus | `multiprocessing`, `concurrent.futures`, `gunicorn`/`uvicorn` |
| Sondage bas niveau | `select`, `poll`, `epoll`, `kqueue` |

### Comparaisons

| Critère | Threads | `selectors` | `asyncio` |
|---|---|---|---|
| Complexité du code | faible | **élevée** (automates d'état) | moyenne (`async/await`) |
| Connexions | ~10³ | 10⁴+ | 10⁴+ |
| Bibliothèque d'écosystème | large | faible | **très large** |
| Bloquer dans un gestionnaire | n'affecte qu'un client | **gèle tout** | **gèle tout** |
| Minuteries/annulation | manuelles | manuelles | **intégrées** |

| `select` | `poll` | `epoll` / `kqueue` |
|---|---|---|
| limite 1024 (Unix) | sans limite fixe | sans limite fixe |
| O(n) | O(n) | **O(prêts)** |
| Windows **seul choix** | Unix | Linux / BSD-macOS |

### Références officielles

**Références** : https://docs.python.org/3/library/selectors.html · https://docs.python.org/3/library/select.html · https://man7.org/linux/man-pages/man7/epoll.7.html · http://www.kegel.com/c10k.html

## Module `asyncio` : programmation asynchrone

> **Note de vérification.** Rédigé à partir de la documentation officielle (https://docs.python.org/3/library/asyncio.html) telle que je la connais, sans relecture en ligne pendant la rédaction ; les exemples n'ont **pas été exécutés**. `asyncio` évolue à **chaque version** (3.11 : `TaskGroup`, `timeout`, `Runner` ; 3.12 : `eager_task_factory`, `loop_factory` ; 3.13 : `Queue.shutdown`, `as_completed` asynchrone ; 3.14 : changements de politiques et de `get_event_loop`) : les ajouts récents sont marqués *(à vérifier)*.

### Présentation

`asyncio` est l'infrastructure de Python pour la **programmation asynchrone** : exécuter **de nombreuses opérations d'attente** (réseau, sous-processus, délais) **de façon concurrente dans un seul thread**, avec les mots-clés **`async`/`await`**. Il fournit une **boucle d'événements**, des **coroutines**, des **tâches**, des **primitives de synchronisation**, des **flux réseau** (*streams*), des **protocoles/transports**, la gestion de **sous-processus** et d'**exécuteurs** (threads/processus).

> `asyncio` est **cohérent avec** `selectors` (module [`selectors`](#module-selectors--multiplexage-des)) : c'est une boucle d'événements prête à l'emploi, avec minuteries, annulation et un énorme écosystème (`aiohttp`, `httpx`, `FastAPI`, `asyncpg`, `aiofiles`…).

Exemple minimal :

```python
import asyncio

async def main() -> None:
    print("début")
    await asyncio.sleep(1)          # cède le contrôle à la boucle pendant 1 s
    print("fin")

asyncio.run(main())
```

### Objectif

- Comprendre le **modèle coopératif** (une boucle, des points `await`).
- Écrire des programmes **concurrents** (milliers de connexions) avec `create_task`, `gather`, `TaskGroup`.
- Maîtriser **délais**, **annulation** et **gestion d'erreurs** (la partie la plus subtile).
- Mélanger proprement **code bloquant** (threads/processus) et asynchrone.
- Éviter les erreurs classiques (bloquer la boucle, tâches oubliées, `CancelledError` avalée).

### Installation

Stdlib (aucune installation). Bibliothèques courantes : `aiohttp`, `httpx`, `aiofiles`, `asyncpg`, `uvloop` (Linux/macOS, boucle plus rapide), `anyio`/`trio` (alternatives de concurrence structurée), `pytest-asyncio` (tests).

### Importation

```python
import asyncio
from contextlib import aclosing, asynccontextmanager       # utilitaires asynchrones
import contextvars
```

### Architecture et fonctionnement

#### Concurrence ≠ parallélisme

| Modèle | Principe | Convient pour | Limite |
|---|---|---|---|
| **`asyncio`** | Un thread, **multitâche coopératif** : une tâche rend la main à `await` | Beaucoup d'**attentes E/S** (réseau, disque lent, délais) | Une opération **bloquante** ou un calcul long **gèle toute la boucle** |
| **Threads** | Plusieurs threads (préemptifs) | E/S bloquantes avec bibliothèques non asynchrones ; GIL limite le calcul | Synchronisation, consommation mémoire |
| **Processus** | Plusieurs interpréteurs | **Calcul** intensif (multi-cœurs) | Sérialisation (`pickle`), mémoire |

`asyncio` n'apporte **aucun parallélisme de calcul** : il fait **attendre efficacement**.

#### La boucle d'événements

```mermaid
flowchart TD
    A[Boucle d'événements] --> B[Exécuter les tâches prêtes jusqu'à leur prochain await]
    B --> C[Calculer le délai jusqu'à la prochaine minuterie]
    C --> D["Attendre les E/S prêtes (selectors : epoll/kqueue/select ; IOCP sous Windows)"]
    D --> E[Réveiller les tâches dont l'attente est terminée]
    E --> B
```

Une **tâche** s'exécute **sans interruption** jusqu'à son prochain `await` qui **suspend** réellement (attente d'un futur non terminé). Pas de `await` = pas de changement de tâche.

#### Vocabulaire

| Terme | Définition |
|---|---|
| **Coroutine** | Résultat de l'appel d'une fonction `async def` ; **n'exécute rien** tant qu'elle n'est pas attendue ou planifiée |
| **Awaitable** | Objet utilisable avec `await` : coroutine, `Task`, `Future`, objets avec `__await__` |
| **Tâche** (`Task`) | Coroutine **planifiée** sur la boucle (s'exécute « en arrière-plan ») |
| **Futur** (`Future`) | Résultat **à venir** d'une opération asynchrone (bas niveau) |
| **Point d'attente** | `await` qui peut suspendre ; seul endroit où l'**annulation** et le **changement de tâche** peuvent survenir |
| **Callback** | Fonction ordinaire planifiée (`call_soon`, `call_later`) |
| **Exécuteur** | Pool de threads/processus pour code bloquant |

#### Cycle de vie d'une tâche

```
pending ──(planifiée)──► running ──await──► suspended ──(événement)──► running ──► done
                                                                          ├─ résultat normal
                                                                          ├─ exception
                                                                          └─ annulée (CancelledError)
```

#### Les trois fautes les plus fréquentes

1. **Bloquer la boucle** : `time.sleep()`, `requests.get()`, lecture de gros fichiers, calcul lourd, `getaddrinfo` synchrone dans une coroutine → **tout** se fige. Remède : `asyncio.sleep`, bibliothèques asynchrones, `asyncio.to_thread`, `ProcessPoolExecutor`.
2. **Oublier `await`** : `asyncio.sleep(1)` sans `await` crée une coroutine jamais exécutée (`RuntimeWarning: coroutine ... was never awaited`).
3. **Tâches « perdues »** : `asyncio.create_task(...)` sans conserver de **référence** → la tâche peut être détruite par le ramasse-miettes en cours d'exécution ; ses exceptions passent inaperçues.

#### `CancelledError`

Depuis 3.8, `asyncio.CancelledError` hérite de **`BaseException`** (pas d'`Exception`) : un `except Exception:` **ne l'attrape pas** (volontairement). Elle matérialise l'**annulation** : elle doit **traverser** le code pour permettre l'arrêt propre ; la **ravaler** est un bug (7.7).

#### Exceptions du module

```
BaseException
└── asyncio.CancelledError
Exception
├── asyncio.InvalidStateError          (futur : résultat déjà défini / non prêt)
├── asyncio.IncompleteReadError        (streams : fin avant n octets ; attributs partial, expected)
├── asyncio.LimitOverrunError          (streams : séparateur introuvable dans la limite)
├── asyncio.QueueEmpty / QueueFull     (files non bloquantes)
├── asyncio.QueueShutDown              (3.13)
├── asyncio.BrokenBarrierError         (3.11)
├── asyncio.SendfileNotAvailableError
└── TimeoutError  (= asyncio.TimeoutError depuis 3.11 ; sous-classe distincte d'Exception avant)
BaseExceptionGroup / ExceptionGroup    (TaskGroup, 3.11 ; à traiter avec `except*`)
```

### API complète et inventaire

> L'inventaire couvre **tout le module** ; la rubrique « [API de base](#explication-individuelle-de-chaque-api--api-de-base) » détaille les éléments marqués **A**, la rubrique « [Synchronisation, files, flux, protocoles et sous-processus](#explication-individuelle-de-chaque-api--synchronisation-files-flux-protocoles-et-sous-processus) » ceux marqués **B**.

#### Exécution et utilitaires

| API | Version | Section |
|---|---|---|
| `asyncio.run(coro, *, debug=None, loop_factory=None)` (`loop_factory` : 3.12) | 3.7 | **A** |
| `asyncio.Runner(*, debug=None, loop_factory=None)` : `run(coro, *, context=None)`, `close()`, `get_loop()` | 3.11 | **A** |
| `asyncio.sleep(delay, result=None)` | | **A** |
| `asyncio.timeout(delay)`, `asyncio.timeout_at(when)`, `asyncio.Timeout` (`reschedule`, `expires`, `expired`) | 3.11 | **A** |
| `asyncio.wait_for(aw, timeout)` | | **A** |
| `asyncio.wait(aws, *, timeout=None, return_when=ALL_COMPLETED)` ; `FIRST_COMPLETED`, `FIRST_EXCEPTION`, `ALL_COMPLETED` | | **A** |
| `asyncio.as_completed(aws, *, timeout=None)` | | **A** |
| `asyncio.gather(*aws, return_exceptions=False)` | | **A** |
| `asyncio.shield(aw)` | | **A** |
| `asyncio.to_thread(func, /, *args, **kwargs)` | 3.9 | **A** |
| `asyncio.run_coroutine_threadsafe(coro, loop)` | | **A** |
| `asyncio.iscoroutine(obj)`, `iscoroutinefunction(func)`, `isfuture(obj)` | | **A** |
| `asyncio.current_task(loop=None)`, `all_tasks(loop=None)` | | **A** |

#### Tâches et futurs

| API | Section |
|---|---|
| `asyncio.create_task(coro, *, name=None, context=None)` | **A** |
| `asyncio.TaskGroup` : `create_task(coro, *, name=None, context=None)` (3.11) | **A** |
| `asyncio.Task` : `cancel(msg=None)`, `cancelled()`, `done()`, `result()`, `exception()`, `add_done_callback`, `remove_done_callback`, `get_name`, `set_name`, `get_coro`, `get_context` (3.12), `cancelling()`, `uncancel()` (3.11), `get_stack`, `print_stack` | **A** |
| `asyncio.Future` : `result`, `set_result`, `exception`, `set_exception`, `done`, `cancelled`, `cancel(msg=None)`, `add_done_callback`, `remove_done_callback`, `get_loop` | **A** |
| `asyncio.ensure_future(obj, *, loop=None)`, `asyncio.wrap_future(future, *, loop=None)` | **A** |
| `asyncio.eager_task_factory`, `asyncio.create_eager_task_factory(custom_task_constructor)` | 3.12 | **A** *(mention)* |

#### Boucle d'événements

| API | Section |
|---|---|
| `asyncio.get_running_loop()`, `get_event_loop()`, `new_event_loop()`, `set_event_loop(loop)` | **A** |
| `loop.run_forever()`, `run_until_complete(future)`, `stop()`, `close()`, `is_running()`, `is_closed()` | **A** |
| `loop.call_soon`, `call_soon_threadsafe`, `call_later`, `call_at`, `time()` | **A** |
| `loop.create_task`, `create_future`, `set_task_factory`, `get_task_factory` | **A** |
| `loop.run_in_executor`, `set_default_executor`, `shutdown_default_executor` (3.9), `shutdown_asyncgens` | **A** |
| `loop.set_exception_handler`, `get_exception_handler`, `default_exception_handler`, `call_exception_handler` | **A** |
| `loop.set_debug`, `get_debug`, `slow_callback_duration` | **A** |
| `loop.add_reader`, `remove_reader`, `add_writer`, `remove_writer`, `sock_recv`, `sock_recv_into`, `sock_sendall`, `sock_connect`, `sock_accept`, `sock_sendfile` | **B** |
| `loop.create_connection`, `create_server`, `create_unix_connection`, `create_unix_server`, `create_datagram_endpoint`, `start_tls`, `connect_accepted_socket`, `sendfile` | **B** |
| `loop.getaddrinfo`, `getnameinfo` | **B** |
| `loop.subprocess_exec`, `subprocess_shell`, `connect_read_pipe`, `connect_write_pipe` | **B** |
| `loop.add_signal_handler`, `remove_signal_handler` (Unix) | **B** |
| Politiques : `asyncio.get_event_loop_policy`, `set_event_loop_policy`, `DefaultEventLoopPolicy`, `WindowsSelectorEventLoopPolicy`, `WindowsProactorEventLoopPolicy` (**dépréciées en 3.14** *(à vérifier)*) | **A** |
| Boucles : `SelectorEventLoop`, `ProactorEventLoop` (Windows) | **A** |

#### Synchronisation, files, flux, protocoles, sous-processus

| Groupe | API | Section |
|---|---|---|
| Synchronisation | `Lock`, `Event`, `Condition`, `Semaphore`, `BoundedSemaphore`, `Barrier` (3.11) | **B** |
| Files | `Queue`, `PriorityQueue`, `LifoQueue` ; `put`, `get`, `put_nowait`, `get_nowait`, `task_done`, `join`, `qsize`, `empty`, `full`, `maxsize`, `shutdown` (3.13) | **B** |
| Streams | `open_connection`, `start_server`, `open_unix_connection`, `start_unix_server`, `StreamReader` (`read`, `readline`, `readexactly`, `readuntil`, `at_eof`), `StreamWriter` (`write`, `writelines`, `drain`, `close`, `wait_closed`, `can_write_eof`, `write_eof`, `get_extra_info`, `is_closing`, `transport`, `start_tls` 3.11), `asyncio.Server` (`close`, `wait_closed`, `serve_forever`, `start_serving`, `is_serving`, `sockets`, `close_clients`/`abort_clients` 3.13) | **B** |
| Protocoles/Transports | `BaseProtocol`, `Protocol`, `BufferedProtocol`, `DatagramProtocol`, `SubprocessProtocol` ; `BaseTransport`, `ReadTransport`, `WriteTransport`, `Transport`, `DatagramTransport`, `SubprocessTransport` | **B** |
| Sous-processus | `create_subprocess_exec`, `create_subprocess_shell`, `asyncio.subprocess.Process` (`wait`, `communicate`, `send_signal`, `terminate`, `kill`, `stdin`, `stdout`, `stderr`, `pid`, `returncode`), `PIPE`, `STDOUT`, `DEVNULL` | **B** |

### Explication individuelle de chaque API — API de base

#### Coroutines, `async`/`await`

- `async def f(): ...` définit une **fonction coroutine** ; `f()` retourne un **objet coroutine** (n'exécute **rien**).
- `await objet_attendable` : suspend la coroutine courante jusqu'au résultat ; **seulement** dans une fonction `async`.
- `asyncio.iscoroutine(obj)` / `asyncio.iscoroutinefunction(func)` (aussi `inspect.iscoroutinefunction`) : tests de type.

```python
import asyncio

async def greet(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"bonjour {name}"

async def main() -> None:
    coroutine = greet("Ada", 0.1)                     # rien n'est exécuté ici
    print(type(coroutine), asyncio.iscoroutine(coroutine))
    print(await coroutine)                            # exécution et attente du résultat

asyncio.run(main())
```

**Séquentiel vs concurrent** (le cœur de l'intérêt) :

```python
import asyncio
import time

async def work(name: str, seconds: float) -> str:
    await asyncio.sleep(seconds)
    return name

async def main() -> None:
    start = time.perf_counter()
    await work("a", 1)
    await work("b", 1)                                # séquentiel : ≈ 2 s
    print(f"séquentiel : {time.perf_counter() - start:.1f} s")

    start = time.perf_counter()
    results = await asyncio.gather(work("a", 1), work("b", 1))      # concurrent : ≈ 1 s
    print(f"concurrent : {time.perf_counter() - start:.1f} s", results)

asyncio.run(main())
```

**Erreurs fréquentes.** `asyncio.sleep(1)` sans `await` (aucune pause + avertissement) ; `await` hors d'une fonction `async` (`SyntaxError`) ; appeler `asyncio.run()` **depuis une coroutine** ou depuis un environnement qui exécute déjà une boucle (**Jupyter/IPython** : utiliser `await` directement ; `RuntimeError: asyncio.run() cannot be called from a running event loop`).

#### `asyncio.run(coro, *, debug=None, loop_factory=None)`

- **Description.** Point d'entrée **standard** : crée une boucle, exécute la coroutine, **annule les tâches restantes**, ferme les générateurs asynchrones et l'exécuteur par défaut, ferme la boucle.
- **Paramètres.** `coro` : coroutine ; `debug` : active le mode débogage ([Mélanger code bloquant et asynchrone](#mélanger-code-bloquant-et-asynchrone)) ; `loop_factory` (3.12) : fabrique de boucle (ex. `asyncio.SelectorEventLoop`, `uvloop.new_event_loop`).
- **Retour.** Le résultat de la coroutine. **Exceptions.** Celles de la coroutine ; `RuntimeError` si une boucle tourne déjà.
- À appeler **une seule fois** par programme (point d'entrée), pas dans des bibliothèques.

```python
import asyncio

async def main() -> int:
    await asyncio.sleep(0.1)
    return 42

print(asyncio.run(main()))                                   # 42
# Windows : forcer la boucle « Selector » si une bibliothèque exige add_reader() (3.12+)
# asyncio.run(main(), loop_factory=asyncio.SelectorEventLoop)
```

#### `asyncio.Runner(*, debug=None, loop_factory=None)` (3.11)

Gestionnaire de contexte pour exécuter **plusieurs** coroutines **sur la même boucle** (état partagé, tests).

```python
import asyncio

async def setup() -> dict:
    return {"ready": True}

async def use(state: dict) -> str:
    await asyncio.sleep(0.01)
    return f"état : {state}"

with asyncio.Runner(debug=False) as runner:
    state = runner.run(setup())                              # run(coro, *, context=None)
    print(runner.run(use(state)))
    print(runner.get_loop().is_running())                    # False entre deux run()
```

#### `asyncio.sleep(delay, result=None)`

Suspend la tâche courante `delay` secondes (flottant) **sans bloquer la boucle** ; retourne `result`. **`await asyncio.sleep(0)`** : cède le contrôle une fois (utile dans une boucle de calcul longue pour laisser les autres tâches avancer).

```python
await asyncio.sleep(0.5)
value = await asyncio.sleep(0.1, result="fait")
for chunk in big_list:
    process(chunk)
    await asyncio.sleep(0)                                   # coopérer
```

 `time.sleep(…)` **bloque toute la boucle** : ne jamais l'utiliser dans une coroutine.

#### Tâches : `asyncio.create_task(coro, *, name=None, context=None)`

- Planifie la coroutine **immédiatement** (elle démarre au prochain passage dans la boucle) et retourne un **`Task`**.
- `name` (3.8) : nom pour le débogage ; `context` (3.11) : `contextvars.Context` ; sinon **copie** du contexte courant.
- La boucle ne garde qu'une **référence faible** : **conservez** la tâche tant qu'elle doit vivre.

```python
import asyncio
import logging

background_tasks: set[asyncio.Task] = set()                  # référence forte

def spawn(coro, *, name: str | None = None) -> asyncio.Task:
    task = asyncio.create_task(coro, name=name)
    background_tasks.add(task)
    task.add_done_callback(background_tasks.discard)         # on libère à la fin
    task.add_done_callback(_log_failure)                     # exceptions jamais silencieuses
    return task

def _log_failure(task: asyncio.Task) -> None:
    if task.cancelled():
        return
    exception = task.exception()                             # « récupère » l'exception (évite l'avertissement)
    if exception is not None:
        logging.error("tâche %r en échec", task.get_name(), exc_info=exception)

async def job(n: int) -> int:
    await asyncio.sleep(0.1)
    if n == 2:
        raise ValueError("échec simulé")
    return n

async def main() -> None:
    tasks = [spawn(job(i), name=f"job-{i}") for i in range(4)]
    await asyncio.wait(tasks)                                # attend la fin de toutes (sans lever)

asyncio.run(main())
```

**Erreurs fréquentes.** Ne pas garder la référence (tâche détruite, `Task was destroyed but it is pending!`) ; jamais attendre ni récupérer l'exception (`Task exception was never retrieved`) ; créer des milliers de tâches sans **limite de concurrence** (sémaphore, [Synchronisation, files, flux, protocoles et sous-processus](#explication-individuelle-de-chaque-api--synchronisation-files-flux-protocoles-et-sous-processus)) ; supposer un ordre d'exécution entre tâches.

#### `asyncio.Task` : méthodes et attributs

| Méthode | Effet / retour |
|---|---|
| `await task` | Attend ; retourne le résultat ou **relève** l'exception de la tâche (ou `CancelledError`) |
| `task.done()` | `True` si terminée (résultat, exception ou annulation) |
| `task.result()` | Résultat ; relève l'exception stockée ; `CancelledError` si annulée ; `InvalidStateError` si non terminée |
| `task.exception()` | L'exception (ou `None`) ; `InvalidStateError` si non terminée ; relève `CancelledError` si annulée |
| `task.cancel(msg=None)` | Demande l'annulation (`CancelledError` injectée au prochain `await`) ; retourne `False` si déjà terminée |
| `task.cancelled()` | `True` si annulée |
| `task.cancelling()` (3.11) | Nombre de demandes d'annulation en attente |
| `task.uncancel()` (3.11) | Décrémente ce compteur (utilisé par `timeout`/`TaskGroup`) |
| `task.add_done_callback(cb, *, context=None)` / `remove_done_callback(cb)` | Rappel `cb(task)` à la fin |
| `task.get_name()` / `set_name(value)` | Nom |
| `task.get_coro()` | Coroutine sous-jacente |
| `task.get_context()` (3.12) | `contextvars.Context` de la tâche |
| `task.get_stack(*, limit=None)` / `print_stack()` | Pile des appels suspendus (débogage) |

```python
import asyncio

async def slow() -> str:
    await asyncio.sleep(10)
    return "fini"

async def main() -> None:
    task = asyncio.create_task(slow(), name="lente")
    await asyncio.sleep(0.1)
    print(task.done(), task.get_name())                      # False lente
    task.cancel("on n'en veut plus")
    try:
        await task
    except asyncio.CancelledError:
        print("annulée :", task.cancelled(), task.done())    # True True
    print(asyncio.current_task() is asyncio.current_task())  # True : tâche courante (ici, celle de main())
    print({t.get_name() for t in asyncio.all_tasks()})       # toutes les tâches non terminées de la boucle

asyncio.run(main())
```

`asyncio.current_task()` / `asyncio.all_tasks()` : tâche courante / ensemble des tâches **non terminées** (appel hors boucle active : `RuntimeError`).

#### Futurs : `asyncio.Future`, `loop.create_future()`, `ensure_future`, `wrap_future`

Un **`Future`** représente un résultat **à venir**, produit par du code de **bas niveau** (rappels, protocoles). Les `Task` en sont une sous-classe.

| Méthode | Effet |
|---|---|
| `await future` | Attend le résultat |
| `set_result(value)` / `set_exception(exc)` | Termine le futur (`InvalidStateError` s'il l'est déjà) |
| `result()` / `exception()` | Lecture (`InvalidStateError` si non terminé) |
| `done()` / `cancelled()` / `cancel(msg=None)` | État / annulation |
| `add_done_callback(cb)` / `remove_done_callback(cb)` | Rappels |
| `get_loop()` | Boucle propriétaire |

```python
import asyncio

async def main() -> None:
    loop = asyncio.get_running_loop()
    future = loop.create_future()                            # préférable à asyncio.Future() directement
    loop.call_later(0.2, future.set_result, "prêt")          # un rappel (autre « producteur ») fournit le résultat
    print(await future)                                      # prêt

asyncio.run(main())
```

- `loop.create_future()` : fabrique un futur lié à la boucle.
- `asyncio.ensure_future(obj)` : transforme une coroutine en `Task` ; renvoie tel quel un `Future`/`Task` (en code récent, préférer `create_task`).
- `asyncio.wrap_future(concurrent_future)` : **adapte** un `concurrent.futures.Future` (threads/processus) en futur `asyncio` attendable.
- `asyncio.isfuture(obj)` : test de type.

#### `asyncio.gather(*aws, return_exceptions=False)`

| Paramètre | Rôle |
|---|---|
| `*aws` | Coroutines/tâches/futurs ; **les coroutines sont transformées en tâches** |
| `return_exceptions` | `False` (défaut) : la **première exception** est relancée immédiatement ; `True` : les exceptions sont **retournées comme résultats** |

- **Retour.** Liste de résultats **dans l'ordre des arguments**.
- Avec `return_exceptions=False`, si un awaitable échoue, **les autres continuent à s'exécuter** en arrière-plan (non annulés). Si `gather` lui-même est **annulé**, tous les enfants sont annulés.
- `gather()` sans argument : retourne `[]`.

```python
import asyncio

async def ok() -> str:
    await asyncio.sleep(0.2)
    return "ok"

async def boom() -> str:
    await asyncio.sleep(0.1)
    raise ValueError("échec")

async def main() -> None:
    results = await asyncio.gather(ok(), boom(), return_exceptions=True)
    print(results)                                           # ['ok', ValueError('échec')]
    for result in results:
        if isinstance(result, BaseException):
            print("erreur :", result)

    try:
        await asyncio.gather(ok(), boom())                   # sans return_exceptions
    except ValueError as exc:
        print("première exception :", exc)                   # ok() continue pourtant en arrière-plan !

asyncio.run(main())
```

**Quand l'utiliser.** Lots d'opérations **indépendantes** dont on veut **tous** les résultats. **Préférer `TaskGroup`** ([`asyncio.TaskGroup` (3.11) — concurrence structurée](#asynciotaskgroup-311--concurrence-structurée)) dès qu'on veut une **annulation propre en cas d'échec**.

#### `asyncio.TaskGroup` (3.11) — concurrence **structurée**

```python
import asyncio

async def ok() -> str:
    await asyncio.sleep(0.2)
    return "ok"

async def boom() -> str:
    await asyncio.sleep(0.1)
    raise ValueError("échec")

async def main() -> None:
    try:
        async with asyncio.TaskGroup() as group:
            first = group.create_task(ok(), name="ok")
            group.create_task(boom(), name="boom")
        # sortie normale : toutes les tâches sont terminées ; résultats : first.result()
    except* ValueError as errors:                            # ExceptionGroup : syntaxe `except*`
        print("erreurs :", [repr(e) for e in errors.exceptions])
        print("la tâche ok a été annulée :", first.cancelled())

asyncio.run(main())
```

Règles :
- À la sortie du `async with`, le groupe **attend** toutes ses tâches.
- Si **une** tâche échoue (exception autre que `CancelledError`), **toutes les autres sont annulées** et une **`ExceptionGroup`** (ou `BaseExceptionGroup`) regroupant les erreurs est levée.
- Si le corps du `async with` lève une exception, les tâches du groupe sont annulées.
- `group.create_task(coro, *, name=None, context=None)` retourne un `Task` ; créer des tâches **après** la fin du groupe → `RuntimeError`.
- Les résultats se lisent via `task.result()` **après** le bloc.

```python
async def fetch_all(urls: list[str]) -> list[str]:
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(fetch(url)) for url in urls]       # fetch : votre coroutine
    return [task.result() for task in tasks]
```

**`except*`** : attrape un **sous-ensemble** d'un groupe d'exceptions (`except* ValueError`, `except* (OSError, TimeoutError)`) ; plusieurs clauses `except*` peuvent s'exécuter ; une exception **non traitée** est relevée dans un groupe restant. Un `except Exception:` classique **n'attrape pas** proprement le contenu d'un groupe (il attrape le groupe entier).

#### Délais : `asyncio.timeout`, `timeout_at`, `wait_for`

```python
import asyncio

async def slow() -> None:
    await asyncio.sleep(5)

async def main() -> None:
    # 1) Gestionnaire de contexte (3.11) : couvre un BLOC entier
    try:
        async with asyncio.timeout(1.0):
            await slow()
            await slow()                                     # le délai (1 s) est TOTAL pour tout le bloc
    except TimeoutError:                                     # alias d'asyncio.TimeoutError depuis 3.11
        print("délai dépassé (timeout)")

    # 2) Échéance absolue (horloge de la boucle)
    loop = asyncio.get_running_loop()
    try:
        async with asyncio.timeout_at(loop.time() + 0.5):
            await slow()
    except TimeoutError:
        print("échéance atteinte")

    # 3) wait_for : un seul awaitable
    try:
        await asyncio.wait_for(slow(), timeout=0.5)
    except TimeoutError:
        print("wait_for : annulé et TimeoutError")

    # 4) Délai ajustable
    async with asyncio.timeout(None) as scope:               # sans limite au départ
        scope.reschedule(loop.time() + 2.0)                  # fixe l'échéance plus tard
        await asyncio.sleep(0.1)
    print(scope.expired(), scope.expires())                  # False, échéance (temps de la boucle)

asyncio.run(main())
```

| API | Description |
|---|---|
| `asyncio.timeout(delay)` | Gestionnaire de contexte asynchrone ; `delay` en secondes ou `None` (pas de limite, ajustable) ; à l'expiration, **annule** le bloc et lève `TimeoutError` |
| `asyncio.timeout_at(when)` | Idem avec une échéance sur `loop.time()` |
| `Timeout.reschedule(when)` | Change l'échéance (`None` supprime) |
| `Timeout.expires()` | Échéance courante ou `None` |
| `Timeout.expired()` | `True` si le délai a **provoqué** l'annulation |
| `asyncio.wait_for(aw, timeout)` | Attend `aw` au plus `timeout` s ; **annule** `aw` puis lève `TimeoutError` ; `timeout=None` : attend sans limite |

 `wait_for` **attend la fin de l'annulation** du sous-travail avant de lever : un sous-travail qui ignore l'annulation retarde d'autant. Les délais ne s'appliquent qu'aux **points `await`** : une boucle de calcul sans `await` n'est **jamais** interrompue.

#### `asyncio.wait`, `asyncio.as_completed`, `asyncio.shield`

##### `asyncio.wait(aws, *, timeout=None, return_when=ALL_COMPLETED)`

- `aws` : ensemble de **tâches/futurs** (passer des **coroutines** est **interdit** depuis 3.11 : `TypeError`).
- `return_when` : `FIRST_COMPLETED`, `FIRST_EXCEPTION`, `ALL_COMPLETED`.
- Retourne `(done, pending)` — **ne lève pas** les exceptions des tâches, **n'annule pas** les `pending` à l'expiration du délai.

```python
import asyncio

async def work(name: str, seconds: float) -> str:
    await asyncio.sleep(seconds)
    return name

async def main() -> None:
    tasks = {asyncio.create_task(work(n, s), name=n) for n, s in (("a", 0.3), ("b", 0.1), ("c", 0.2))}
    done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
    print("première terminée :", [t.result() for t in done])
    for task in pending:
        task.cancel()
    await asyncio.gather(*pending, return_exceptions=True)   # laisser les annulations aboutir

asyncio.run(main())
```

##### `asyncio.as_completed(aws, *, timeout=None)`

Itère les résultats **dans l'ordre d'achèvement**. Les coroutines sont acceptées. (3.13 : peut aussi s'utiliser avec `async for` *(à vérifier)*.)

```python
async def main() -> None:
    for future in asyncio.as_completed([work("a", 0.3), work("b", 0.1), work("c", 0.2)]):
        print(await future)                                  # b, c, a
```

Au délai écoulé, une `TimeoutError` est levée par `await future`.

##### `asyncio.shield(aw)`

Protège `aw` d'une **annulation de l'extérieur** : si la tâche qui attend est annulée, `aw` **continue** ; l'attente, elle, est interrompue.

```python
async def critical() -> str:
    await asyncio.sleep(1)
    return "sauvegardé"

async def main() -> None:
    task = asyncio.create_task(critical())
    try:
        await asyncio.wait_for(asyncio.shield(task), timeout=0.2)
    except TimeoutError:
        print("on cesse d'attendre, mais la tâche continue")
    print(await task)                                         # sauvegardé

asyncio.run(main())
```

 `shield` ne supprime pas la nécessité de **conserver une référence** à la tâche protégée, ni de l'attendre ensuite.

#### **Annulation** : `CancelledError`, `cancel`, `uncancel`

**Règles d'or.**
1. L'annulation est **coopérative** : elle n'a lieu qu'à un point `await`.
2. **`CancelledError` ne doit pas être avalée** : après un nettoyage, **la relancer** (`raise`).
3. Utiliser `try/finally` (ou des gestionnaires de contexte) pour libérer les ressources.
4. Dans un `except CancelledError:`/`finally:`, un `await` peut lui-même être annulé (nouvelle demande) : protéger les nettoyages critiques avec `asyncio.shield` ou `asyncio.timeout`.

```python
import asyncio

async def worker() -> None:
    try:
        while True:
            await asyncio.sleep(1)
    except asyncio.CancelledError:
        print("nettoyage rapide")
        raise                                                # ← TOUJOURS relancer
    finally:
        print("ressources libérées")

async def main() -> None:
    task = asyncio.create_task(worker())
    await asyncio.sleep(0.1)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("tâche annulée :", task.cancelled())

asyncio.run(main())
```

**Anti-modèles à bannir :**

```python
# avale l'annulation : la tâche devient « inarrêtable »
try:
    await something()
except BaseException:
    pass
try:
    await something()
except asyncio.CancelledError:
    pass                          # (sauf si l'on SAIT que c'est le comportement voulu et on le documente)
```

**`cancelling()` / `uncancel()` (3.11).** `task.cancel()` incrémente un compteur ; un code qui **intercepte volontairement** une annulation destinée à une portée interne (comme `asyncio.timeout` ou `TaskGroup`) appelle `uncancel()` pour indiquer qu'il l'a « consommée ». Dans le code applicatif courant, on n'y touche pas : on utilise `timeout`/`TaskGroup`.

**Annuler plusieurs tâches proprement :**

```python
async def cancel_all(tasks: set[asyncio.Task]) -> None:
    for task in tasks:
        task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)     # attend la fin effective des annulations
```

#### Mélanger code **bloquant** et asynchrone

##### `asyncio.to_thread(func, /, *args, **kwargs)` (3.9)

Exécute une fonction **bloquante** dans un **thread** de l'exécuteur par défaut ; retourne son résultat ; propage le contexte (`contextvars`).

```python
import asyncio
import time

def blocking_io() -> str:
    time.sleep(1)                                            # bibliothèque synchrone, lecture de fichier, requests.get…
    return "résultat"

async def main() -> None:
    start = time.perf_counter()
    results = await asyncio.gather(asyncio.to_thread(blocking_io), asyncio.to_thread(blocking_io))
    print(results, f"{time.perf_counter() - start:.1f} s")   # ≈ 1 s : exécution concurrente dans deux threads

asyncio.run(main())
```

**À savoir.** Les threads sont adaptés aux **E/S bloquantes** ; pour du **calcul** Python pur, le **GIL** empêche le gain (sauf extensions C libérant le GIL ou Python « free-threaded »). L'exécuteur par défaut a un nombre limité de threads (`min(32, os.cpu_count() + 4)`).

##### `loop.run_in_executor(executor, func, *args)`

```python
import asyncio
from concurrent.futures import ProcessPoolExecutor

def cpu_heavy(n: int) -> int:
    return sum(i * i for i in range(n))

async def main() -> None:
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:                      # calcul : processus (contourne le GIL)
        results = await asyncio.gather(*(loop.run_in_executor(pool, cpu_heavy, 10_000_000) for _ in range(4)))
    print(results)

if __name__ == "__main__":                                   # indispensable sous Windows/macOS (démarrage par « spawn »)
    asyncio.run(main())
```

`executor=None` : exécuteur par défaut (threads). Les arguments et résultats d'un `ProcessPoolExecutor` doivent être **picklables** (voir `pickle`, module [`pickle`](#module-pickle--sérialisation-dobjets-python)). `loop.set_default_executor(executor)` remplace l'exécuteur par défaut ; `await loop.shutdown_default_executor()` (3.9) le ferme (fait par `asyncio.run`).

##### `asyncio.run_coroutine_threadsafe(coro, loop)` et `loop.call_soon_threadsafe(callback, *args)`

Pour appeler `asyncio` **depuis un autre thread** (la boucle n'est **pas** thread-safe sauf ces deux fonctions).

```python
import asyncio
import threading

async def compute(x: int) -> int:
    await asyncio.sleep(0.1)
    return x * 2

def thread_target(loop: asyncio.AbstractEventLoop) -> None:
    future = asyncio.run_coroutine_threadsafe(compute(21), loop)       # concurrent.futures.Future
    print("thread :", future.result(timeout=5))
    loop.call_soon_threadsafe(print, "message planifié depuis un thread")

async def main() -> None:
    thread = threading.Thread(target=thread_target, args=(asyncio.get_running_loop(),))
    thread.start()
    await asyncio.to_thread(thread.join)                     # attendre le thread SANS bloquer la boucle
    await asyncio.sleep(0.1)

asyncio.run(main())
```

#### La boucle d'événements : accès et méthodes

| API | Rôle |
|---|---|
| `asyncio.get_running_loop()` | Boucle **en cours** (dans une coroutine/callback) ; `RuntimeError` sinon — **à préférer** |
| `asyncio.get_event_loop()` | Boucle « courante » ; comportement **historique et changeant** (avertissements, `RuntimeError` dans les versions récentes) : éviter |
| `asyncio.new_event_loop()` / `set_event_loop(loop)` | Création/installation manuelles (rares ; `asyncio.run` s'en charge) |
| `loop.run_until_complete(future)` / `run_forever()` / `stop()` / `close()` | Pilotage manuel ; `is_running()`, `is_closed()` |
| `loop.call_soon(cb, *args, context=None)` | Planifie `cb` au prochain tour |
| `loop.call_later(delay, cb, *args)` / `call_at(when, cb, *args)` | Planifie avec délai / échéance ; retournent un **`TimerHandle`** (`cancel()`, `when()`, `cancelled()`) |
| `loop.call_soon_threadsafe(cb, *args)` | Depuis un autre thread |
| `loop.time()` | Horloge **monotone** de la boucle (secondes) |
| `loop.create_task(coro)` / `create_future()` | Fabriques |
| `loop.set_exception_handler(handler)` / `get_exception_handler()` / `default_exception_handler(context)` / `call_exception_handler(context)` | Gestion des erreurs non récupérées |
| `loop.set_debug(enabled)` / `get_debug()` | Mode débogage |
| `loop.slow_callback_duration` | Seuil (0,1 s par défaut) de signalement en mode débogage |
| `await loop.shutdown_asyncgens()` | Ferme les générateurs asynchrones en attente |
| `loop.set_task_factory(factory)` / `get_task_factory()` | Personnalise la création de tâches ; `asyncio.eager_task_factory` (3.12) : démarre la coroutine **immédiatement** *(à vérifier)* |

```python
import asyncio
import logging

def exception_handler(loop: asyncio.AbstractEventLoop, context: dict) -> None:
    message = context.get("message")
    exception = context.get("exception")
    logging.error("asyncio : %s", message, exc_info=exception)

async def main() -> None:
    loop = asyncio.get_running_loop()
    loop.set_exception_handler(exception_handler)            # erreurs de rappels/tâches oubliées → journaux

    handle = loop.call_later(1.0, print, "ne sera pas affiché")
    handle.cancel()                                          # annule la minuterie
    loop.call_soon(print, "prochain tour de boucle")
    loop.call_at(loop.time() + 0.1, print, "à t + 0,1 s")
    await asyncio.sleep(0.3)

asyncio.run(main())
```

**Implémentations de boucle.**

| Plateforme | Boucle par défaut | Remarques |
|---|---|---|
| Linux/macOS | `SelectorEventLoop` (`selectors` : epoll/kqueue) | `add_reader`, `add_signal_handler` disponibles ; `uvloop` possible |
| Windows | **`ProactorEventLoop`** (IOCP) depuis 3.8 | pas de `add_reader`/`add_writer`/`add_signal_handler` (`NotImplementedError`) ; sous-processus pris en charge ; certaines bibliothèques exigent la boucle « Selector » |

Choisir la boucle : `asyncio.run(main(), loop_factory=asyncio.SelectorEventLoop)` (3.12). Les **politiques** (`get/set_event_loop_policy`, `WindowsSelectorEventLoopPolicy`…) sont l'ancien mécanisme et sont **dépréciées en 3.14** *(à vérifier)*.

#### Itérateurs et générateurs **asynchrones**, gestionnaires de contexte asynchrones

```python
import asyncio
from contextlib import aclosing, asynccontextmanager

async def ticker(count: int, delay: float):
    """Générateur asynchrone : yield + await."""
    try:
        for index in range(count):
            await asyncio.sleep(delay)
            yield index
    finally:
        print("ticker fermé")                                # nettoyage

@asynccontextmanager
async def connection(name: str):
    print("ouverture", name)
    try:
        yield f"connexion-{name}"
    finally:
        await asyncio.sleep(0)                               # nettoyage asynchrone possible
        print("fermeture", name)

async def main() -> None:
    async for tick in ticker(3, 0.05):                       # `async for` : consomme un itérateur asynchrone
        print("tick", tick)

    values = [tick async for tick in ticker(3, 0.01)]        # compréhension asynchrone
    print(values)

    async with aclosing(ticker(100, 0.01)) as generator:     # garantit aclose() en cas de sortie anticipée
        async for tick in generator:
            if tick == 2:
                break

    async with connection("db") as conn:                     # `async with` : __aenter__/__aexit__
        print("utilise", conn)

    iterator = aiter(ticker(2, 0.01))                         # builtins aiter()/anext() (3.10)
    print(await anext(iterator), await anext(iterator))
    await iterator.aclose()

asyncio.run(main())
```

- **Protocole** : `__aiter__()` + `async def __anext__()` (lève `StopAsyncIteration` à la fin) ; `__aenter__`/`__aexit__` pour `async with`.
- Un générateur asynchrone **interrompu** (`break`) n'est fermé que par le ramasse-miettes/`shutdown_asyncgens` : utiliser **`contextlib.aclosing`** pour un nettoyage déterministe.
- `asyncio.run` appelle `loop.shutdown_asyncgens()` à la fin.

#### `contextvars` et tâches

Chaque `Task` s'exécute dans une **copie** du contexte courant : une valeur définie dans une tâche n'est **pas** visible des autres (idéal pour un **identifiant de requête**, un utilisateur courant, la journalisation).

```python
import asyncio
import contextvars

request_id: contextvars.ContextVar[str] = contextvars.ContextVar("request_id", default="-")

async def handle(number: int) -> None:
    request_id.set(f"req-{number}")                          # visible uniquement dans cette tâche
    await asyncio.sleep(0.01)
    print(request_id.get())

async def main() -> None:
    await asyncio.gather(*(handle(i) for i in range(3)))     # req-0, req-1, req-2 (sans interférence)
    print(request_id.get())                                   # "-" : le contexte de main() n'est pas modifié

asyncio.run(main())
```

`asyncio.to_thread` propage aussi le contexte ; `loop.call_soon(cb, context=ctx)` et `create_task(..., context=ctx)` permettent de choisir un contexte. **N'utilisez pas** de variables globales/`threading.local` pour l'état « par requête ».

#### Mode débogage et avertissements fréquents

Activer : `asyncio.run(main(), debug=True)`, ou `PYTHONASYNCIODEBUG=1 python app.py`, ou `python -X dev app.py`.

En mode débogage : journalise les **callbacks lents** (> `slow_callback_duration`), détecte les appels `loop` depuis un **mauvais thread**, trace l'origine des coroutines jamais attendues, active des vérifications supplémentaires (plus lent).

| Message | Signification | Remède |
|---|---|---|
| `RuntimeWarning: coroutine 'f' was never awaited` | Appel sans `await`/sans planification | Ajouter `await` ou `create_task` |
| `Task was destroyed but it is pending!` | Tâche non référencée détruite/boucle fermée trop tôt | Conserver les références ; attendre ou annuler avant la sortie |
| `Task exception was never retrieved` | Exception d'une tâche jamais lue | `await` la tâche, `add_done_callback`, `TaskGroup` |
| `Executing <Task ...> took 0.5 seconds` | Un callback/une tâche **bloque** la boucle | Déporter dans `to_thread`/processus ; ajouter des `await asyncio.sleep(0)` |
| `RuntimeError: This event loop is already running` / `asyncio.run() cannot be called from a running event loop` | Boucle imbriquée (Jupyter, framework) | `await` directement ; `nest_asyncio` (déconseillé) |
| `RuntimeError: Event loop is closed` | Utilisation après fermeture (Windows souvent à la sortie avec `ProactorEventLoop` et de vieux transports) | Fermer proprement les ressources avant la fin ; mettre à jour les bibliothèques |
| `RuntimeError: no running event loop` | `get_running_loop()` hors boucle ; `create_task` hors contexte asynchrone | Appeler depuis une coroutine ; `asyncio.run` |
| `ExceptionGroup` imprévu | Échec dans un `TaskGroup` | Utiliser `except*` |

**Diagnostiquer un blocage de boucle :** journalisation du mode débogage, `faulthandler.dump_traceback_later`, `py-spy dump`, `asyncio.all_tasks()` + `task.print_stack()` ; (3.14 : outils de ligne de commande `python -m asyncio ps PID` / `pstree` *(à vérifier)*).

### Explication individuelle de chaque API — Synchronisation, files, flux, protocoles et sous-processus

> **Note de vérification.** Rédigé à partir de la documentation officielle (https://docs.python.org/3/library/asyncio.html) telle que je la connais, sans relecture en ligne ; les exemples n'ont **pas été exécutés** (relus seulement) — **testez-les**. Cette partie suppose acquise la première moitié du module (coroutines, tâches, `gather`/`TaskGroup`, délais, annulation). Points incertains marqués *(à vérifier)*.

> **Cadre d'usage.** Le vérificateur de ports et les relais TCP de cette partie ne doivent servir que sur **vos propres réseaux** ou avec **autorisation écrite**.

---

> Rappel : **les primitives `asyncio` ne sont pas thread-safe** et ne se mélangent pas avec `threading.Lock` : elles ne servent qu'entre **tâches d'une même boucle**. Depuis 3.10, elles ne sont plus liées à une boucle à la création mais à la **première utilisation**.

#### Primitives de synchronisation

##### `asyncio.Lock()`

Exclusion mutuelle **entre tâches**. Méthodes : `await acquire()`, `release()`, `locked()` ; utilisation recommandée : **`async with lock:`**. Les attentes sont servies **dans l'ordre** (FIFO). `release()` sur un verrou non acquis → `RuntimeError`.

Un verrou n'est nécessaire que si l'**état partagé est modifié autour d'un `await`** (sans `await`, la section est déjà atomique vis-à-vis des autres tâches) :

```python
import asyncio

counter = 0
lock = asyncio.Lock()

async def increment() -> None:
    global counter
    async with lock:                       # sans verrou : lecture, await, écriture → mises à jour perdues
        current = counter
        await asyncio.sleep(0)             # point de commutation
        counter = current + 1

async def main() -> None:
    await asyncio.gather(*(increment() for _ in range(1000)))
    print(counter)                         # 1000

asyncio.run(main())
```

##### `asyncio.Event()`

Drapeau booléen attendable. `set()`, `clear()`, `is_set()`, `await wait()` (retourne `True`).

```python
async def main() -> None:
    ready = asyncio.Event()

    async def waiter(name: str) -> None:
        await ready.wait()
        print(name, "démarre")

    tasks = [asyncio.create_task(waiter(f"t{i}")) for i in range(3)]
    await asyncio.sleep(0.1)
    ready.set()                            # réveille TOUTES les tâches en attente
    await asyncio.gather(*tasks)
```

Usage typique : **signal d'arrêt** (`stop = asyncio.Event()` ; `await stop.wait()`), « prêt à servir ».

##### `asyncio.Condition(lock=None)`

Attente d'une **condition** sur un état partagé. Méthodes : `acquire`/`release`/`async with`, `await wait()` (relâche le verrou, attend `notify`, le reprend), **`await wait_for(predicate)`**, `notify(n=1)`, `notify_all()`, `locked()`. `wait`/`notify` sans détenir le verrou → `RuntimeError`.

```python
async def main() -> None:
    items: list[int] = []
    condition = asyncio.Condition()

    async def consumer() -> None:
        async with condition:
            await condition.wait_for(lambda: len(items) >= 3)     # sort quand le prédicat est vrai
            print("consommation de", items)

    async def producer() -> None:
        for number in range(3):
            await asyncio.sleep(0.05)
            async with condition:
                items.append(number)
                condition.notify_all()

    await asyncio.gather(consumer(), producer())
```

##### `asyncio.Semaphore(value=1)` et `asyncio.BoundedSemaphore(value=1)`

Limite le nombre d'**opérations simultanées** (connexions, requêtes). `async with semaphore:`, `await acquire()`, `release()`, `locked()`. `value < 0` → `ValueError`. **`BoundedSemaphore`** lève `ValueError` si on relâche **plus** qu'on a acquis (détecte les bugs).

```python
import asyncio

async def main() -> None:
    semaphore = asyncio.Semaphore(5)                   # au plus 5 opérations en parallèle
    in_flight = peak = 0

    async def request(i: int) -> int:
        nonlocal in_flight, peak
        async with semaphore:
            in_flight += 1
            peak = max(peak, in_flight)
            await asyncio.sleep(0.05)                  # E/S simulée
            in_flight -= 1
            return i

    results = await asyncio.gather(*(request(i) for i in range(50)))
    print(len(results), "requêtes ; concurrence maximale :", peak)       # 50 ; 5

asyncio.run(main())
```

**C'est l'outil de base pour la « contre-pression » côté client** : sans lui, `gather` sur 100 000 URL ouvre 100 000 connexions.

##### `asyncio.Barrier(parties)` (3.11)

Point de rendez-vous : chaque tâche appelle `await barrier.wait()` ; quand `parties` tâches sont arrivées, toutes repartent (la méthode retourne un **index** distinct 0..parties−1). Autres : `reset()`, `abort()`, attributs `parties`, `n_waiting`, `broken` ; `asyncio.BrokenBarrierError`. Peut s'utiliser en `async with barrier:`.

```python
async def main() -> None:
    barrier = asyncio.Barrier(3)

    async def worker(i: int) -> None:
        await asyncio.sleep(0.1 * i)
        index = await barrier.wait()
        print(f"worker {i} passe la barrière (rang {index})")

    await asyncio.gather(*(worker(i) for i in range(3)))
```

#### Files : `Queue`, `PriorityQueue`, `LifoQueue`

| Méthode | Description |
|---|---|
| `Queue(maxsize=0)` | `maxsize ≤ 0` : illimitée (Attention déconseillé : **toujours borner** pour avoir de la contre-pression) |
| `await put(item)` | Bloque si la file est pleine |
| `put_nowait(item)` | Lève `asyncio.QueueFull` |
| `await get()` | Bloque si vide |
| `get_nowait()` | Lève `asyncio.QueueEmpty` |
| `task_done()` | Indique qu'un élément **obtenu** a été **traité** (`ValueError` si trop d'appels) |
| `await join()` | Attend que **tout** élément mis en file ait été traité (`task_done`) |
| `qsize()`, `empty()`, `full()`, `maxsize` | Informations |
| `shutdown(immediate=False)` (3.13) | Ferme la file ; `put` → `asyncio.QueueShutDown` ; `get` lève une fois vide *(à vérifier)* |

`PriorityQueue` : sortie par **plus petite valeur** d'abord (utiliser des tuples `(priorité, compteur, objet)` pour éviter la comparaison d'objets) ; `LifoQueue` : pile.

**Motif producteur/consommateurs (pool de travail)** :

```python
from __future__ import annotations

import asyncio


async def worker(name: str, queue: asyncio.Queue[int], results: list[int]) -> None:
    while True:
        item = await queue.get()
        try:
            await asyncio.sleep(0.01)                 # traitement
            results.append(item * 2)
        finally:
            queue.task_done()                         # TOUJOURS, même en cas d'erreur (sinon join() ne finit jamais)


async def main() -> None:
    queue: asyncio.Queue[int] = asyncio.Queue(maxsize=10)        # file bornée : le producteur ralentit si les consommateurs sont lents
    results: list[int] = []
    workers = [asyncio.create_task(worker(f"w{i}", queue, results)) for i in range(4)]
    for number in range(100):
        await queue.put(number)                       # bloque quand la file est pleine
    await queue.join()                                # tout a été traité
    for task in workers:
        task.cancel()                                 # les consommateurs bouclent indéfiniment : on les arrête
    await asyncio.gather(*workers, return_exceptions=True)
    print(len(results), sum(results))

asyncio.run(main())
```

**Arrêt propre sans annulation** : une **sentinelle** (`None`) par consommateur, ou `queue.shutdown()` (3.13).

#### Flux (*streams*) : `open_connection`, `start_server`, `StreamReader`, `StreamWriter`, `Server`

Interface **de haut niveau** (`async`/`await`) pour TCP (et Unix) : suffisante pour la **majorité** des clients/serveurs.

##### `asyncio.open_connection(host=None, port=None, *, limit=2**16, ssl=None, family=0, proto=0, flags=0, sock=None, local_addr=None, server_hostname=None, ssl_handshake_timeout=None, ssl_shutdown_timeout=None, happy_eyeballs_delay=None, interleave=None)` → `(reader, writer)`

- `limit` : taille du tampon du `StreamReader` (64 Kio) — **plafond d'une ligne** pour `readline`/`readuntil`.
- `ssl` : `True` (contexte par défaut), `SSLContext`, ou `None` (clair) ; `server_hostname` : nom attendu (par défaut `host`).
- `happy_eyeballs_delay` : essai concurrent IPv6/IPv4 (RFC 8305).
- Résout les noms de façon **asynchrone** (via `getaddrinfo` dans un exécuteur). **Aucun délai par défaut** : l'entourer de `asyncio.timeout`.

```python
import asyncio

async def fetch_banner(host: str, port: int) -> bytes:
    async with asyncio.timeout(5.0):
        reader, writer = await asyncio.open_connection(host, port)
    try:
        async with asyncio.timeout(5.0):
            return await reader.readline()
    finally:
        writer.close()
        try:
            await writer.wait_closed()
        except OSError:
            pass
```

##### `asyncio.start_server(client_connected_cb, host=None, port=None, *, limit=2**16, family=AF_UNSPEC, flags=AI_PASSIVE, sock=None, backlog=100, ssl=None, reuse_address=None, reuse_port=None, keep_alive=None, ssl_handshake_timeout=None, ssl_shutdown_timeout=None, start_serving=True)` → `Server`

`client_connected_cb(reader, writer)` : coroutine **ou** fonction appelée à chaque connexion (lancée comme **tâche** automatiquement). `host` peut être une **liste** (plusieurs interfaces) ; `host=None` : toutes. `keep_alive` (3.13) *(à vérifier)*. `sock` : socket déjà lié (activation par socket systemd).

##### `StreamReader`

| Méthode | Comportement |
|---|---|
| `await read(n=-1)` | Jusqu'à `n` octets (au moins 1, sauf EOF → `b""`) ; `n=-1` : **tout jusqu'à EOF** (Attention mémoire illimitée) |
| `await readline()` | Jusqu'à `\n` inclus ; `b""` à EOF ; `ValueError` si la ligne dépasse `limit` |
| `await readexactly(n)` | Exactement `n` octets ; `asyncio.IncompleteReadError` si EOF avant (attributs `partial`, `expected`) |
| `await readuntil(separator=b"\n")` | Jusqu'au séparateur inclus ; `IncompleteReadError` (EOF), `LimitOverrunError` (limite dépassée) |
| `at_eof()` | `True` si EOF atteint **et** tampon vide |
| `exception()` | Exception de transport éventuelle |
| `async for line in reader` | Itère les **lignes** (via `readline`) |

##### `StreamWriter`

| Méthode | Comportement |
|---|---|
| `write(data)` | **Non bloquant** : met en **tampon** (pas une coroutine) |
| `writelines(iterable)` | Idem pour plusieurs morceaux |
| **`await drain()`** | Attend que le tampon redescende sous le seuil bas → **contre-pression** ; **à appeler après les écritures importantes** |
| `close()` | Ferme (planifie) ; **toujours suivi de** `await wait_closed()` |
| `await wait_closed()` | Attend la fermeture effective (peut lever `ConnectionError`/`OSError`) |
| `is_closing()` | Fermeture demandée ? |
| `can_write_eof()` / `write_eof()` | Demi-fermeture (envoi de fin) si le transport le permet (TCP : oui ; TLS : non) |
| `get_extra_info(name, default=None)` | `"peername"`, `"sockname"`, `"socket"`, `"ssl_object"`, `"peercert"`, `"cipher"`, `"compression"` |
| `transport` | Transport sous-jacent |
| `await start_tls(sslcontext, *, server_hostname=None, ssl_handshake_timeout=None, ssl_shutdown_timeout=None)` (3.11) | **Passe en TLS** après un dialogue en clair (STARTTLS) |

 **`write()` seul ne fournit aucune contre-pression** : un client lent fait gonfler la mémoire. **Toujours** `await writer.drain()` dans les boucles d'envoi.

##### `asyncio.Server`

`close()` (cesse d'accepter ; **les connexions existantes restent ouvertes**), `await wait_closed()`, `await serve_forever()`, `await start_serving()`, `is_serving()`, `sockets` (tuple de sockets), `get_loop()`, **`async with server:`** (ferme à la sortie) ; 3.13 : `close_clients()`, `abort_clients()` *(à vérifier)*. À partir de certaines versions correctives (3.12.1), `wait_closed()` **attend la fin des connexions** : prévoir un arrêt actif des clients.

##### Variantes Unix

`asyncio.open_unix_connection(path=None, *, limit=..., ssl=None, sock=None, server_hostname=None, ssl_handshake_timeout=None)` et `asyncio.start_unix_server(client_connected_cb, path=None, *, limit=..., sock=None, backlog=100, ssl=None, ssl_handshake_timeout=None, start_serving=True)` : **Linux/macOS uniquement** (`NotImplementedError` sous Windows).

#### Protocoles et transports (niveau bas)

Interface **par rappels** (sans `async`/`await`), plus économe et plus contrôlable ; utile pour des protocoles performants, des datagrammes UDP, et pour comprendre les bibliothèques.

##### Créer des points de terminaison

| API | Retour |
|---|---|
| `await loop.create_connection(protocol_factory, host=None, port=None, *, ssl=None, server_hostname=None, …)` | `(transport, protocol)` |
| `await loop.create_server(protocol_factory, host=None, port=None, *, backlog=100, ssl=None, reuse_address=None, reuse_port=None, start_serving=True, …)` | `Server` |
| `await loop.create_datagram_endpoint(protocol_factory, local_addr=None, remote_addr=None, *, family=0, proto=0, flags=0, reuse_port=None, allow_broadcast=None, sock=None)` | `(transport, protocol)` |
| `await loop.create_unix_connection(...)`, `await loop.create_unix_server(...)` | Linux/macOS |
| `await loop.start_tls(transport, protocol, sslcontext, *, server_side=False, server_hostname=None, …)` | transport TLS |
| `await loop.connect_accepted_socket(protocol_factory, sock, *, ssl=None, …)` | utiliser un socket déjà accepté |
| `await loop.sendfile(transport, file, offset=0, count=None, *, fallback=True)` | envoi de fichier |

##### Rappels de `asyncio.Protocol`

| Méthode | Appelée quand |
|---|---|
| `connection_made(transport)` | Connexion établie |
| `data_received(data)` | Octets reçus (**fragmentation arbitraire** : accumuler/découper soi-même) |
| `eof_received()` | Le pair a fermé son envoi ; **retourner `True`** garde le transport ouvert (demi-fermeture) ; `False`/`None` : fermeture |
| `connection_lost(exc)` | Connexion fermée (`exc` : `None` ou exception) |
| `pause_writing()` / `resume_writing()` | **Contrôle de flux** : le tampon d'écriture a dépassé / repassé sous les seuils |

`BufferedProtocol` : `get_buffer(sizehint)` / `buffer_updated(nbytes)` (réception **sans copie** dans un tampon que vous fournissez). `DatagramProtocol` : `connection_made`, `datagram_received(data, addr)`, `error_received(exc)`, `connection_lost`. `SubprocessProtocol` : `pipe_data_received(fd, data)`, `pipe_connection_lost(fd, exc)`, `process_exited()`.

##### Méthodes de transport

`transport.write(data)`, `writelines`, `write_eof()`, `can_write_eof()`, `close()` (fermeture après vidage du tampon), `abort()` (fermeture immédiate, tampon perdu), `is_closing()`, `get_extra_info(name)`, `get_write_buffer_size()`, `set_write_buffer_limits(high=None, low=None)`, `get_write_buffer_limits()`, `pause_reading()`, `resume_reading()`, `is_reading()` ; `DatagramTransport` : `sendto(data, addr=None)`, `abort()`, `close()`.

```python
"""protocol_echo.py — écho avec l'API Protocol/Transport."""
import asyncio


class EchoProtocol(asyncio.Protocol):
    def connection_made(self, transport: asyncio.Transport) -> None:
        self.transport = transport
        self.peer = transport.get_extra_info("peername")
        self.paused = False

    def data_received(self, data: bytes) -> None:
        self.transport.write(data)                       # mise en tampon ; pause_writing() sera appelé si trop volumineux
        if self.transport.get_write_buffer_size() > 1 << 20:
            self.transport.pause_reading()               # cesser de lire tant que le client ne consomme pas

    def pause_writing(self) -> None:
        self.paused = True

    def resume_writing(self) -> None:
        self.paused = False
        self.transport.resume_reading()

    def eof_received(self) -> bool:
        return False                                     # fermer

    def connection_lost(self, exc: Exception | None) -> None:
        print("fin de", self.peer, "erreur :", exc)


async def main() -> None:
    loop = asyncio.get_running_loop()
    server = await loop.create_server(EchoProtocol, "127.0.0.1", 5000)
    async with server:
        await server.serve_forever()

# asyncio.run(main())
```

**Streams ou protocoles ?** Streams : code linéaire, lisible, suffisant presque toujours. Protocoles : latence/CPU minimaux, UDP, contrôle précis des tampons, bibliothèques de bas niveau.

#### Sous-processus

##### `asyncio.create_subprocess_exec(program, *args, stdin=None, stdout=None, stderr=None, limit=2**16, **kwds)` et `create_subprocess_shell(cmd, …)`

Retournent un **`asyncio.subprocess.Process`**. Constantes : `asyncio.subprocess.PIPE`, `STDOUT`, `DEVNULL`.

| Membre de `Process` | Rôle |
|---|---|
| `await wait()` | Attend la fin ; retourne `returncode` (Attention avec `PIPE` non consommés : **interblocage** → préférer `communicate`) |
| `await communicate(input=None)` | Envoie `input`, lit **tout** stdout/stderr, attend la fin → `(stdout, stderr)` |
| `send_signal(signal)`, `terminate()`, `kill()` | Signaux (Windows : `terminate`/`kill` équivalents) |
| `stdin` (`StreamWriter`), `stdout`/`stderr` (`StreamReader`) | Flux (si `PIPE`) |
| `pid`, `returncode` | Identité, code de sortie (`None` tant qu'actif) |

```python
import asyncio
from asyncio.subprocess import DEVNULL, PIPE


async def run(command: list[str], *, timeout: float = 10.0, input_data: bytes | None = None) -> tuple[int, bytes, bytes]:
    process = await asyncio.create_subprocess_exec(
        *command, stdin=PIPE if input_data is not None else DEVNULL, stdout=PIPE, stderr=PIPE
    )
    try:
        stdout, stderr = await asyncio.wait_for(process.communicate(input_data), timeout)
    except BaseException:                                # délai OU annulation OU erreur : ne jamais laisser le processus vivant
        if process.returncode is None:
            process.kill()
            await asyncio.shield(process.wait())         # récolter le processus (pas de zombie)
        raise
    return process.returncode, stdout, stderr
```

**Lire la sortie ligne à ligne** (flux) :

```python
import asyncio
from asyncio.subprocess import PIPE, STDOUT
from collections.abc import AsyncIterator


async def stream_lines(command: list[str]) -> AsyncIterator[str]:
    process = await asyncio.create_subprocess_exec(*command, stdout=PIPE, stderr=STDOUT)
    assert process.stdout is not None
    try:
        async for line in process.stdout:
            yield line.decode("utf-8", errors="replace").rstrip()
    finally:
        if process.returncode is None:
            process.kill()
        await process.wait()
```

 **`create_subprocess_shell`** passe par un shell : **injection de commandes** si une entrée non fiable y figure ; préférer `create_subprocess_exec` avec une **liste d'arguments**. Windows : nécessite une boucle qui supporte les sous-processus (`ProactorEventLoop`, défaut) ; Linux : utilise un « *child watcher* » (en 3.12+, `PidfdChildWatcher` sur Linux ≥ 5.3 quand disponible *(à vérifier)*).

#### TLS avec `asyncio`

Le chiffrement s'obtient par le paramètre **`ssl=`** (module [`ssl`](#module-ssl--tls-et-connexions-sécurisées) pour les contextes) :

```python
import asyncio
import ssl


async def https_head(host: str) -> str:
    context = ssl.create_default_context()                # vérifie chaîne ET nom d'hôte
    reader, writer = await asyncio.open_connection(host, 443, ssl=context, server_hostname=host)
    try:
        writer.write(f"HEAD / HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n".encode("ascii"))
        await writer.drain()
        status = await asyncio.wait_for(reader.readline(), 10)
        ssl_object = writer.get_extra_info("ssl_object")
        return f"{status.decode().strip()} — {ssl_object.version()}"
    finally:
        writer.close()
        await writer.wait_closed()


async def run_tls_server(certfile: str, keyfile: str, handler) -> None:
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certfile, keyfile)
    server = await asyncio.start_server(handler, "127.0.0.1", 8443, ssl=context, ssl_handshake_timeout=10)
    async with server:
        await server.serve_forever()
```

- `ssl_handshake_timeout` (défaut 60 s) : **réduire** pour limiter les clients lents ; `ssl_shutdown_timeout` : délai de fermeture TLS.
- `writer.start_tls(context, server_hostname=host)` (3.11) : STARTTLS (SMTP/IMAP) après un dialogue en clair.
- Les mêmes règles qu'au module [`ssl`](#module-ssl--tls-et-connexions-sécurisées) : **ne jamais** désactiver la vérification.

#### Signaux, sockets bas niveau, résolution

- **`loop.add_signal_handler(signum, callback, *args)`** / `remove_signal_handler(signum)` : Linux/macOS **uniquement** ; le rappel s'exécute **dans la boucle** (sûr, contrairement à `signal.signal`) ; `NotImplementedError` sous Windows ; `ValueError` si le signal est invalide.
- **Ctrl+C** : avec `asyncio.run`/`Runner` (3.11+), `SIGINT` annule la tâche principale puis lève `KeyboardInterrupt` ; prévoir `try/finally` pour l'arrêt propre.
- **Sockets bas niveau** : `await loop.sock_recv(sock, n)`, `sock_recv_into`, `sock_sendall`, `sock_connect`, `sock_accept`, `sock_sendfile` (le socket doit être **non bloquant**) ; `loop.add_reader(fd, cb, *args)` / `add_writer` / `remove_reader` / `remove_writer` (Linux/macOS ; avec `ProactorEventLoop`).
- **Résolution asynchrone** : `await loop.getaddrinfo(host, port, *, family=0, type=0, proto=0, flags=0)` et `await loop.getnameinfo(sockaddr, flags=0)` (exécutés dans l'exécuteur par défaut ; la résolution **ne bloque pas** la boucle). **Ne jamais** appeler `socket.getaddrinfo` directement dans une coroutine.

### Exemples pratiques

#### Serveur d'écho robuste (streams) + client

```python
#!/usr/bin/env python3
"""aecho.py — serveur et client d'écho asynchrones.

Serveur : python aecho.py server --port 5000
Client  : python aecho.py client --port 5000 "bonjour"
"""
from __future__ import annotations

import argparse
import asyncio
import logging

LOG = logging.getLogger("aecho")
IDLE_TIMEOUT = 30.0


async def handle(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    peer = writer.get_extra_info("peername")
    LOG.info("connexion de %s", peer)
    try:
        while True:
            try:
                async with asyncio.timeout(IDLE_TIMEOUT):
                    data = await reader.read(4096)
            except TimeoutError:
                LOG.info("%s : inactivité", peer)
                break
            if not data:                                  # le client a fermé
                break
            writer.write(data)
            await writer.drain()                          # contre-pression
    except (ConnectionResetError, BrokenPipeError):
        LOG.info("%s : connexion rompue", peer)
    finally:
        writer.close()
        try:
            await writer.wait_closed()
        except OSError:
            pass
        LOG.info("fin de %s", peer)


async def run_server(host: str, port: int) -> None:
    server = await asyncio.start_server(handle, host, port, backlog=256)
    LOG.info("écoute sur %s", ", ".join(str(s.getsockname()) for s in server.sockets))
    async with server:
        await server.serve_forever()


async def run_client(host: str, port: int, text: str) -> None:
    payload = text.encode("utf-8")
    async with asyncio.timeout(5.0):
        reader, writer = await asyncio.open_connection(host, port)
        try:
            writer.write(payload)
            await writer.drain()
            echoed = await reader.readexactly(len(payload))        # on sait combien d'octets attendre
        finally:
            writer.close()
            await writer.wait_closed()
    print(echoed.decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["server", "client"])
    parser.add_argument("message", nargs="?", default="bonjour")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    try:
        if args.mode == "server":
            asyncio.run(run_server(args.host, args.port))
        else:
            asyncio.run(run_client(args.host, args.port, args.message))
    except KeyboardInterrupt:
        pass
    except (OSError, TimeoutError) as exc:
        print("erreur :", exc)


if __name__ == "__main__":
    main()
```

#### RPC JSON à longueur préfixée (streams)

```python
"""arpc.py — petit RPC asynchrone : messages JSON précédés de leur longueur (4 octets, ordre réseau)."""
from __future__ import annotations

import asyncio
import json
import logging
import struct

LOG = logging.getLogger("arpc")
HEADER = struct.Struct("!I")
MAX_MESSAGE = 1_000_000
IDLE_TIMEOUT = 30.0


class ProtocolError(Exception):
    pass


async def send_json(writer: asyncio.StreamWriter, obj) -> None:
    payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    if len(payload) > MAX_MESSAGE:
        raise ValueError("message trop grand")
    writer.write(HEADER.pack(len(payload)) + payload)
    await writer.drain()


async def recv_json(reader: asyncio.StreamReader):
    header = await reader.readexactly(HEADER.size)                  # IncompleteReadError si fermeture
    (length,) = HEADER.unpack(header)
    if length > MAX_MESSAGE:                                        # limite AVANT toute lecture du corps
        raise ProtocolError(f"longueur annoncée excessive : {length}")
    body = await reader.readexactly(length)
    try:
        return json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ProtocolError(f"corps invalide : {exc}") from exc


COMMANDS = {
    "add": lambda params: params["a"] + params["b"],
    "echo": lambda params: params["text"],
}


async def handle(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    peer = writer.get_extra_info("peername")
    try:
        while True:
            try:
                request = await asyncio.wait_for(recv_json(reader), IDLE_TIMEOUT)
            except asyncio.IncompleteReadError as exc:
                if exc.partial:                                     # fermeture au milieu d'un message
                    LOG.warning("%s : message tronqué", peer)
                break                                               # fermeture propre sinon
            except TimeoutError:
                break                                               # le flux est dans un état inconnu après l'annulation : on ferme
            except ProtocolError as exc:
                await send_json(writer, {"ok": False, "error": str(exc)})
                break
            command = request.get("cmd") if isinstance(request, dict) else None
            handler = COMMANDS.get(command)
            if handler is None:
                await send_json(writer, {"id": request.get("id") if isinstance(request, dict) else None, "ok": False, "error": "commande inconnue"})
                continue
            try:
                result = handler(request.get("params", {}))
                await send_json(writer, {"id": request.get("id"), "ok": True, "result": result})
            except (KeyError, TypeError) as exc:
                await send_json(writer, {"id": request.get("id"), "ok": False, "error": f"paramètres invalides : {exc!r}"})
    except (ConnectionError, OSError):
        pass
    finally:
        writer.close()
        try:
            await writer.wait_closed()
        except OSError:
            pass


async def call(host: str, port: int, command: str, **params):
    async with asyncio.timeout(5.0):
        reader, writer = await asyncio.open_connection(host, port)
        try:
            await send_json(writer, {"id": 1, "cmd": command, "params": params})
            return await recv_json(reader)
        finally:
            writer.close()
            await writer.wait_closed()


async def demo() -> None:
    server = await asyncio.start_server(handle, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    async with server:
        print(await call("127.0.0.1", port, "add", a=2, b=3))        # {'id': 1, 'ok': True, 'result': 5}
        print(await call("127.0.0.1", port, "nope"))
        server.close()


if __name__ == "__main__":
    asyncio.run(demo())
```

#### Vérificateur de ports TCP **concurrent**, limité aux réseaux autorisés

```python
"""aportcheck.py — teste des ports TCP (connexion complète) UNIQUEMENT sur des adresses autorisées."""
from __future__ import annotations

import asyncio
import ipaddress
import socket

DEFAULT_ALLOWED = [ipaddress.ip_network(n) for n in (
    "127.0.0.0/8", "::1/128", "10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "fc00::/7",
)]
MAX_PORTS = 1024
MAX_CONCURRENCY = 200


async def resolve_authorized(host: str, allowed=DEFAULT_ALLOWED):
    loop = asyncio.get_running_loop()
    infos = await loop.getaddrinfo(host, None, type=socket.SOCK_STREAM)       # résolution NON bloquante
    addresses = {ipaddress.ip_address(info[4][0].split("%")[0]) for info in infos}
    refused = [a for a in addresses if not any(a in net for net in allowed if net.version == a.version)]
    if refused:
        raise PermissionError(f"cible hors des réseaux autorisés : {', '.join(map(str, refused))}")
    return sorted(addresses, key=lambda a: (a.version, int(a)))


async def is_open(address: str, port: int, timeout: float) -> bool:
    try:
        async with asyncio.timeout(timeout):
            reader, writer = await asyncio.open_connection(address, port)
    except (TimeoutError, OSError):
        return False
    writer.close()
    try:
        await writer.wait_closed()
    except OSError:
        pass
    return True


async def check_ports(host: str, ports: list[int], allowed=DEFAULT_ALLOWED, concurrency: int = 100, timeout: float = 0.5) -> dict[int, bool]:
    if not ports or len(ports) > MAX_PORTS or any(not 1 <= p <= 65535 for p in ports):
        raise ValueError(f"liste de ports invalide (1..65535, au plus {MAX_PORTS})")
    address = str((await resolve_authorized(host, allowed))[0])
    semaphore = asyncio.Semaphore(min(concurrency, MAX_CONCURRENCY))

    async def probe(port: int) -> tuple[int, bool]:
        async with semaphore:
            return port, await is_open(address, port, timeout)

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(probe(port)) for port in ports]
    return dict(task.result() for task in tasks)


if __name__ == "__main__":
    report = asyncio.run(check_ports("127.0.0.1", list(range(20, 1025))))
    print("ports ouverts :", [port for port, opened in report.items() if opened])
```

#### Pool de travail avec **nouvelles tentatives** (backoff exponentiel + gigue)

```python
from __future__ import annotations

import asyncio
import logging
import random
from collections.abc import Awaitable, Callable, Iterable
from typing import TypeVar

T = TypeVar("T")
R = TypeVar("R")
LOG = logging.getLogger("pool")


async def retry(operation: Callable[[], Awaitable[R]], *, attempts: int = 5, base: float = 0.2,
                factor: float = 2.0, max_delay: float = 5.0, retry_on: tuple[type[BaseException], ...] = (OSError, TimeoutError)) -> R:
    for attempt in range(1, attempts + 1):
        try:
            return await operation()
        except retry_on as exc:
            if attempt == attempts:
                raise
            delay = random.uniform(0, min(max_delay, base * factor ** (attempt - 1)))     # « full jitter »
            LOG.warning("tentative %d/%d échouée (%r) ; nouvel essai dans %.2f s", attempt, attempts, exc, delay)
            await asyncio.sleep(delay)
    raise AssertionError("inatteignable")


async def run_pool(items: Iterable[T], handler: Callable[[T], Awaitable[R]], *, workers: int = 10,
                   queue_size: int = 100, item_timeout: float = 30.0) -> list[tuple[T, R | BaseException]]:
    queue: asyncio.Queue[T] = asyncio.Queue(maxsize=queue_size)
    results: list[tuple[T, R | BaseException]] = []

    async def worker() -> None:
        while True:
            item = await queue.get()
            try:
                async with asyncio.timeout(item_timeout):
                    results.append((item, await retry(lambda: handler(item))))
            except Exception as exc:                          # une erreur sur un élément n'arrête pas le pool
                results.append((item, exc))
            finally:
                queue.task_done()

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(worker()) for _ in range(workers)]
        for item in items:
            await queue.put(item)                            # ralentit si les workers sont débordés
        await queue.join()
        for task in tasks:
            task.cancel()                                    # arrêt des workers (annulation d'un enfant : non traitée comme une erreur du groupe)
    return results
```

#### Limiteur de débit (*token bucket*)

```python
import asyncio
import time


class RateLimiter:
    """Au plus `rate` opérations par seconde, avec rafale `burst`. Les appelants sont servis dans l'ordre."""

    def __init__(self, rate: float, burst: int = 1) -> None:
        if rate <= 0 or burst < 1:
            raise ValueError("paramètres invalides")
        self._rate = rate
        self._capacity = float(burst)
        self._tokens = float(burst)
        self._updated = time.monotonic()
        self._lock = asyncio.Lock()

    async def acquire(self) -> None:
        async with self._lock:                                 # sérialise les attentes (équité FIFO)
            while True:
                now = time.monotonic()
                self._tokens = min(self._capacity, self._tokens + (now - self._updated) * self._rate)
                self._updated = now
                if self._tokens >= 1:
                    self._tokens -= 1
                    return
                await asyncio.sleep((1 - self._tokens) / self._rate)

    async def __aenter__(self) -> None:
        await self.acquire()

    async def __aexit__(self, *exc_info) -> None:
        return None


async def demo() -> None:
    limiter = RateLimiter(rate=5, burst=2)
    start = time.monotonic()

    async def call(i: int) -> None:
        async with limiter:
            print(f"appel {i} à {time.monotonic() - start:.2f} s")

    await asyncio.gather(*(call(i) for i in range(10)))        # ≈ 5 appels/s après la rafale initiale

# asyncio.run(demo())
```

Combiner **limiteur** (débit) **et** `Semaphore` (concurrence) pour des clients polis envers un service tiers.

#### Serveur de discussion (diffusion, files par client, contre-pression)

```python
"""achat.py — discussion TCP : une file d'envoi BORNÉE par client."""
from __future__ import annotations

import asyncio
import contextlib

MAX_LINE = 500
LOGIN_TIMEOUT = 30.0


async def pump(writer: asyncio.StreamWriter, outbox: asyncio.Queue[str]) -> None:
    while True:
        line = await outbox.get()
        writer.write(line.encode("utf-8") + b"\r\n")
        await writer.drain()                                  # un client lent ne bloque QUE sa propre tâche


class Chat:
    def __init__(self) -> None:
        self.users: dict[str, asyncio.Queue[str]] = {}

    def broadcast(self, line: str, *, exclude: str | None = None) -> None:
        for name, outbox in self.users.items():
            if name != exclude:
                try:
                    outbox.put_nowait(line)
                except asyncio.QueueFull:                     # client trop lent : message abandonné (ou le déconnecter)
                    pass

    async def handle(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        outbox: asyncio.Queue[str] = asyncio.Queue(maxsize=100)
        pump_task = asyncio.create_task(pump(writer, outbox))
        nickname: str | None = None
        try:
            writer.write("Pseudo ?\r\n".encode("utf-8"))
            await writer.drain()
            raw = await asyncio.wait_for(reader.readline(), LOGIN_TIMEOUT)
            candidate = raw.decode("utf-8", "replace").strip()[:20]
            if not candidate or candidate in self.users:
                writer.write("pseudo invalide ou déjà pris\r\n".encode("utf-8"))
                await writer.drain()
                return
            nickname = candidate
            self.users[nickname] = outbox
            self.broadcast(f"* {nickname} arrive", exclude=nickname)
            async for raw in reader:                          # lignes ; ValueError si > limit
                text = raw.decode("utf-8", "replace").strip()[:MAX_LINE]
                if text == "/quit":
                    break
                if text == "/who":
                    outbox.put_nowait(", ".join(sorted(self.users)))
                elif text:
                    self.broadcast(f"<{nickname}> {text}", exclude=nickname)
        except (TimeoutError, ConnectionError, ValueError):
            pass
        finally:
            if nickname and self.users.get(nickname) is outbox:
                del self.users[nickname]
                self.broadcast(f"* {nickname} part")
            pump_task.cancel()
            writer.close()
            with contextlib.suppress(Exception):
                await writer.wait_closed()


async def main(host: str = "127.0.0.1", port: int = 5000) -> None:
    chat = Chat()
    server = await asyncio.start_server(chat.handle, host, port, limit=2 * MAX_LINE)
    async with server:
        await server.serve_forever()

# asyncio.run(main())
```

#### UDP avec `DatagramProtocol` (serveur + client avec reprise)

```python
from __future__ import annotations

import asyncio
import logging

LOG = logging.getLogger("audp")


class EchoServer(asyncio.DatagramProtocol):
    def connection_made(self, transport: asyncio.DatagramTransport) -> None:
        self.transport = transport

    def datagram_received(self, data: bytes, addr) -> None:
        self.transport.sendto(data[:512].upper(), addr)       # réponse bornée (pas d'amplification)

    def error_received(self, exc: Exception) -> None:
        LOG.warning("erreur UDP : %s", exc)


class ClientProtocol(asyncio.DatagramProtocol):
    def __init__(self, response: asyncio.Future) -> None:
        self.response = response

    def datagram_received(self, data: bytes, addr) -> None:
        if not self.response.done():
            self.response.set_result(data)

    def error_received(self, exc: Exception) -> None:
        if not self.response.done():
            self.response.set_exception(exc)


async def udp_request(host: str, port: int, payload: bytes, *, timeout: float = 1.0, retries: int = 3) -> bytes:
    loop = asyncio.get_running_loop()
    for _ in range(retries):
        future: asyncio.Future[bytes] = loop.create_future()
        transport, _ = await loop.create_datagram_endpoint(lambda: ClientProtocol(future), remote_addr=(host, port))
        try:
            transport.sendto(payload)
            async with asyncio.timeout(timeout):
                return await future
        except TimeoutError:
            continue
        finally:
            transport.close()
    raise TimeoutError(f"aucune réponse après {retries} tentatives")


async def demo() -> None:
    loop = asyncio.get_running_loop()
    transport, _ = await loop.create_datagram_endpoint(EchoServer, local_addr=("127.0.0.1", 0))
    port = transport.get_extra_info("sockname")[1]
    try:
        print(await udp_request("127.0.0.1", port, b"ping"))        # b'PING'
    finally:
        transport.close()

# asyncio.run(demo())
```

#### Exécuter des commandes avec concurrence limitée

```python
import asyncio


async def run_many(commands: list[list[str]], *, concurrency: int = 4, timeout: float = 20.0):
    semaphore = asyncio.Semaphore(concurrency)

    async def one(command: list[str]):
        async with semaphore:
            return command, await run(command, timeout=timeout)       # `run` : 7.B.5

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(one(command)) for command in commands]
    return [task.result() for task in tasks]
```

#### Arrêt gracieux sur signal (Linux/macOS) avec repli Windows

```python
from __future__ import annotations

import asyncio
import logging
import signal

LOG = logging.getLogger("service")
connections: set[asyncio.StreamWriter] = set()


async def handle(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    connections.add(writer)
    try:
        while data := await reader.read(4096):
            writer.write(data)
            await writer.drain()
    except (ConnectionError, asyncio.CancelledError):
        pass
    finally:
        connections.discard(writer)
        writer.close()


async def main() -> None:
    stop = asyncio.Event()
    loop = asyncio.get_running_loop()
    for signum in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(signum, stop.set)         # Linux/macOS
        except (NotImplementedError, ValueError, RuntimeError):
            pass                                              # Windows : repli = KeyboardInterrupt/annulation de la tâche principale
    server = await asyncio.start_server(handle, "127.0.0.1", 5000)
    LOG.info("service démarré")
    try:
        async with server:
            await stop.wait()
            LOG.info("arrêt demandé")
            server.close()                                    # cesse d'accepter
            for writer in list(connections):                  # termine activement les connexions existantes
                writer.close()
            try:
                async with asyncio.timeout(5.0):
                    await server.wait_closed()
            except TimeoutError:
                LOG.warning("certaines connexions n'ont pas fermé à temps")
    finally:
        LOG.info("arrêt terminé")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:                                 # Windows / Ctrl+C sans gestionnaire de signal
        pass
```

#### Tester du code asynchrone

```python
import asyncio
import unittest


class TestRetry(unittest.IsolatedAsyncioTestCase):                 # 3.8+ : boucle dédiée par test
    async def test_succeeds_after_failures(self) -> None:
        calls = 0

        async def flaky() -> str:
            nonlocal calls
            calls += 1
            if calls < 3:
                raise OSError("échec simulé")
            return "ok"

        self.assertEqual(await retry(flaky, attempts=5, base=0.001, max_delay=0.01), "ok")     # retry : 8.4
        self.assertEqual(calls, 3)

    async def test_timeout(self) -> None:
        async def never() -> None:
            await asyncio.sleep(10)

        with self.assertRaises(TimeoutError):
            async with asyncio.timeout(0.05):
                await never()


if __name__ == "__main__":
    unittest.main()
```

Avec **pytest** : `pytest-asyncio` (`@pytest.mark.asyncio`) ou le plugin `anyio` (`@pytest.mark.anyio`). Éviter `asyncio.sleep` réels longs dans les tests : réduire les délais ou injecter une horloge.

#### Utiliser du code **bloquant** sans geler la boucle

```python
import asyncio
import hashlib
from pathlib import Path


def sha256_of(path: Path) -> str:                                  # E/S + calcul : bloquant, mais libère le GIL pour les gros blocs
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


async def hash_files(paths: list[Path], concurrency: int = 4) -> dict[Path, str]:
    semaphore = asyncio.Semaphore(concurrency)

    async def one(path: Path) -> tuple[Path, str]:
        async with semaphore:
            return path, await asyncio.to_thread(sha256_of, path)

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(one(path)) for path in paths]
    return dict(task.result() for task in tasks)
```

### Cas d'utilisation réels

Serveurs à nombreuses connexions (chat, jeux, IoT, passerelles), clients **massivement parallèles** (récupération de milliers de ressources, API), microservices (FastAPI/Starlette/aiohttp reposent sur `asyncio`), proxys et relais, files de tâches légères, supervision (agents), scrutateurs de ports **autorisés**, pipelines d'E/S (bases asynchrones, Redis), bots (Discord/Telegram), orchestration de sous-processus.

### Spécificités Windows

- **Boucle par défaut : `ProactorEventLoop`** (IOCP) depuis 3.8 : bonne gestion des sous-processus et des tubes nommés ; **ne supporte pas** `add_reader`/`add_writer`/`add_signal_handler` (`NotImplementedError`) ; certaines bibliothèques (ex. anciennes versions d'`aiodns`, `pyzmq`) exigent la boucle « Selector » : `asyncio.run(main(), loop_factory=asyncio.SelectorEventLoop)` (3.12) ou, avant, `asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())` (politiques **dépréciées en 3.14**).
- **Signaux** : pas de `add_signal_handler` ; Ctrl+C : `KeyboardInterrupt` (et annulation de la tâche principale par `asyncio.run`) ; Ctrl+Break : `signal.SIGBREAK` via `signal.signal` + `loop.call_soon_threadsafe`.
- **Sockets Unix** absents (`start_unix_server`) ; utiliser TCP boucle locale ou des *named pipes* (`loop.create_pipe_connection`/`start_serving_pipe` pour `ProactorEventLoop`).
- **Fermeture** : `RuntimeError: Event loop is closed` fréquent avec d'anciens transports à la sortie du programme ; toujours `writer.close()` + `await wait_closed()` avant la fin.
- **Sous-processus** : `create_subprocess_exec` fonctionne avec Proactor ; le chemin des exécutables et le quoting diffèrent (`shell=True` → `cmd.exe`).
- **Limites** : le nombre de connexions est limité par les ressources ; pas d'`epoll`.
- **Multiprocessing** : `if __name__ == "__main__":` obligatoire (démarrage par `spawn`) ; fonctions picklables.

### Spécificités Linux

- `SelectorEventLoop` avec `epoll` : des **dizaines de milliers** de connexions ; ajuster `ulimit -n`, `net.core.somaxconn`.
- **`uvloop`** (`import uvloop; uvloop.install()` ou `asyncio.run(main(), loop_factory=uvloop.new_event_loop)`) : boucle 2–4× plus rapide ; Linux/macOS seulement.
- `add_signal_handler` pour `SIGTERM`/`SIGINT`/`SIGHUP` (rechargement de configuration).
- **Multi-cœurs** : plusieurs processus (un par cœur) avec `SO_REUSEPORT` (`reuse_port=True`), ou un gestionnaire (`gunicorn -k uvicorn.workers.UvicornWorker`).
- **systemd** : *socket activation* (`sock=` avec le descripteur 3), `Type=notify`, `TimeoutStopSec` cohérent avec votre arrêt gracieux.
- Sous-processus : surveillance d'enfants (*child watchers*) ; **pidfd** sur noyaux récents.
- Conteneurs : écouter sur `0.0.0.0`, gérer `SIGTERM` (PID 1), limites cgroup (mémoire/CPU) ; `asyncio` ne voit pas les quotas CPU → dimensionner explicitement.
- macOS : macOS : `kqueue`, `fork` avec précaution.

### Sécurité

1. **Contre-pression partout** : `await writer.drain()`, files **bornées**, `Semaphore` de concurrence, plafond de connexions, limite de ligne (`limit=`), limite de taille de message ; sinon **mémoire illimitée** (DoS).
2. **Délais partout** : `asyncio.timeout` autour de chaque opération réseau (`open_connection`, lectures, handshake TLS : `ssl_handshake_timeout`) ; sinon des clients **lents** (slowloris) occupent des ressources indéfiniment.
3. **Bloquer la boucle = indisponibilité de tout le service** : aucun calcul lourd, E/S bloquante, DNS synchrone, `time.sleep`, `requests` ou **regex catastrophique** (ReDoS) dans une coroutine → `to_thread`/processus ; surveiller avec le mode débogage.
4. **Tâches non bornées** : `create_task` pour chaque requête sans plafond → épuisement mémoire ; bornez avec file/sémaphore.
5. **Annulation** : ne pas avaler `CancelledError` ; libérer les ressources dans `finally` ; protéger les sections critiques avec `shield` ; un arrêt qui **laisse des connexions/descripteurs** ouverts fuit des ressources.
6. **Exceptions** : ne jamais laisser `Task exception was never retrieved` ; journaliser ; `TaskGroup`/`except*` ; un gestionnaire d'exceptions de boucle (`set_exception_handler`).
7. **État partagé** : verrous `asyncio` **seulement** entre tâches de la même boucle ; données mutables partagées autour d'un `await` = conditions de course ; pour des threads : `threading.Lock`/files thread-safe.
8. **Entrées non fiables** : valider longueurs/format ; **jamais** `pickle` sur le réseau ; JSON + schéma ; bornes sur les compteurs et nombres d'éléments.
9. **SSRF et DNS** : valider l'**IP résolue** (`ipaddress`, [`ipaddress`](#module-ipaddress--adresses-ip-réseaux-et-subnetting)) et se connecter à **cette** IP (pas au nom) pour éviter le *DNS rebinding* ; limiter les redirections.
10. **TLS** : `ssl.create_default_context()` côté client (jamais `verify=False`), versions ≥ 1.2, `ssl_handshake_timeout` court côté serveur (module [`ssl`](#module-ssl--tls-et-connexions-sécurisées)).
11. **Sous-processus** : `create_subprocess_exec` avec **liste d'arguments** ; jamais de shell avec entrée utilisateur ; limiter le temps et la sortie ; tuer et **récolter** les enfants (`kill()` + `wait()`).
12. **Secrets** : ne pas journaliser jetons/mots de passe ; mode débogage **désactivé** en production (journaux verbeux, surcoût).
13. **Fuites de contexte** : `contextvars` pour l'identité de requête, jamais de globales partagées entre requêtes.
14. **Scan de ports et relais** : uniquement sur réseaux autorisés ; liste blanche d'adresses ; limitation de débit ; journalisation.
15. **Reprise après erreur** : *backoff* avec gigue ; coupe-circuit ; éviter les « tempêtes de nouvelles tentatives ».

### Performance

- **Ne pas bloquer** (3.7) ; mesurer la **latence de boucle** (mode débogage, `loop.slow_callback_duration`).
- **`uvloop`** (Linux/macOS) ; **Python 3.12+** : `eager_task_factory` (coroutines qui se terminent sans suspension plus rapides) *(à vérifier)* ; 3.13/3.14 : améliorations continues.
- **Ne pas créer une tâche par micro-opération** : le coût d'une tâche est de l'ordre de la microseconde, mais des millions saturent la mémoire ; regrouper le travail.
- `gather` d'**un grand nombre** de coroutines : borner par `Semaphore` ou par un pool de workers.
- **Écritures** : `writer.writelines`, regrouper en gros paquets ; `drain()` après un volume raisonnable plutôt qu'à chaque petit `write` ; protocoles/`BufferedProtocol` pour les chemins critiques.
- **Lecture** : `read(65536)` plutôt que de petits morceaux ; `readexactly` pour des trames de taille connue ; éviter `read(-1)`.
- **Calcul** : `ProcessPoolExecutor` (GIL) ; extensions C/NumPy libérant le GIL en threads ; free-threading (3.13+ expérimental).
- **Connexions** : réutiliser (pools, keep-alive) ; limiter l'ouverture simultanée.
- **DNS** : mettre en cache ; `loop.getaddrinfo` est exécuté dans un pool de threads limité.
- **Profilage** : `py-spy`, `yappi` (mode coroutine), `cProfile` (limité), mode débogage, journaux de latence ; `asyncio` + `tracemalloc` pour les fuites.
- **Tailles d'exécuteur** : `loop.set_default_executor(ThreadPoolExecutor(max_workers=N))` si beaucoup de `to_thread`.

### Alternatives

| Besoin | Outil |
|---|---|
| E/S simples, peu de connexions | `threading`, `concurrent.futures` |
| Concurrence structurée plus stricte | **`trio`**, **`anyio`** (compatible asyncio et trio) |
| Boucle rapide | `uvloop` |
| Frameworks Web asynchrones | `FastAPI`/`Starlette`, `aiohttp`, `Sanic`, `Quart`, `Tornado` |
| Clients HTTP asynchrones | `httpx`, `aiohttp` |
| Réseau événementiel historique | `Twisted` |
| Coroutines à base de greenlets | `gevent`, `eventlet` |
| Calcul parallèle | `multiprocessing`, `concurrent.futures.ProcessPoolExecutor`, `Dask`, `Ray` |
| Tâches distribuées | `Celery`, `RQ`, `Dramatiq`, `arq` |
| E/S fichiers asynchrones | `aiofiles` (threads), `anyio.Path` |

### Comparaisons

| Critère | `asyncio` | Threads | Processus | `trio`/`anyio` |
|---|---|---|---|---|
| Mémoire par tâche | **très faible** | élevée (pile) | très élevée | très faible |
| Nombre de tâches | 10⁴–10⁶ | ~10³ | ~10² | 10⁴–10⁶ |
| Calcul CPU parallèle | Non | Non (GIL) | Oui | Non |
| Préemption | Non (coopératif) | Oui | Oui | Non |
| Complexité d'état partagé | faible (un thread) | élevée (verrous) | élevée (IPC) | faible |
| Bibliothèques synchrones | via `to_thread` | natif | natif | via threads |
| Annulation/délais | `cancel`, `timeout` | difficile | `terminate` | **intégrée et stricte** |

| Outil | Attend | Annule les autres en cas d'échec | Retourne |
|---|---|---|---|
| `gather` | tous | **non** (sauf annulation de `gather`) | liste ordonnée |
| `TaskGroup` | tous | **oui** | `ExceptionGroup` en erreur ; résultats via les tâches |
| `wait` | selon `return_when` | non | `(done, pending)` |
| `as_completed` | au fil de l'eau | non | itérateur d'achèvement |
| `wait_for` / `timeout` | un seul / un bloc | oui (sur délai) | résultat / `TimeoutError` |

| Streams | Protocoles |
|---|---|
| Linéaires (`await`), lisibles | Rappels, plus rapides, plus de contrôle |
| `drain()` explicite | `pause_writing`/`resume_writing` |
| Suffisant dans 95 % des cas | UDP, performances extrêmes, bibliothèques |

### Références officielles

**Références** : https://docs.python.org/3/library/asyncio.html · https://docs.python.org/3/library/asyncio-dev.html · https://docs.python.org/3/library/asyncio-stream.html · https://docs.python.org/3/library/asyncio-protocol.html · https://docs.python.org/3/library/asyncio-subprocess.html · https://docs.python.org/3/library/asyncio-sync.html · https://docs.python.org/3/library/asyncio-queue.html · https://anyio.readthedocs.io/ · https://trio.readthedocs.io/ · https://uvloop.readthedocs.io/

## Module `signal` : signaux Unix et Windows

> **Note de vérification.** Rédigé à partir de la documentation officielle (https://docs.python.org/3/library/signal.html, https://docs.python.org/3/library/uuid.html) telle que je la connais, sans relecture en ligne ; les exemples n'ont **pas été exécutés** : testez-les. Les nouveautés 3.14 de `uuid` (versions 6, 7, 8, `NIL`, `MAX`, ligne de commande) sont marquées *(à vérifier)*.

### Présentation

Un **signal** est une **notification asynchrone** envoyée à un processus par le noyau (événement matériel, erreur), par un autre processus ou par lui-même : « l'utilisateur a pressé Ctrl+C » (`SIGINT`), « arrête-toi proprement » (`SIGTERM`), « tu as écrit dans un tube fermé » (`SIGPIPE`), « le délai est écoulé » (`SIGALRM`)… Le module `signal` permet d'**installer des gestionnaires** (*handlers*), d'envoyer certains signaux, de programmer des minuteries et de manipuler les masques de signaux.

```mermaid
flowchart LR
    K[Noyau / autre processus / os.kill] -->|signal| P[Processus]
    P --> D{Disposition}
    D -->|SIG_DFL| X[Action par défaut : terminer, ignorer, arrêter…]
    D -->|SIG_IGN| I[Ignoré]
    D -->|fonction Python| H[handler signum, frame — exécuté dans le thread principal]
```

Les signaux sont le mécanisme standard pour : **arrêts gracieux** (services, conteneurs), **rechargement** de configuration (`SIGHUP`), **débogage** à chaud (`SIGUSR1`), **délais** (`SIGALRM`), **redimensionnement** de terminal (`SIGWINCH`), contrôle de processus (`SIGSTOP`/`SIGCONT`).

### Objectif

Écrire des gestionnaires **sûrs** (courts, sans effets de bord dangereux) ; implémenter un **arrêt gracieux** ; utiliser alarmes et minuteries ; comprendre les **règles propres à Python** (thread principal, exécution différée) ; connaître les **différences Windows/Linux** ; envoyer des signaux à des processus enfants.

### Installation

Aucune (stdlib). Complémentaires : `faulthandler` (traces à la demande), `psutil` (processus), `subprocess`, `os`.

### Importation

```python
import signal
import os
import threading
```

### Architecture et fonctionnement

#### Règles propres à Python

1. **`signal.signal()` ne peut être appelé que depuis le thread principal** (sinon `ValueError: signal only works in main thread of the main interpreter`).
2. Un gestionnaire Python **s'exécute dans le thread principal**, **entre deux instructions de bytecode** : pas « instantanément ». Une longue opération en C (calcul d'une extension, `re` pathologique…) **retarde** le gestionnaire.
3. Les signaux **n'interrompent pas** les autres threads ; ils ne sont **pas thread-safe** par construction.
4. Un appel système bloquant du thread principal (`time.sleep`, `socket.recv`, `read`) est **interrompu** par le signal : depuis 3.5 (**PEP 475**) l'appel est **relancé automatiquement** sauf si le gestionnaire **lève une exception**.
5. Le gestionnaire peut être appelé à **n'importe quel point** du code principal → **ré-entrance** : ne pas supposer qu'une structure est cohérente (verrous déjà détenus, tampons à moitié écrits).

#### Dispositions et gestionnaires par défaut de Python

| Valeur | Sens |
|---|---|
| `signal.SIG_DFL` | Action **par défaut** du système |
| `signal.SIG_IGN` | **Ignorer** |
| fonction `handler(signum, frame)` | Gestionnaire Python (`frame` : cadre d'exécution courant) |

Au démarrage, Python installe : **`SIGINT` → `signal.default_int_handler`** (lève `KeyboardInterrupt`) ; **`SIGPIPE` → ignoré** (les écritures sur un tube fermé lèvent `BrokenPipeError`) ; `SIGXFSZ` ignoré.

#### Signaux courants

| Signal | Numéro (Linux) | Action par défaut | Usage typique | Capturable ? |
|---|---|---|---|---|
| `SIGHUP` | 1 | terminer | Terminal fermé ; **recharger la configuration** | oui |
| `SIGINT` | 2 | terminer | **Ctrl+C** | oui (Windows aussi) |
| `SIGQUIT` | 3 | terminer + core | Ctrl+\ | oui |
| `SIGABRT` | 6 | terminer + core | `abort()` | oui |
| `SIGKILL` | 9 | terminer | **Arrêt forcé** | **non** |
| `SIGUSR1`/`SIGUSR2` | 10/12 | terminer | Usage applicatif (diagnostic, rotation de journaux) | oui |
| `SIGSEGV` | 11 | terminer + core | Accès mémoire invalide | déconseillé |
| `SIGPIPE` | 13 | terminer | Tube fermé | oui (Python l'ignore) |
| `SIGALRM` | 14 | terminer | Minuterie `alarm()` | oui |
| `SIGTERM` | 15 | terminer | **Demande d'arrêt poli** (systemd, Docker, `kill`) | oui |
| `SIGCHLD` | 17 | ignoré | Un processus enfant a changé d'état | oui |
| `SIGCONT` / `SIGSTOP` / `SIGTSTP` | 18/19/20 | reprendre/arrêter/suspendre | Contrôle de tâches (Ctrl+Z = `SIGTSTP`) | `SIGSTOP` **non** |
| `SIGWINCH` | 28 | ignoré | **Redimensionnement du terminal** | oui |

(Numéros variables selon l'OS : toujours utiliser les **noms** `signal.SIGTERM`.)

#### Windows

Support **très réduit** : seuls `SIGABRT`, `SIGFPE`, `SIGILL`, `SIGINT`, `SIGSEGV`, `SIGTERM`, `SIGBREAK` sont acceptés par `signal.signal()` (autres → `ValueError`) ; `SIGTERM` n'est pas délivré par le système (c'est `TerminateProcess` qui tue brutalement, sans gestionnaire) ; `SIGINT` = Ctrl+C ; **`SIGBREAK`** = Ctrl+Pause/Break ; constantes `signal.CTRL_C_EVENT` et `signal.CTRL_BREAK_EVENT` pour `os.kill`. Pas de `alarm`, `setitimer`, `pause`, `SIGUSR*`, `SIGHUP`, `SIGCHLD`, `pthread_sigmask`…

#### Exceptions

| Exception | Cas |
|---|---|
| `ValueError` | Signal invalide/non supporté ; appel hors du thread principal ; `signal.signal(SIGSTOP/SIGKILL …)` sous Windows |
| `OSError` (`EINVAL`) | Tentative de capturer `SIGKILL`/`SIGSTOP` |
| `signal.ItimerError` | Erreur de `setitimer`/`getitimer` |
| `KeyboardInterrupt` | Levée par le gestionnaire par défaut de `SIGINT` |

### API complète et inventaire

#### Fonctions

| API | Signature | Dispo |
|---|---|---|
| `signal.signal` | `signal(signalnum, handler)` → ancien gestionnaire | tous (restreint Windows) |
| `signal.getsignal` | `getsignal(signalnum)` → gestionnaire courant | tous |
| `signal.strsignal` | `strsignal(signalnum)` → description (`'Terminated'`) | 3.8 |
| `signal.valid_signals` | `valid_signals()` → `set[Signals]` | 3.8 |
| `signal.raise_signal` | `raise_signal(signalnum)` | 3.8 |
| `signal.alarm` | `alarm(secondes)` → secondes restantes précédentes | Unix |
| `signal.pause` | `pause()` | Unix |
| `signal.setitimer` / `getitimer` | `setitimer(which, seconds, interval=0.0)` / `getitimer(which)` | Unix |
| `signal.set_wakeup_fd` | `set_wakeup_fd(fd, *, warn_on_full_buffer=True)` | Linux/macOS ; Windows (sockets) |
| `signal.siginterrupt` | `siginterrupt(signalnum, flag)` | Unix |
| `signal.pthread_kill` | `pthread_kill(thread_id, signalnum)` | Unix |
| `signal.pthread_sigmask` | `pthread_sigmask(how, mask)` → ancien masque | Unix |
| `signal.sigpending` | `sigpending()` → signaux en attente | Unix |
| `signal.sigwait` / `sigwaitinfo` / `sigtimedwait` | attente synchrone d'un signal bloqué | Unix |
| `signal.pidfd_send_signal` | `pidfd_send_signal(pidfd, sig, siginfo=None, flags=0)` | Linux [Règles propres à Python](#règles-propres-à-python)+, 3.9 |

#### Constantes et énumérations

- **Énumérations** : `signal.Signals` (`SIGINT`…), `signal.Handlers` (`SIG_DFL`, `SIG_IGN`), `signal.Sigmasks` (`SIG_BLOCK`, `SIG_UNBLOCK`, `SIG_SETMASK`).
- **Dispositions** : `SIG_DFL`, `SIG_IGN`. **Masques** : `SIG_BLOCK`, `SIG_UNBLOCK`, `SIG_SETMASK`.
- **Minuteries** : `ITIMER_REAL` (temps réel → `SIGALRM`), `ITIMER_VIRTUAL` (temps CPU utilisateur → `SIGVTALRM`), `ITIMER_PROF` (CPU total → `SIGPROF`).
- **Signaux** : `SIGABRT`, `SIGALRM`, `SIGBREAK` Windows, `SIGBUS`, `SIGCHLD`/`SIGCLD`, `SIGCONT`, `SIGFPE`, `SIGHUP`, `SIGILL`, `SIGINT`, `SIGKILL`, `SIGPIPE`, `SIGPOLL`, `SIGPROF`, `SIGPWR`, `SIGQUIT`, `SIGSEGV`, `SIGSTOP`, `SIGSYS`, `SIGTERM`, `SIGTSTP`, `SIGTTIN`, `SIGTTOU`, `SIGURG`, `SIGUSR1`, `SIGUSR2`, `SIGVTALRM`, `SIGWINCH`, `SIGXCPU`, `SIGXFSZ`, signaux temps réel `SIGRTMIN`/`SIGRTMAX` Linux ; `CTRL_C_EVENT`, `CTRL_BREAK_EVENT` Windows ; `NSIG` (nombre de signaux + 1).
- `signal.default_int_handler(signum, frame)` : gestionnaire de `SIGINT` par défaut.

### Explication individuelle de chaque API

#### `signal.signal(signalnum, handler)`

- **Paramètres.** `signalnum` : `signal.Signals` ou `int` ; `handler` : `SIG_IGN`, `SIG_DFL` ou `callable(signum: int, frame)`.
- **Retour.** Le gestionnaire **précédent** (permet de restaurer).
- **Exceptions.** `ValueError` (thread non principal, signal invalide), `OSError` (`SIGKILL`/`SIGSTOP`).

```python
import signal
import time

stop_requested = False


def request_stop(signum: int, frame) -> None:
    global stop_requested
    stop_requested = True                              # gestionnaire MINIMAL : on lève un drapeau et on retourne


previous_int = signal.signal(signal.SIGINT, request_stop)
previous_term = signal.signal(signal.SIGTERM, request_stop) if hasattr(signal, "SIGTERM") else None

print("tapez Ctrl+C pour demander l'arrêt")
try:
    while not stop_requested:
        time.sleep(0.5)                                 # interrompu par le signal puis la boucle teste le drapeau
        print("travail en cours…")
finally:
    signal.signal(signal.SIGINT, previous_int)          # restauration
    print("arrêt propre")
```

**Erreurs fréquentes.** Appel depuis un thread secondaire ; gestionnaire **long** ou bloquant (réseau, fichiers, `logging`) ; lever une exception arbitraire depuis le gestionnaire (peut interrompre n'importe quel code, y compris des `finally`/verrous) ; oublier que `time.sleep` est **relancé** tant que le gestionnaire ne lève pas ; utiliser `sys.exit()` dans le gestionnaire (OK en général, mais l'exception `SystemExit` surgit à un point imprévisible).

#### `signal.getsignal`, `strsignal`, `valid_signals`, `Signals`

```python
import signal

print(signal.getsignal(signal.SIGINT))                    # <function default_int_handler ...>
print(signal.getsignal(signal.SIGPIPE) is signal.SIG_IGN if hasattr(signal, "SIGPIPE") else "pas de SIGPIPE")
print(signal.strsignal(signal.SIGTERM))                   # 'Terminated' (selon l'OS)
print(signal.Signals(2).name, int(signal.SIGINT), signal.Signals.SIGINT.value)   # SIGINT 2 2
print(sorted(s.name for s in signal.valid_signals())[:6])
```

`getsignal` retourne : le gestionnaire Python, `SIG_DFL`, `SIG_IGN`, ou `None` si le gestionnaire n'a **pas** été installé par Python.

#### `signal.raise_signal(signalnum)` (3.8) et envoi de signaux

- `raise_signal` : envoie un signal **au processus courant** (équivalent d'`os.kill(os.getpid(), sig)`).
- **Envoyer à un autre processus** : `os.kill(pid, sig)`, `os.killpg(pgid, sig)` (Unix), `Popen.send_signal(sig)`, `Popen.terminate()`/`kill()`, `psutil.Process(pid).terminate()`.

```python
import os
import signal

def on_usr1(signum, frame):
    print("USR1 reçu")

if hasattr(signal, "SIGUSR1"):
    signal.signal(signal.SIGUSR1, on_usr1)
    signal.raise_signal(signal.SIGUSR1)                    # → "USR1 reçu"
    os.kill(os.getpid(), signal.SIGUSR1)                    # équivalent
```

Windows : `os.kill(pid, signal.CTRL_C_EVENT)` / `CTRL_BREAK_EVENT` ; **tout autre signal** passé à `os.kill` **termine** le processus avec ce code de sortie (`TerminateProcess`). `Popen.send_signal` : `SIGTERM` (terminaison), `CTRL_C_EVENT`/`CTRL_BREAK_EVENT` (le sous-processus doit avoir été créé avec `creationflags=subprocess.CREATE_NEW_PROCESS_GROUP`).

#### Minuteries : `alarm`, `setitimer`, `getitimer`, `pause`

- `signal.alarm(seconds)` (Unix) : envoie **`SIGALRM`** dans `seconds` s ; retourne le temps restant d'une alarme précédente ; `alarm(0)` **annule**. **Une seule alarme** à la fois.
- `signal.setitimer(which, seconds, interval=0.0)` : minuterie à **précision flottante** ; `interval > 0` : répétition ; retourne l'ancien `(délai, intervalle)` ; `signal.getitimer(which)`. `ITIMER_REAL` → `SIGALRM` ; `ITIMER_VIRTUAL` → `SIGVTALRM` ; `ITIMER_PROF` → `SIGPROF`.
- `signal.pause()` : suspend le processus jusqu'à réception d'un signal.

```python
import contextlib
import signal


class SignalTimeout(Exception):
    pass


@contextlib.contextmanager
def time_limit(seconds: float):
    """Délai d'exécution via SIGALRM (Linux/macOS, thread principal, une seule limite à la fois)."""
    if not hasattr(signal, "setitimer"):
        raise NotImplementedError("indisponible sur cette plateforme")

    def on_alarm(signum, frame):
        raise SignalTimeout(f"délai de {seconds} s dépassé")

    previous = signal.signal(signal.SIGALRM, on_alarm)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)             # annule
        signal.signal(signal.SIGALRM, previous)


try:
    with time_limit(1.0):
        while True:
            pass                                             # boucle de calcul interrompue par le signal
except SignalTimeout as exc:
    print(exc)
```

**Limites et alternatives.** Uniquement thread principal et Unix ; ne combine pas avec `asyncio` ; peut interrompre du code **n'importe où** (risque d'états incohérents). Préférer : `asyncio.timeout` (le module [`asyncio`](#module-asyncio--programmation-asynchrone)), `subprocess.run(timeout=…)`, `concurrent.futures` + délais, `threading.Timer`, délais des sockets, `multiprocessing` + `terminate()`.

**Tic périodique :**

```python
import signal
count = 0
def tick(signum, frame):
    global count
    count += 1
signal.signal(signal.SIGALRM, tick)
signal.setitimer(signal.ITIMER_REAL, 0.1, 0.1)               # première fois dans 0,1 s puis toutes les 0,1 s
signal.pause()                                                # attend un signal
```

#### Gestionnaires pour la **vie d'un service**

| Signal | Réaction recommandée |
|---|---|
| `SIGTERM`, `SIGINT` | **Arrêt gracieux** : cesser d'accepter, terminer l'en-cours (avec délai), fermer ressources, quitter 0 |
| `SIGHUP` | **Recharger la configuration** (ou rouvrir les journaux) |
| `SIGUSR1` | Diagnostic (état interne, `faulthandler`) ou rotation de journaux |
| `SIGUSR2` | Au choix de l'application (ex. mise à niveau à chaud) |
| `SIGCHLD` | Récolter les enfants (le module `subprocess` s'en charge généralement) |
| `SIGWINCH` | Recalculer la taille du terminal (TUI) |
| `SIGPIPE` | CLI : sortie silencieuse quand `| head` ferme le tube |

**Conteneurs / systemd** : à l'arrêt, **`SIGTERM`**, puis **`SIGKILL`** après un délai (`docker stop` : 10 s ; `TimeoutStopSec=` pour systemd). Un processus **PID 1** d'un conteneur n'a **pas** les gestionnaires par défaut (le noyau **ignore** `SIGTERM`/`SIGINT` sans gestionnaire explicite pour PID 1) : **installer** des gestionnaires ou utiliser un `init` (`--init`, `tini`).

#### Arrêt gracieux d'un service à threads (modèle recommandé)

```python
from __future__ import annotations

import logging
import queue
import signal
import threading
import time

LOG = logging.getLogger("service")
stop_event = threading.Event()


def _handle_stop(signum: int, frame) -> None:
    stop_event.set()                                         # SEULE action : lever l'événement (aucune E/S, aucun journal)


def worker(tasks: "queue.Queue[int]") -> None:
    while not stop_event.is_set():
        try:
            item = tasks.get(timeout=0.2)                    # réveil régulier pour tester l'arrêt
        except queue.Empty:
            continue
        time.sleep(0.05)                                      # traitement
        tasks.task_done()


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    for name in ("SIGINT", "SIGTERM", "SIGBREAK"):           # SIGBREAK : Windows
        signum = getattr(signal, name, None)
        if signum is not None:
            signal.signal(signum, _handle_stop)
    tasks: "queue.Queue[int]" = queue.Queue()
    for i in range(50):
        tasks.put(i)
    threads = [threading.Thread(target=worker, args=(tasks,), name=f"worker-{i}") for i in range(4)]
    for thread in threads:
        thread.start()
    LOG.info("service démarré (PID signalable : arrêtez avec Ctrl+C / SIGTERM)")
    stop_event.wait()                                         # le thread principal attend l'arrêt (réveillé par le signal)
    LOG.info("arrêt demandé ; attente des threads")
    for thread in threads:
        thread.join(timeout=5.0)
    LOG.info("arrêt terminé")


if __name__ == "__main__":
    main()
```

Principes : le **gestionnaire ne fait que lever un événement** ; le **journal et le nettoyage** se font dans le flux normal ; **délais** sur les `join` ; `Event.wait()` sans délai peut être **non interrompable** sous Windows par Ctrl+C selon la version : `while not stop_event.wait(0.5): pass`.

#### Recharger la configuration (`SIGHUP`) et diagnostiquer (`SIGUSR1`)

```python
import faulthandler
import signal
import sys

config = {"niveau": "info"}
reload_requested = False

def request_reload(signum, frame):
    global reload_requested
    reload_requested = True

if hasattr(signal, "SIGHUP"):
    signal.signal(signal.SIGHUP, request_reload)            # kill -HUP PID
if hasattr(signal, "SIGUSR1"):
    faulthandler.register(signal.SIGUSR1, file=sys.stderr, all_threads=True)   # kill -USR1 PID : piles de TOUS les threads

# dans la boucle principale :
# if reload_requested:
#     reload_requested = False
#     config = load_config(...)
```

`faulthandler` fournit aussi `faulthandler.enable()` (trace sur `SIGSEGV`…) et `dump_traceback_later(timeout)` : outils de choix pour diagnostiquer un **blocage** en production.

#### `signal.set_wakeup_fd(fd, *, warn_on_full_buffer=True)` — signaux et boucles d'événements

Écrit **l'octet du numéro de signal** dans `fd` dès qu'un signal est reçu : permet de **réveiller** `select`/`selectors`/`asyncio` de façon fiable (le technique du « *self-pipe* »). `fd` doit être **non bloquant** ; Windows : doit être un **socket**. Retourne l'ancien descripteur (`-1` si aucun). Un gestionnaire Python (même vide) doit être **installé** pour le signal.

```python
import selectors
import signal
import socket

reader, writer = socket.socketpair()
reader.setblocking(False)
writer.setblocking(False)
signal.set_wakeup_fd(writer.fileno(), warn_on_full_buffer=False)
for name in ("SIGINT", "SIGTERM", "SIGHUP", "SIGBREAK"):
    signum = getattr(signal, name, None)
    if signum is not None:
        signal.signal(signum, lambda *_: None)                   # gestionnaire vide : l'octet est écrit dans le socket

selector = selectors.DefaultSelector()
selector.register(reader, selectors.EVENT_READ, "signaux")

print("boucle principale (Ctrl+C pour tester)")
try:
    running = True
    while running:
        for key, _ in selector.select(timeout=5):
            if key.data == "signaux":
                for byte in reader.recv(1024):                     # chaque octet = un numéro de signal
                    print("signal reçu :", signal.Signals(byte).name)
                    if byte in (signal.SIGINT, getattr(signal, "SIGTERM", -1)):
                        running = False
finally:
    signal.set_wakeup_fd(-1)
```

`asyncio` utilise ce mécanisme en interne (`loop.add_signal_handler`, le module [`asyncio`](#module-asyncio--programmation-asynchrone)).

#### Masques de signaux (Unix) : `pthread_sigmask`, `sigpending`, `sigwait*`, `pthread_kill`, `siginterrupt`

Permettent de **bloquer** des signaux (ils restent « en attente ») et de les recevoir **de façon synchrone** — le modèle le plus robuste pour un programme multi-threads : un **thread dédié** attend les signaux avec `sigwait`.

```python
import signal
import threading

HANDLED = {signal.SIGINT, signal.SIGTERM}
signal.pthread_sigmask(signal.SIG_BLOCK, HANDLED)           # AVANT de créer les threads : ils héritent du masque

shutdown = threading.Event()


def signal_thread() -> None:
    received = signal.sigwait(HANDLED)                       # bloque jusqu'à réception (signal « consommé »)
    print("signal reçu :", signal.Signals(received).name)
    shutdown.set()


threading.Thread(target=signal_thread, daemon=True).start()
shutdown.wait()                                              # le thread principal ne reçoit aucun gestionnaire Python
```

| API | Rôle |
|---|---|
| `pthread_sigmask(how, mask)` | `how` ∈ `SIG_BLOCK`, `SIG_UNBLOCK`, `SIG_SETMASK` ; `mask` : itérable de signaux ; retourne l'ancien masque ; **protège une section critique** |
| `sigpending()` | Ensemble des signaux bloqués en attente |
| `sigwait(sigset)` | Attend l'un des signaux (doivent être **bloqués**) ; retourne son numéro |
| `sigwaitinfo(sigset)` / `sigtimedwait(sigset, timeout)` | Variantes avec informations (`si_signo`, `si_pid`, `si_uid`…) / délai |
| `pthread_kill(thread_id, signum)` | Envoie à un **thread** précis (`threading.get_ident()`) |
| `siginterrupt(signum, flag)` | `False` : les appels système interrompus sont relancés (comportement standard) |

```python
# Section critique protégée contre SIGTERM/SIGINT :
old = signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGTERM, signal.SIGINT})
try:
    write_state_atomically()                                 # indivisible : les signaux sont différés
finally:
    signal.pthread_sigmask(signal.SIG_SETMASK, old)          # les signaux en attente sont alors délivrés
```

#### `SIGPIPE` et les outils en ligne de commande

Python ignore `SIGPIPE`. Quand votre script écrit dans un tube fermé (`python script.py | head -1`), vous obtenez `BrokenPipeError` et un traceback bruyant. Deux remèdes :

```python
import signal
import sys

if hasattr(signal, "SIGPIPE"):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)            # comportement Unix classique : mourir silencieusement

# Alternative portable :
try:
    for line in producer():
        print(line)
    sys.stdout.flush()
except BrokenPipeError:
    sys.stderr.close()                                       # évite un second message à la fermeture
    sys.exit(0)
```

 Ne rétablissez `SIG_DFL` pour `SIGPIPE` que dans des **outils CLI** simples : dans un **serveur**, un client qui ferme brutalement ne doit pas tuer le processus.

#### Signaux et sous-processus

```python
import signal
import subprocess
import sys
import time

child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
time.sleep(0.5)
child.terminate()                                            # SIGTERM (Windows : TerminateProcess)
try:
    child.wait(timeout=5)
except subprocess.TimeoutExpired:
    child.kill()                                             # SIGKILL
    child.wait()
print("code de sortie :", child.returncode)                  # -15 sous Unix (tué par SIGTERM) ; -9 si SIGKILL
if child.returncode < 0:
    print("tué par :", signal.Signals(-child.returncode).name)
```

Un `returncode` **négatif** `-N` (Unix) signifie « tué par le signal `N` ». Groupes de processus : `subprocess.Popen(..., start_new_session=True)` puis `os.killpg(child.pid, signal.SIGTERM)` pour tuer **tout le groupe**.

#### Tester des gestionnaires de signaux

```python
import os
import signal
import unittest


class TestHandler(unittest.TestCase):
    @unittest.skipUnless(hasattr(signal, "SIGUSR1"), "SIGUSR1 requis")
    def test_usr1(self) -> None:
        received = []
        previous = signal.signal(signal.SIGUSR1, lambda s, f: received.append(s))
        try:
            signal.raise_signal(signal.SIGUSR1)
            self.assertEqual(received, [signal.SIGUSR1])
        finally:
            signal.signal(signal.SIGUSR1, previous)          # TOUJOURS restaurer l'état global
```

### Exemples pratiques

#### CLI qui s'arrête proprement à Ctrl+C en finalisant son travail

```python
from __future__ import annotations

import json
import signal
import sys
import time

interrupted = False


def on_interrupt(signum, frame) -> None:
    global interrupted
    interrupted = True


def main() -> int:
    signal.signal(signal.SIGINT, on_interrupt)
    results: list[int] = []
    try:
        for number in range(1_000):
            if interrupted:
                print("\ninterruption : sauvegarde des résultats partiels…", file=sys.stderr)
                break
            time.sleep(0.01)                                  # travail
            results.append(number)
    finally:
        with open("partial.json", "w", encoding="utf-8") as handle:
            json.dump(results, handle)
    return 130 if interrupted else 0                          # 128 + 2 : convention shell pour SIGINT


if __name__ == "__main__":
    raise SystemExit(main())
```

#### Double Ctrl+C : arrêt poli puis forcé

```python
import signal
import sys

presses = 0

def on_sigint(signum, frame):
    global presses
    presses += 1
    if presses == 1:
        print("\narrêt demandé (Ctrl+C à nouveau pour forcer)", file=sys.stderr)
    else:
        signal.signal(signal.SIGINT, signal.SIG_DFL)          # le prochain Ctrl+C tue immédiatement
        raise KeyboardInterrupt

signal.signal(signal.SIGINT, on_sigint)
```

#### Rotation de journaux sur `SIGHUP`/`SIGUSR1`

```python
import logging
import logging.handlers
import signal

handler = logging.handlers.WatchedFileHandler("app.log")     # rouvre le fichier si logrotate l'a déplacé
logging.getLogger().addHandler(handler)
logging.getLogger().setLevel(logging.INFO)
# `WatchedFileHandler` détecte le changement d'inode tout seul : souvent aucun signal n'est nécessaire (Linux).
```

#### Surveiller un processus et le terminer proprement (avec `psutil`, volet « Bibliothèques réseau externes »)

Séquence conseillée : `terminate()` → attendre N secondes (`wait_procs`) → `kill()` pour les survivants ; tuer aussi les **enfants** (`Process.children(recursive=True)`).

### Cas d'utilisation réels

Arrêt gracieux de services et conteneurs (Kubernetes envoie `SIGTERM` puis `SIGKILL`), `Ctrl+C` dans les outils CLI, rechargement de configuration (`nginx`, `gunicorn`, `sshd` : `SIGHUP`), rotation de journaux (`SIGUSR1`/`SIGHUP`), débogage de blocages (`faulthandler` + `SIGUSR1`), délais d'exécution de scripts (`SIGALRM`), supervision de processus (`supervisord`, `systemd`), redimensionnement de TUI (`SIGWINCH`), tests de tolérance aux pannes (envoi de `SIGKILL`/`SIGSTOP`).

### Spécificités Windows

- **Signaux disponibles** : `SIGINT` (Ctrl+C), `SIGBREAK` (Ctrl+Pause), `SIGTERM`/`SIGABRT`/`SIGFPE`/`SIGILL`/`SIGSEGV` (déclarés mais `SIGTERM` n'est pas généré par le système) ; pas de `SIGHUP`, `SIGUSR*`, `SIGALRM`, `SIGCHLD`.
- **Arrêt d'un autre processus** : `TerminateProcess` (brutal, pas de gestionnaire) via `Popen.terminate()`/`kill()` ; pour une demande « polie » : `CTRL_BREAK_EVENT` (processus créé avec `CREATE_NEW_PROCESS_GROUP`), ou un mécanisme applicatif (socket, fichier, événement nommé via `pywin32`).
- **Services Windows** : le Gestionnaire de services envoie des **commandes de contrôle** (`SERVICE_CONTROL_STOP`), pas des signaux (volet « Administration Windows » (à venir)).
- `asyncio` : pas de `add_signal_handler` ; utiliser `signal.signal` + `loop.call_soon_threadsafe` ou capturer `KeyboardInterrupt`.
- **Ctrl+C et appels bloquants** : certains appels (`Lock.acquire()` sans délai, `queue.get()`, `Event.wait()`) ne sont pas interrompus immédiatement → **délais courts en boucle**.
- Fermeture de console (`CTRL_CLOSE_EVENT`) : `SetConsoleCtrlHandler` via `ctypes`/`pywin32`.

### Spécificités Linux

- API complète (masques, minuteries, `sigwait`, signaux temps réel `SIGRTMIN..SIGRTMAX`, `pidfd_send_signal`).
- **`systemd`** : `KillSignal=` (par défaut `SIGTERM`), `TimeoutStopSec=`, `ExecReload=` (envoie souvent `SIGHUP`), `KillMode=`.
- **Docker/Kubernetes** : `SIGTERM` puis `SIGKILL` (`terminationGracePeriodSeconds`) ; PID 1 : installer des gestionnaires ou utiliser `--init`/`tini`.
- **`/proc/PID/status`** : lignes `SigBlk`, `SigIgn`, `SigCgt` (masques de signaux bloqués/ignorés/capturés) pour diagnostiquer.
- Terminal : `SIGTSTP` (Ctrl+Z), `SIGCONT`, `SIGTTIN`/`SIGTTOU` (E/S en arrière-plan).
- `kill -l` liste les signaux ; `kill -TERM PID`, `pkill`, `killall`.
- macOS : macOS : API proche de Linux ; pas de signaux temps réel ; `SIGINFO` (Ctrl+T) sur BSD.

### Sécurité

1. **Gestionnaires minimalistes** : lever un drapeau/`Event`, écrire un octet dans un `wakeup_fd`, c'est tout ; **pas** d'E/S, de `logging`, d'acquisition de verrous (risque de **interblocage** si le signal interrompt le code qui détient déjà le verrou, par exemple celui du module `logging`).
2. **Ré-entrance** : le gestionnaire peut s'exécuter au milieu d'une opération non atomique ; les structures partagées doivent supporter cette interruption (ou masquer les signaux autour des sections critiques : `pthread_sigmask`).
3. **Autorisations** : un processus ne peut signaler que ceux de **même utilisateur** (ou root) ; ne pas faire confiance au **PID** (réutilisation) : vérifier l'identité (nom, heure de création avec `psutil`) avant `os.kill`.
4. **`SIGKILL`/`SIGSTOP`** ne sont pas capturables : prévoir la **reprise après crash** (journal, écritures atomiques, verrous périmés).
5. **Arrêt forcé après délai** : un service qui ignore `SIGTERM` sera tué ; concevoir **un délai d'arrêt** borné (drainer les connexions, puis sortir).
6. **Capturer `SIGSEGV`/`SIGBUS`/`SIGFPE`** ne rend pas le programme sûr (état corrompu) ; utiliser `faulthandler` pour **diagnostiquer**, pas pour continuer.
7. **Délais par `SIGALRM`** : interrompent n'importe où (états incohérents) ; préférer les mécanismes coopératifs.
8. **`os.kill(pid, 0)`** teste l'existence (Unix) : ne **pas** l'utiliser sous Windows (tue le processus) ; utiliser `psutil.pid_exists`.
9. **Signaux entre conteneurs/hôte** : les espaces de noms PID isolent ; ne jamais exposer de mécanisme qui tue des PID arbitraires fournis par un utilisateur non fiable.
10. **Fuite d'informations** : `SIGUSR1` + `faulthandler` écrit des piles (potentiellement sensibles) ; destination contrôlée.
11. **Programmes privilégiés** : un gestionnaire ne doit **pas** exécuter de commandes extérieures ni relire de fichiers contrôlables par un utilisateur non privilégié.

### Performance

- Un gestionnaire Python n'est exécuté que lorsque l'interpréteur **reprend la main** : latence typiquement < 1 ms mais **non bornée** pendant un long calcul en C.
- `setitimer` à très haute fréquence (< 1 ms) surcharge l'interpréteur : préférer des boucles d'événements/threads.
- Les masques (`pthread_sigmask`) sont des appels système peu coûteux.
- `set_wakeup_fd` : alternative **efficace** aux sondages périodiques (réveil immédiat de la boucle).

### Alternatives

| Besoin | Outil |
|---|---|
| Délais d'exécution | `asyncio.timeout`, `subprocess.run(timeout=)`, `threading.Timer`, `concurrent.futures` |
| Arrêt gracieux asyncio | `loop.add_signal_handler` (Unix), `asyncio.Runner` (gère `SIGINT`) |
| Superviseur de processus | `systemd`, `supervisord`, `s6`, `tini`, `dumb-init` |
| Communication entre processus | sockets Unix, `multiprocessing`, files de messages, `Event` nommés Windows |
| Contrôle de processus portable | `psutil` (`terminate`, `kill`, `wait_procs`) |
| Diagnostic de blocage | `faulthandler`, `py-spy dump`, `pystack` |
| Rechargement de configuration | `watchdog` (surveillance de fichiers), commandes d'administration |

### Comparaisons

| Besoin | `signal.signal` | `sigwait` (thread dédié) | `set_wakeup_fd` | `asyncio.add_signal_handler` |
|---|---|---|---|---|
| Exécution | thread principal, entre bytecodes | **synchrone**, dans un thread choisi | via descripteur lu par une boucle | **dans la boucle** |
| Sûreté | délicate (ré-entrance) | **bonne** | **bonne** | **bonne** |
| Windows | partielle | Non | Oui (sockets) | Non |
| Usage | scripts simples | serveurs multi-threads Unix | boucles `selectors` | services `asyncio` |

| Terminer un processus | Effet | Capturable |
|---|---|---|
| `SIGTERM` / `terminate()` | demande polie | oui |
| `SIGINT` | interruption clavier | oui |
| `SIGKILL` / `kill()` | arrêt immédiat | **non** |
| Windows `terminate()`/`kill()` | `TerminateProcess` | **non** |

### Références officielles

**Références** : https://docs.python.org/3/library/signal.html · https://man7.org/linux/man-pages/man7/signal.7.html · https://docs.python.org/3/library/faulthandler.html · PEP 475 (relance des appels système interrompus)
