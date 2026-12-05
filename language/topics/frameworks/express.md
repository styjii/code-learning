# Avant de commencer : comment utiliser ce cours

*Guide complet d'Express.js pour débutants, de la première route à la mise en production : Express 5 et Node.js 20 ou plus récent*

Ce cours explique Express.js depuis zéro. Il suppose que vous savez écrire un peu de JavaScript (variables, fonctions, objets, tableaux). Tout le reste (HTTP, serveur, API, base de données, sécurité, déploiement) est expliqué pas à pas.

Version de référence : **Express 5** (la version actuelle) avec **Node.js 20 ou plus récent**. Les différences avec Express 4 sont indiquées au fil du cours et regroupées dans la section « Migrer d'Express 4 vers Express 5 ».

Convention de lecture des exemples de code :

- Les exemples utilisent les modules ES (`import ... from ...`). Pour cela, le fichier `package.json` contient `"type": "module"`.
- Les noms de code (variables, fonctions, fichiers) sont en anglais, les commentaires en français.
- `console.log` affiche un résultat normal, `console.error` signale une erreur.
- Un exemple marqué « fichier complet » peut être copié tel quel dans un fichier et lancé avec `node`. Un exemple marqué « fragment » est une portion à insérer dans un fichier qui contient déjà `import express from 'express'` et `const app = express()`.

## Plan du cours et dépendances entre les chapitres

Les chapitres se suivent dans un ordre précis : un chapitre s'appuie sur les notions des précédents, et le cours renvoie vers les sections concernées plutôt que de répéter les explications.

```mermaid
flowchart TD
    A["Bases du Web et HTTP"] --> B["Installation et premier serveur"]
    B --> C["Cycle d'une requête dans Express"]
    C --> D["Routage"]
    C --> E["Middlewares"]
    D --> F["Objets req et res"]
    E --> F
    F --> G["Corps de requête, fichiers statiques, formulaires"]
    G --> H["Erreurs et validation"]
    H --> I["API REST et architecture"]
    I --> J["Cookies, sessions, authentification"]
    J --> K["Bases de données"]
    K --> L["CORS, journalisation, sécurité, performance"]
    L --> M["Tests, temps réel, TypeScript"]
    M --> N["Production et migration"]
    N --> O["Projet complet"]
```

Les remarques qui comptent vraiment (risque de sécurité, erreur très fréquente, comportement surprenant) sont présentées dans des blocs de citation commençant par un mot-clé (« Attention », « Important », « Version »). Les autres précisions restent dans le texte.

Pour tirer le meilleur parti du cours, tapez les exemples au lieu de les copier, modifiez-les volontairement pour provoquer des erreurs (retirer un `next()`, inverser deux routes), et observez le résultat avec `curl -i`. Comprendre pourquoi un code échoue est la façon la plus rapide d'apprendre.

---

# Qu'est-ce qu'Express.js ?

## Le problème que résout Express

Node.js sait créer un serveur web grâce à son module intégré `node:http`. Voici un serveur qui répond « Bonjour » avec Node seul :

```js
// fichier complet : server-natif.js
import http from 'node:http';

const server = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'text/plain; charset=utf-8' });
  res.end('Bonjour');
});

server.listen(3000, () => {
  console.log('Serveur natif sur http://localhost:3000');
});
```

Ce code fonctionne, mais il devient vite pénible dès que l'application grandit. Avec Node seul, vous devez écrire vous-même :

- le **découpage de l'URL** pour savoir quelle page est demandée ;
- le **tri selon la méthode** (GET, POST, etc.) ;
- la **lecture du corps** d'une requête (JSON, formulaire) ;
- l'envoi de **fichiers**, de **cookies**, de **redirections** ;
- la **gestion des erreurs**.

Express est une bibliothèque qui fournit tout cela de façon simple. Le même serveur avec Express :

```js
// fichier complet : server-express.js
import express from 'express';

const app = express();

app.get('/', (req, res) => {
  res.send('Bonjour');
});

app.listen(3000, () => {
  console.log('Serveur Express sur http://localhost:3000');
});
```

## Définition

Express est un **framework web minimaliste** pour Node.js. Il apporte quatre choses principales :

1. un **système de routage** : associer une URL et une méthode HTTP à une fonction ;
2. un **système de middlewares** : une chaîne de fonctions qui traitent la requête l'une après l'autre ;
3. des **outils pratiques** sur les objets requête et réponse (`res.json()`, `res.redirect()`, `req.params`, etc.) ;
4. un **mécanisme de gestion d'erreurs** centralisé.

Express est dit « minimaliste » car il n'impose ni base de données, ni structure de dossiers, ni moteur d'affichage. Vous choisissez vos outils.

## Express au-dessus de Node.js

Express ne remplace pas `node:http`, il s'appuie dessus. L'objet `app` retourné par `express()` est une **fonction** à deux paramètres `(req, res)`. C'est exactement la forme attendue par `http.createServer` : on dit que `app` est un *request listener* (écouteur de requêtes). Les deux programmes suivants sont équivalents :

```js
// fichier complet : app-listen.js
import express from 'express';

const app = express();
app.get('/', (req, res) => res.send('Bonjour'));

// Écriture habituelle : app.listen crée le serveur HTTP pour vous
app.listen(3000);
```

```js
// fichier complet : app-createserver.js
import http from 'node:http';
import express from 'express';

const app = express();
app.get('/', (req, res) => res.send('Bonjour'));

// Écriture explicite : on crée soi-même le serveur HTTP de Node
const server = http.createServer(app);
server.listen(3000);
```

La seconde forme est indispensable dès qu'un autre composant doit partager le même serveur (WebSocket, section « Temps réel : SSE et WebSocket ») ou quand on veut configurer le serveur HTTPS de Node (section « HTTPS »).

```mermaid
flowchart TD
    A["Connexion TCP sur le port 3000"] --> B["Serveur http de Node : analyse la requête HTTP"]
    B --> C["Objets IncomingMessage et ServerResponse"]
    C --> D["Application Express : app(req, res)"]
    D --> E["Express enrichit req et res"]
    E --> F["Middlewares et routes"]
```

Express **enrichit** les objets natifs de Node sans les remplacer. `req` reste une instance de `http.IncomingMessage` et `res` une instance de `http.ServerResponse` : toutes les méthodes natives (`res.writeHead`, `res.write`, `req.on`, `req.socket`) fonctionnent toujours. Express y ajoute des commodités (`res.json`, `req.params`, `res.redirect`, etc.). Cette relation explique pourquoi la documentation de Node reste valable pour tout ce qui concerne les flux, les événements et les en-têtes bas niveau.

> **Important.** Express n'est pas un serveur : c'est une fonction qui traite des requêtes. Le serveur, c'est `node:http`. Retenir cela évite beaucoup de confusions (par exemple sur la valeur de retour de `app.listen`, qui est un `http.Server`).

## Ce que l'on construit avec Express

- des **API REST** (le cas le plus fréquent) consommées par une application React, Angular, Vue ou mobile ;
- des **sites web classiques** qui génèrent du HTML côté serveur ;
- des **serveurs de fichiers**, des **proxys**, des **passerelles** ;
- le **back-end** d'applications temps réel (avec WebSocket).

## Express dans l'écosystème Node.js

Express est le framework web le plus répandu de Node.js, mais ce n'est pas le seul. Les situer permet de comprendre les choix de conception d'Express.

| Outil | Positionnement |
|-------|----------------|
| Express | Minimaliste, très répandu, immense écosystème de middlewares, aucune imposition d'architecture |
| Fastify | Orienté performance, validation par schéma JSON intégrée, système de plugins |
| Koa | Créé par l'équipe d'origine d'Express, noyau très réduit, middlewares conçus autour de `async/await` |
| Hono | Très léger, fondé sur les API Web standard (`Request`, `Response`), exécutable sur plusieurs environnements |
| NestJS | Framework structuré (TypeScript, injection de dépendances, décorateurs) qui s'exécute au-dessus d'Express ou de Fastify |

Express reste un excellent choix pour apprendre le développement backend : ses concepts (routage, middlewares, gestion d'erreurs) se retrouvent, sous d'autres formes, dans presque tous les autres frameworks.

## Express 5

Express 5 est la version stable actuelle. Elle exige Node.js 18 minimum (Node 20 ou plus est recommandé). Ses principaux apports :

- les **erreurs dans les fonctions asynchrones** sont transmises automatiquement au gestionnaire d'erreurs ;
- une **nouvelle syntaxe des chemins** (plus sûre) ;
- le nettoyage de méthodes obsolètes.

Si vous trouvez des tutoriels anciens (Express 4), la plupart des idées restent valables ; seuls quelques détails changent (section « Migrer d'Express 4 vers Express 5 »).

> **Version.** Depuis 2025, `npm install express` installe la version 5. Les projets existants et de nombreux tutoriels utilisent encore Express 4 : lorsque vous lisez un exemple, vérifiez la version de `express` dans le `package.json` avant de le recopier. Les différences sont regroupées dans la section « Migrer d'Express 4 vers Express 5 ».

---

# Les bases du Web nécessaires

Avant Express, il faut comprendre ce qu'est une requête HTTP. C'est la matière première de tout le cours.

## Le modèle client-serveur

Un **client** (navigateur, application mobile, outil comme Postman ou `curl`) envoie une **requête** à un **serveur**. Le serveur la traite et renvoie une **réponse**. Ensuite l'échange est terminé : HTTP est un protocole « sans état » (le serveur ne se souvient pas, par défaut, de la requête précédente).

```mermaid
sequenceDiagram
    participant C as Client (navigateur)
    participant S as Serveur Express
    C->>S: Requête HTTP (GET /produits)
    S->>S: Traitement (routes, middlewares, base de données)
    S-->>C: Réponse HTTP (200 OK + JSON)
```

## De la connexion réseau à votre code

HTTP circule au-dessus de TCP. Avant que votre première ligne de code s'exécute, plusieurs étapes ont déjà eu lieu.

```mermaid
flowchart LR
    A["Navigateur"] -->|"connexion TCP vers le port 3000"| B["Système d'exploitation"]
    B --> C["Processus Node.js"]
    C --> D["Analyseur HTTP de Node"]
    D -->|"événement request"| E["Application Express"]
```

1. Le client ouvre une connexion TCP vers l'adresse et le port du serveur.
2. Le système d'exploitation transmet les octets reçus au processus Node qui écoute sur ce port.
3. Node analyse le texte HTTP (ligne de requête, en-têtes) et crée les objets `req` et `res`.
4. Node déclenche l'événement `request` du serveur : c'est ici qu'Express prend la main.

Une même connexion TCP peut transporter plusieurs requêtes successives (connexion persistante, *keep-alive*). Cela a des conséquences sur l'arrêt propre du serveur (section « Arrêt propre (graceful shutdown) »).

## Anatomie d'une requête HTTP

Une requête contient :

- une **méthode** : l'action demandée ;
- une **URL** (chemin + éventuelle chaîne de requête) ;
- des **en-têtes** (headers) : métadonnées ;
- un **corps** (body) : optionnel, utilisé pour envoyer des données.

Exemple brut :

```http
POST /users?notify=true HTTP/1.1
Host: localhost:3000
Content-Type: application/json
Authorization: Bearer abc123

{"name": "Awa", "email": "awa@example.com"}
```

## Les méthodes HTTP

| Méthode | Rôle habituel | Corps ? | Idempotente ? |
|---------|---------------|---------|----------------|
| GET | Lire une ressource | non | oui |
| POST | Créer une ressource | oui | non |
| PUT | Remplacer entièrement une ressource | oui | oui |
| PATCH | Modifier partiellement une ressource | oui | non (selon le cas) |
| DELETE | Supprimer une ressource | rarement | oui |
| HEAD | Comme GET mais sans corps de réponse | non | oui |
| OPTIONS | Demander les options autorisées (utilisé par CORS) | non | oui |

« Idempotente » veut dire : répéter la même requête plusieurs fois a le même effet que la faire une seule fois.

Il ne faut pas confondre deux propriétés :

- une méthode est **sûre** si elle ne doit pas modifier l'état du serveur (`GET`, `HEAD`, `OPTIONS`). Les navigateurs, moteurs de recherche et extensions de préchargement peuvent les envoyer sans demander l'avis de l'utilisateur : une route `GET /delete-account` est donc une faute de conception grave ;
- une méthode est **idempotente** si la répéter produit le même état final. L'idempotence concerne l'état du serveur, pas le code de réponse : un second `DELETE /users/5` renvoie souvent 404, mais l'état reste « l'utilisateur 5 n'existe pas ».

L'idempotence a une conséquence pratique : un client (ou un proxy) peut rejouer sans risque une requête `PUT` ou `DELETE` après une coupure réseau, alors qu'un `POST` rejoué peut créer deux ressources.

## Les codes de statut

La réponse contient un **code de statut** à trois chiffres qui résume le résultat.

| Famille | Signification | Codes fréquents |
|---------|---------------|-----------------|
| 1xx | Information | 101 (changement de protocole) |
| 2xx | Succès | 200 OK, 201 Created, 204 No Content |
| 3xx | Redirection | 301 Moved Permanently, 302 Found, 304 Not Modified |
| 4xx | Erreur du client | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Unprocessable Content, 429 Too Many Requests |
| 5xx | Erreur du serveur | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable |

Retenez la règle : **4xx = le client a fait une erreur, 5xx = le serveur a un problème.**

Deux codes n'ont **jamais de corps** : `204 No Content` et `304 Not Modified`. Les redirections (3xx) s'accompagnent d'un en-tête `Location`. Le choix précis du code d'erreur est détaillé dans la section « Les statuts d'erreur à utiliser ».

## Les en-têtes importants

| En-tête | Sens |
|---------|------|
| `Content-Type` | Format du corps (`application/json`, `text/html`, etc.) |
| `Accept` | Formats que le client accepte en réponse |
| `Authorization` | Informations d'identification (jeton, mot de passe) |
| `Cookie` / `Set-Cookie` | Envoi et réception de cookies |
| `User-Agent` | Identifie le client |
| `Cache-Control` | Règles de mise en cache |
| `Location` | URL cible d'une redirection |

Quelques en-têtes complémentaires rencontrés plus loin dans le cours :

| En-tête | Sens | Section concernée |
|---------|------|-------------------|
| `Content-Length` | Taille du corps en octets | Analyse du corps, limites |
| `ETag` / `If-None-Match` | Empreinte d'une réponse et revalidation par le client | Cache HTTP |
| `Origin` | Origine de la page qui émet la requête | CORS |
| `Vary` | En-têtes de requête dont dépend la réponse | CORS, cache |
| `Retry-After` | Délai avant de réessayer (429, 503) | Limitation de débit |
| `X-Forwarded-For` | Adresse du client d'origine derrière un proxy | `trust proxy` |

Les en-têtes envoyés par le client sont des données **non fiables** : n'importe quel client peut écrire n'importe quoi dans `User-Agent` ou `X-Forwarded-For`.

## Les URL

Une URL se compose ainsi :

```text
https://api.example.com:3000/users/42?sort=name&page=2#section
\___/   \_____________/ \__/ \_______/ \______________/ \_____/
schéma      hôte        port   chemin   chaîne de requête fragment
```

- Le **chemin** (`/users/42`) désigne la ressource.
- La **chaîne de requête** (`?sort=name&page=2`) transmet des paramètres optionnels.
- Le **fragment** (`#section`) n'est jamais envoyé au serveur.

Les caractères spéciaux d'une URL sont encodés avec le **pourcentage** : un espace devient `%20`, `é` devient `%C3%A9`. Côté navigateur, `encodeURIComponent('a b/é')` produit l'encodage d'une valeur à insérer dans une URL. Express **décode** automatiquement les valeurs de `req.params` : pour `/users/Awa%20Diop`, `req.params.id` vaut `'Awa Diop'`. Un encodage invalide (par exemple `%E0%A4%A`) provoque une erreur 400 générée par Express.

## Les formats d'échange

- **JSON** : le format standard des API. Exemple : `{"id": 1, "name": "Awa"}`.
- **HTML** : pour les pages web.
- **Formulaire** (`application/x-www-form-urlencoded`) : `name=Awa&age=20`.
- **Multipart** (`multipart/form-data`) : formulaires avec fichiers.

---

# Installation et premier serveur

## Prérequis

Vérifiez que Node.js et npm sont installés :

```bash
node --version
npm --version
```

Si Node n'est pas installé, téléchargez la version LTS sur le site officiel nodejs.org.

## Créer le projet

```bash
mkdir mon-api
cd mon-api
npm init -y
npm install express
```

- `npm init -y` crée un fichier `package.json` avec des valeurs par défaut.
- `npm install express` télécharge Express dans le dossier `node_modules` et l'ajoute aux dépendances.

Ouvrez `package.json` et ajoutez `"type": "module"` pour utiliser la syntaxe `import` :

```json
{
  "name": "mon-api",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "start": "node app.js",
    "dev": "node --watch app.js"
  },
  "dependencies": {
    "express": "^5.1.0"
  }
}
```

- `npm start` lance le serveur normalement.
- `npm run dev` le lance avec `--watch` : Node **redémarre automatiquement** à chaque modification d'un fichier (disponible depuis Node 18.11). Vous n'avez pas besoin de `nodemon`.

## Comprendre `package.json` et les dépendances

Le fichier `package.json` décrit votre projet. Trois notions reviennent constamment.

**Dépendances et dépendances de développement.** `npm install express` ajoute Express dans `dependencies` (nécessaire en production). `npm install --save-dev supertest` ajoute un paquet dans `devDependencies` (outils de test, compilateur, etc., inutiles une fois l'application déployée).

**Numéros de version (semver).** Une version s'écrit `majeure.mineure.correctif`. La notation `^5.1.0` signifie « toute version 5.x.y supérieure ou égale à 5.1.0 » : les changements incompatibles ne surviennent qu'au changement de version majeure.

**Le fichier `package-lock.json`.** Il fige les versions exactes de **toutes** les dépendances (y compris indirectes). Il doit être versionné avec Git. En déploiement, utilisez `npm ci` (installation exacte d'après le fichier de verrouillage, échec en cas d'incohérence) plutôt que `npm install`.

```json
{
  "engines": {
    "node": ">=20"
  }
}
```

Le champ `engines` documente la version de Node requise et permet aux plateformes d'hébergement de choisir un environnement adapté.

Fichier `.gitignore` minimal à créer dès le départ :

```text
node_modules
.env
```

Pour connaître la version installée : `npm ls express`.

## Modules ES et CommonJS

Node connaît deux systèmes de modules. Ce cours utilise les **modules ES** (`import` / `export`), activés par `"type": "module"` dans `package.json`. Les anciens tutoriels utilisent **CommonJS** (`require` / `module.exports`).

| Sujet | Modules ES | CommonJS |
|-------|------------|----------|
| Importer Express | `import express from 'express'` | `const express = require('express')` |
| Exporter | `export default router` | `module.exports = router` |
| Extension dans les chemins relatifs | **Obligatoire** : `'./routes/users.js'` | Facultative |
| Importer un dossier (`'./routes'`) | Impossible : écrire `'./routes/index.js'` | Possible |
| `__dirname`, `__filename` | Absents (`import.meta.dirname`) | Disponibles |
| `await` au niveau supérieur | Possible | Impossible |

L'oubli de l'extension `.js` dans un import relatif est l'erreur la plus fréquente après le passage aux modules ES : Node signale `ERR_MODULE_NOT_FOUND`.

## Le premier serveur

```js
// fichier complet : app.js
import express from 'express';

const app = express();
const PORT = 3000;

app.get('/', (req, res) => {
  res.send('Bienvenue sur mon premier serveur Express');
});

app.listen(PORT, (error) => {
  if (error) {
    console.error('Impossible de démarrer le serveur :', error.message);
    return;
  }
  console.log(`Serveur démarré sur http://localhost:${PORT}`);
});
```

Lancez `npm run dev`, puis ouvrez `http://localhost:3000` dans votre navigateur.

## Explication ligne par ligne

1. `import express from 'express'` charge la bibliothèque. `express` est une **fonction**.
2. `const app = express()` crée une **application Express**. `app` est l'objet central : on y déclare les routes, les middlewares et les réglages.
3. `app.get('/', handler)` déclare : « quand une requête **GET** arrive sur **/**, exécute cette fonction ».
4. `(req, res) => {...}` est le **gestionnaire** (handler). Il reçoit `req` (la requête) et `res` (la réponse).
5. `res.send(...)` envoie la réponse et termine l'échange.
6. `app.listen(PORT, callback)` démarre l'écoute des connexions sur le port 3000. Le callback est appelé quand le serveur est prêt, avec une erreur éventuelle (Express 5).

## Tester avec autre chose qu'un navigateur

Un navigateur ne sait envoyer facilement que des requêtes GET. Pour tester POST, PUT, DELETE, utilisez :

- **curl** (en ligne de commande) ;
- **Postman**, **Insomnia**, **Bruno** (applications graphiques) ;
- l'extension **REST Client** de VS Code.

Exemples avec curl :

```bash
curl http://localhost:3000/
curl -X POST http://localhost:3000/users -H "Content-Type: application/json" -d '{"name":"Awa"}'
curl -i http://localhost:3000/        # -i affiche aussi les en-têtes de la réponse
```

## Le port et l'écoute

Un **port** est un numéro (0 à 65535) qui identifie un service sur une machine. Plusieurs programmes ne peuvent pas écouter le même port. Si vous voyez l'erreur `EADDRINUSE`, le port est déjà utilisé : changez de port ou arrêtez l'autre programme.

En pratique, on lit le port depuis une variable d'environnement avec une valeur par défaut :

```js
const PORT = process.env.PORT || 3000;
```

Le callback de `app.listen` reçoit en Express 5 l'erreur éventuelle de démarrage, par exemple `EADDRINUSE` :

```js
// fragment
app.listen(PORT, (error) => {
  if (error) {
    console.error(error.code === 'EADDRINUSE'
      ? `Le port ${PORT} est déjà utilisé`
      : `Démarrage impossible : ${error.message}`);
    process.exit(1); // inutile de continuer sans serveur
  }
  console.log(`Serveur prêt sur le port ${PORT}`);
});
```

## Écouter sur le réseau local

Par défaut, `app.listen(3000)` accepte les connexions de toutes les interfaces réseau. Pour tester depuis un téléphone sur le même Wi-Fi, utilisez l'adresse IP de votre ordinateur (par exemple `http://192.168.1.20:3000`). Pour limiter l'accès à votre machine seule :

```js
app.listen(3000, '127.0.0.1', () => {
  console.log('Accessible uniquement depuis cette machine');
});
```

---

# Comment Express traite une requête

Comprendre ce schéma rend tout le reste du cours évident.

```mermaid
flowchart LR
    A[Requête entrante] --> B[Middleware 1]
    B --> C[Middleware 2]
    C --> D{Une route correspond ?}
    D -- oui --> E[Gestionnaire de route]
    D -- non --> F[Middleware 404]
    E --> G[Réponse envoyée]
    F --> G
    B -. erreur .-> H[Middleware d'erreur]
    C -. erreur .-> H
    E -. erreur .-> H
    H --> G
```

Le principe :

1. La requête entre dans l'application.
2. Express parcourt, **dans l'ordre de déclaration**, les middlewares et les routes.
3. Chacun peut soit **répondre** (ce qui arrête la chaîne), soit **passer la main** au suivant avec `next()`.
4. Si une erreur survient, Express saute directement aux **middlewares d'erreur**.

Une règle essentielle : **l'ordre dans lequel vous écrivez le code compte.**

```js
// fichier complet : ordre.js
import express from 'express';

const app = express();

app.get('/test', (req, res) => {
  res.send('Premier gestionnaire');
});

app.get('/test', (req, res) => {
  // Ne sera jamais exécuté : le premier a déjà répondu
  res.send('Second gestionnaire');
});

app.listen(3000, () => console.log('http://localhost:3000/test'));
```

## La pile de routage en détail

Schématiquement, une application Express (et chaque `Router`) possède une **pile** : une liste ordonnée d'entrées. Dans l'implémentation, chaque entrée est appelée *layer* ; elle associe un chemin à une fonction.

- `app.use(chemin, fn)` ajoute une entrée qui correspond à tout chemin **commençant par** `chemin`.
- `app.get(chemin, fn1, fn2)` ajoute une entrée associée à un objet **route** qui possède sa propre mini-pile (`fn1`, `fn2`) et ne répond qu'à la méthode GET.
- `next()` indique à Express : « passe à l'entrée suivante de la pile ».

```mermaid
flowchart TD
    A["Requête : GET /users/7"] --> B["Entrée 1 : app.use(journal)"]
    B -->|"next()"| C["Entrée 2 : app.use(express.json())"]
    C -->|"next()"| D{"Entrée 3 : route GET /users/:id ?"}
    D -->|"chemin et méthode correspondent"| E["Gestionnaires de la route, dans l'ordre"]
    D -->|"sinon"| F["Entrée suivante de la pile"]
    F -->|"plus d'entrée"| G["Gestionnaire final : 404 par défaut"]
    E -->|"res.json(...)"| H["Réponse envoyée : la chaîne s'arrête"]
```

Trois conséquences à retenir :

1. **L'ordre de déclaration est l'ordre d'évaluation.** Il n'existe aucune notion de priorité ou de « route la plus précise ».
2. **Une requête qui épuise la pile** sans réponse reçoit la réponse 404 par défaut d'Express.
3. **Les erreurs suivent un autre chemin** : après `next(error)` ou un `throw`, Express ignore les entrées normales et cherche la prochaine fonction à **quatre** paramètres (section « La gestion des erreurs »).

Express répond aussi automatiquement à certaines requêtes : un `HEAD` est traité par la route `GET` correspondante (le corps est supprimé), et un `OPTIONS` reçoit une réponse avec l'en-tête `Allow` listant les méthodes disponibles pour ce chemin (section « Le cas de HEAD, OPTIONS et du statut 405 »).

## Ce qu'Express ajoute à `req` et `res`

Au début de chaque requête, Express applique ses extensions aux objets natifs de Node. Le script suivant le démontre :

```js
// fichier complet : prototypes.js
import express from 'express';
import http from 'node:http';

const app = express();

app.get('/', (req, res) => {
  console.log(req instanceof http.IncomingMessage); // true : req reste un objet natif de Node
  console.log(res instanceof http.ServerResponse);  // true
  console.log(req.app === app);                     // true : accès à l'application depuis req
  console.log(res.req === req);                     // true : liens croisés entre req et res
  res.send('ok');
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

`req.app` permet à un middleware d'accéder aux réglages de l'application (`req.app.get('env')`) sans importer `app`, ce qui évite des dépendances circulaires entre fichiers.

## Le cycle de vie complet d'une requête

```mermaid
sequenceDiagram
    participant C as Client
    participant E as Express
    participant H as Gestionnaire
    C->>E: Requête
    E->>H: Middlewares puis route
    H-->>E: res.json(...) ou res.end()
    E-->>C: Réponse (début de l'envoi)
    Note over E,C: Événement finish de res : réponse entièrement transmise
    Note over E,C: Événement close de res : échange terminé ou connexion perdue
```

Deux événements de `res` permettent d'agir **après** l'envoi de la réponse (mesure de durée, journalisation) : `finish` (la réponse a été transmise au système d'exploitation) et `close` (l'échange est terminé, y compris si le client a coupé la connexion avant la fin). Un exemple d'utilisation est donné dans la section « Le code situé après `next()` ».

---

# Le routage (routing)

Une **route** associe trois choses : une méthode HTTP, un chemin, et une fonction à exécuter.

```text
app.METHOD(PATH, HANDLER)
```

## Les méthodes de routage

```js
// fichier complet : routes-base.js
import express from 'express';

const app = express();

app.get('/books', (req, res) => res.send('Liste des livres'));
app.post('/books', (req, res) => res.send('Créer un livre'));
app.put('/books/1', (req, res) => res.send('Remplacer le livre 1'));
app.patch('/books/1', (req, res) => res.send('Modifier le livre 1'));
app.delete('/books/1', (req, res) => res.send('Supprimer le livre 1'));

app.listen(3000, () => console.log('http://localhost:3000'));
```

Express fournit une méthode par verbe HTTP : `get`, `post`, `put`, `patch`, `delete`, `head`, `options`, etc.

## `app.all` : toutes les méthodes

`app.all` réagit à **toutes** les méthodes pour un chemin. C'est utile pour appliquer un traitement commun.

```js
app.all('/secret', (req, res, next) => {
  console.log(`Accès à /secret avec la méthode ${req.method}`);
  next(); // passe à la route suivante
});
```

## Les paramètres de route

Un **paramètre de route** est une partie variable de l'URL, notée avec deux-points.

```js
// fichier complet : params.js
import express from 'express';

const app = express();

app.get('/users/:id', (req, res) => {
  console.log(req.params); // { id: '42' } pour /users/42
  res.send(`Utilisateur numéro ${req.params.id}`);
});

app.get('/users/:userId/posts/:postId', (req, res) => {
  const { userId, postId } = req.params;
  res.json({ userId, postId });
});

app.listen(3000, () => console.log('http://localhost:3000/users/42'));
```

Points importants :

- Les valeurs de `req.params` sont **toujours des chaînes de caractères**. Pour obtenir un nombre : `Number(req.params.id)`.
- Un nom de paramètre peut contenir lettres, chiffres et `_`.
- Le paramètre correspond à **un seul segment** (il ne traverse pas les `/`).

## L'ordre des routes et la spécificité

Express choisit la **première** route qui correspond, pas la plus précise. Deux routes qui se recouvrent doivent donc être déclarées de la plus précise à la plus générale.

```js
// fichier complet : ordre-routes.js
import express from 'express';

const app = express();

// MAUVAIS ordre : '/users/new' est capturé par '/users/:id' avec id = 'new'
// app.get('/users/:id', (req, res) => res.send(`Utilisateur ${req.params.id}`));
// app.get('/users/new', (req, res) => res.send('Formulaire de création'));

// BON ordre : la route précise d'abord
app.get('/users/new', (req, res) => res.send('Formulaire de création'));
app.get('/users/:id', (req, res) => res.send(`Utilisateur ${req.params.id}`));

app.listen(3000, () => console.log('http://localhost:3000/users/new'));
```

Il est possible de rattacher plusieurs chemins à un même gestionnaire en passant un **tableau** :

```js
// fragment
app.get(['/home', '/accueil'], (req, res) => res.send('Accueil'));
```

La comparaison des chemins ignore la casse et le `/` final par défaut (`/Users/` correspond à `/users`). Les réglages `case sensitive routing` et `strict routing` (section « Les réglages prédéfinis ») modifient ce comportement.

## Paramètres optionnels et jokers (syntaxe Express 5)

Express 5 utilise la bibliothèque `path-to-regexp` version 8. La syntaxe change par rapport à Express 4 :

| Besoin | Syntaxe Express 5 | Exemple |
|--------|-------------------|---------|
| Segment optionnel | accolades `{...}` | `/users{/:id}` accepte `/users` et `/users/5` |
| Joker (n'importe quoi) | joker **nommé** `*nom` | `/files/*path` |
| Joker incluant la racine | `{*nom}` | `/{*splat}` |
| Plusieurs valeurs | résultat en tableau | `req.params.path` vaut `['a','b']` pour `/files/a/b` |

```js
// fragment
app.get('/users{/:id}', (req, res) => {
  res.send(req.params.id ? `Utilisateur ${req.params.id}` : 'Tous les utilisateurs');
});

app.get('/files/*path', (req, res) => {
  // pour /files/docs/cv.pdf : req.params.path vaut ['docs', 'cv.pdf']
  res.json({ segments: req.params.path });
});
```

Les caractères `?`, `+`, `*`, `()`, `[]` et `!` sont désormais **réservés** dans les chaînes de chemin : ils n'ont plus leur ancien rôle d'expression régulière, et leur usage tel quel provoque une erreur au moment de l'enregistrement de la route (au démarrage, pas à la première requête). C'est le cas, par exemple, de `'/:id(\\d+)'` ou de `'/users/:id?'`. Pour une règle plus fine, utilisez une **expression régulière JavaScript** (section suivante), un tableau de chemins, ou validez la valeur dans le gestionnaire.

## Routes avec expressions régulières

Un chemin peut être un objet `RegExp`.

```js
// fragment : accepte /order/123 (chiffres seulement)
app.get(/^\/order\/(\d+)$/, (req, res) => {
  res.send(`Commande ${req.params[0]}`);
});
```

Les groupes capturés sont disponibles dans `req.params[0]`, `req.params[1]`, etc.

## Valider un paramètre avec `app.param`

`app.param` exécute une fonction chaque fois qu'un paramètre de ce nom apparaît dans une route. C'est pratique pour charger une donnée ou valider un format une seule fois.

```js
// fichier complet : app-param.js
import express from 'express';

const app = express();

app.param('id', (req, res, next, value) => {
  if (!/^\d+$/.test(value)) {
    return res.status(400).json({ error: 'id doit être un nombre entier' });
  }
  req.userId = Number(value);
  next();
});

app.get('/users/:id', (req, res) => {
  res.json({ id: req.userId });
});

app.listen(3000, () => console.log('http://localhost:3000/users/5'));
```

Précisions sur le fonctionnement de `app.param` :

- la fonction n'est appelée **qu'une fois par cycle requête-réponse**, même si le paramètre apparaît dans plusieurs routes qui correspondent ;
- elle est **locale** à l'application ou au routeur sur lesquels elle est définie : un routeur monté ne l'hérite pas (utilisez `router.param` sur chaque routeur) ;
- en Express 5, l'ancienne forme `app.param(fonction)` (un seul argument fonction) est supprimée ;
- pour une validation plus riche (Zod), préférez un middleware de validation (section « Valider les données reçues »).

## Plusieurs gestionnaires pour une même route

Une route peut recevoir **plusieurs fonctions** (ou un tableau de fonctions). Chaque fonction appelle `next()` pour passer à la suivante.

```js
// fragment
const checkAge = (req, res, next) => {
  const age = Number(req.query.age);
  if (Number.isNaN(age) || age < 18) {
    return res.status(403).send('Réservé aux adultes');
  }
  next();
};

const sayWelcome = (req, res) => {
  res.send('Bienvenue');
};

app.get('/adult', checkAge, sayWelcome);
// équivalent : app.get('/adult', [checkAge, sayWelcome]);
```

## `app.route` : regrouper les méthodes d'un même chemin

Pour éviter de répéter le chemin :

```js
// fragment
app.route('/books')
  .get((req, res) => res.send('Liste des livres'))
  .post((req, res) => res.send('Créer un livre'));

app.route('/books/:id')
  .get((req, res) => res.send(`Livre ${req.params.id}`))
  .put((req, res) => res.send(`Remplacer ${req.params.id}`))
  .delete((req, res) => res.send(`Supprimer ${req.params.id}`));
```

## Le routeur `express.Router`

Quand l'application grossit, mettre toutes les routes dans un seul fichier devient illisible. `express.Router()` crée un **mini-application** qui ne contient que des routes et des middlewares. On la branche ensuite sur un préfixe.

```js
// fichier : routes/users.js
import { Router } from 'express';

const router = Router();

router.get('/', (req, res) => res.json([{ id: 1, name: 'Awa' }]));
router.get('/:id', (req, res) => res.json({ id: Number(req.params.id) }));
router.post('/', (req, res) => res.status(201).json({ message: 'Utilisateur créé' }));

export default router;
```

```js
// fichier : app.js
import express from 'express';
import usersRouter from './routes/users.js';

const app = express();

app.use('/users', usersRouter); // toutes les routes du routeur sont préfixées par /users

app.listen(3000, () => console.log('http://localhost:3000/users'));
```

Résultat :

| Requête | Route exécutée |
|---------|----------------|
| `GET /users` | `router.get('/')` |
| `GET /users/7` | `router.get('/:id')` |
| `POST /users` | `router.post('/')` |

### Les paramètres dans le préfixe d'un routeur

Par défaut, un routeur ne voit pas les paramètres définis dans le préfixe. L'option `mergeParams` corrige cela :

```js
// fichier : routes/posts.js
import { Router } from 'express';

const router = Router({ mergeParams: true });

router.get('/', (req, res) => {
  res.json({ userId: req.params.userId, posts: [] });
});

export default router;
```

```js
// dans app.js
import postsRouter from './routes/posts.js';
app.use('/users/:userId/posts', postsRouter);
```

### Options de `Router`

| Option | Défaut | Rôle |
|--------|--------|------|
| `caseSensitive` | `false` | `/Users` et `/users` sont différents si `true` |
| `strict` | `false` | `/users` et `/users/` sont différents si `true` |
| `mergeParams` | `false` | Hérite des paramètres du routeur parent |

### Imbriquer des routeurs et comprendre `req.baseUrl`

Un routeur peut contenir d'autres routeurs. Chaque niveau retire son préfixe de `req.url` et l'ajoute à `req.baseUrl`.

```mermaid
flowchart TD
    A["app"] -->|"use('/api')"| B["apiRouter"]
    B -->|"use('/users')"| C["usersRouter"]
    C --> D["GET / : liste"]
    C --> E["GET /:id : détail"]
    B -->|"use('/posts')"| F["postsRouter"]
```

```js
// fichier : routes/api.js
import { Router } from 'express';
import usersRouter from './users.js';
import postsRouter from './posts.js';

const apiRouter = Router();

apiRouter.use((req, res, next) => {
  // middleware propre à ce routeur : ne s'exécute que pour /api/...
  res.set('X-Api-Version', '1');
  next();
});
apiRouter.use('/users', usersRouter);
apiRouter.use('/posts', postsRouter);

export default apiRouter;
```

Pour `GET /api/users/7?x=1`, dans le gestionnaire `GET /:id` de `usersRouter` :

| Propriété | Valeur |
|-----------|--------|
| `req.originalUrl` | `/api/users/7?x=1` |
| `req.baseUrl` | `/api/users` |
| `req.path` | `/7` |
| `req.url` | `/7?x=1` |

Pour construire un lien complet, utilisez `req.baseUrl + req.path` ou `req.originalUrl` ; n'utilisez jamais `req.url` seul, qui dépend de l'endroit où le middleware est monté.

## Le cas de HEAD, OPTIONS et du statut 405

Express applique trois règles automatiques :

- une requête `HEAD` est traitée par la route `GET` du même chemin, sans envoyer le corps ;
- une requête `OPTIONS` reçoit une réponse avec l'en-tête `Allow` listant les méthodes définies pour ce chemin ;
- une méthode **non définie** pour un chemin existant donne un **404**, et non le 405 (Method Not Allowed) que prévoit le protocole.

Pour renvoyer un 405 conforme, ajoutez un gestionnaire `all` **après** les méthodes prévues. Attention : `all` correspond aussi à `OPTIONS`, qui n'est alors plus traité automatiquement par Express ; il faut donc le gérer explicitement.

```js
// fragment
const ALLOWED = 'GET, POST, HEAD, OPTIONS';

app.route('/books')
  .get((req, res) => res.json([]))
  .post((req, res) => res.status(201).json({ id: 1 }))
  .all((req, res) => {
    // atteint uniquement par les méthodes non gérées ci-dessus (HEAD est pris en charge par get)
    res.set('Allow', ALLOWED);
    if (req.method === 'OPTIONS') return res.sendStatus(204); // requête OPTIONS : on annonce les méthodes
    res.sendStatus(405);
  });
```

Sans ce gestionnaire `all`, le comportement automatique d'Express (réponse `Allow` pour `OPTIONS`, 404 pour une méthode inconnue) s'applique.

## Gérer les routes inconnues (404)

Si aucune route ne correspond, Express répond par défaut une page 404 générique. On place un middleware **tout à la fin** pour personnaliser :

```js
// fragment : à placer après toutes les routes
app.use((req, res) => {
  res.status(404).json({ error: `Route introuvable : ${req.method} ${req.originalUrl}` });
});
```

## Redirections de routes et routes de santé

```js
// fragment
app.get('/old-page', (req, res) => res.redirect(301, '/new-page'));
app.get('/health', (req, res) => res.json({ status: 'ok' }));
```

---

# L'objet requête (`req`)

`req` représente la requête HTTP reçue. Il hérite de l'objet `IncomingMessage` de Node et reçoit de nombreux ajouts d'Express.

## `req.params` : paramètres de route

```js
// GET /users/42  avec la route '/users/:id'
req.params.id; // '42'
```

## `req.query` : chaîne de requête

```js
// fichier complet : query.js
import express from 'express';

const app = express();

app.get('/search', (req, res) => {
  console.log(req.query);
  // GET /search?q=express&page=2  -> { q: 'express', page: '2' }
  const q = req.query.q ?? '';
  const page = Number(req.query.page ?? 1);
  res.json({ q, page });
});

app.listen(3000, () => console.log('http://localhost:3000/search?q=express&page=2'));
```

Attention :

- Les valeurs sont des **chaînes** (ou des tableaux si le paramètre se répète : `?tag=a&tag=b` donne `{ tag: ['a', 'b'] }`).
- Dans Express 5, l'analyseur par défaut est `simple` (module Node `querystring`) : les objets imbriqués comme `?user[name]=Awa` ne sont plus interprétés. Pour retrouver l'ancien comportement : `app.set('query parser', 'extended')`.
- Dans Express 5, `req.query` est un **accesseur en lecture seule** recalculé à partir de l'URL à chaque lecture. Lui affecter une valeur (`req.query = ...`) lève une `TypeError` dans un module ES (mode strict), et modifier l'objet obtenu ne persiste pas. Stockez les valeurs nettoyées dans une autre propriété (voir `req.validated` dans le projet complet).

## `req.body` : le corps de la requête

`req.body` contient les données envoyées (JSON, formulaire) **à condition d'avoir installé le middleware d'analyse** correspondant (section « Les middlewares intégrés pour lire le corps de la requête »). Sans cela, dans Express 5, `req.body` vaut `undefined`.

```js
app.use(express.json());

app.post('/users', (req, res) => {
  console.log(req.body); // { name: 'Awa' }
  res.status(201).json(req.body);
});
```

## `req` est un flux : le corps ne se lit qu'une fois

Dans Node, `req` est un flux lisible (*stream*) : le corps arrive par morceaux et **ne peut être lu qu'une seule fois**. Un middleware d'analyse (`express.json()`) consomme ce flux, puis place le résultat dans `req.body`. Conséquences pratiques :

- deux analyseurs compatibles avec le même `Content-Type` ne se cumulent pas : le premier consomme le flux, le second trouve `req.body` déjà rempli et passe son tour ;
- un webhook qui doit vérifier une signature sur le corps **exact** doit utiliser `express.raw()` (ou l'option `verify` de `express.json()`) avant tout autre analyseur sur cette route (section « `express.text()` et `express.raw()` ») ;
- lire `req` soi-même avec `req.on('data', ...)` après un analyseur ne produira rien.

## `req.headers` et `req.get()`

```js
app.get('/info', (req, res) => {
  console.log(req.headers['user-agent']); // les clés sont en minuscules
  console.log(req.get('Content-Type'));   // insensible à la casse
  res.json({ userAgent: req.get('User-Agent') });
});
```

## Autres propriétés utiles

| Propriété / méthode | Valeur pour `GET https://site.com/api/users?x=1` (monté sur `/api`) |
|---------------------|----------------------------------------------------------------------|
| `req.method` | `'GET'` |
| `req.originalUrl` | `'/api/users?x=1'` (URL complète d'origine) |
| `req.url` | `'/users?x=1'` (peut être réécrite par un routeur) |
| `req.baseUrl` | `'/api'` (préfixe du routeur) |
| `req.path` | `'/users'` (chemin sans la chaîne de requête) |
| `req.protocol` | `'https'` ou `'http'` |
| `req.secure` | `true` si HTTPS |
| `req.hostname` | `'site.com'` |
| `req.ip` | Adresse IP du client |
| `req.ips` | Liste d'IP quand `trust proxy` est actif |
| `req.cookies` | Cookies lus (nécessite `cookie-parser`) |
| `req.signedCookies` | Cookies signés |
| `req.xhr` | `true` si l'en-tête `X-Requested-With` vaut `XMLHttpRequest` |
| `req.fresh` / `req.stale` | État du cache côté client (selon `ETag`, `Last-Modified`) |
| `req.route` | La route actuellement exécutée |
| `req.app` | Référence à l'application Express |
| `req.res` | Référence à l'objet réponse associé |

Pour comprendre la différence entre `originalUrl`, `baseUrl`, `path` et `url`, observez un routeur monté sur `/api` :

```js
// fragment
const router = Router();

router.get('/users', (req, res) => {
  res.json({
    originalUrl: req.originalUrl, // '/api/users?x=1' : ce que le client a demandé
    baseUrl: req.baseUrl,         // '/api'            : préfixe de montage du routeur
    path: req.path,               // '/users'          : chemin relatif au routeur, sans la chaîne de requête
    url: req.url,                 // '/users?x=1'      : chemin relatif avec la chaîne de requête
  });
});

app.use('/api', router);
```

Autres points d'attention :

- `req.hostname` ne contient pas le port ; `req.host` (Express 5) le contient s'il est présent dans l'en-tête `Host` ;
- `req.ip` vaut l'adresse du dernier proxy tant que `trust proxy` n'est pas configuré (section « Les valeurs possibles de `trust proxy` ») ;
- `req.secure`, `req.protocol` et `req.ips` dépendent aussi de `trust proxy` ;
- `req.route` n'existe que dans le gestionnaire d'une route (pas dans un middleware monté avec `app.use`).

## Négociation de contenu : `req.accepts()` et `req.is()`

```js
// fichier complet : negociation.js
import express from 'express';

const app = express();
app.use(express.json());

app.get('/data', (req, res) => {
  const wanted = req.accepts(['json', 'html', 'text']);
  console.log('Format préféré du client :', wanted);

  if (wanted === 'html') return res.send('<h1>Données</h1>');
  if (wanted === 'json') return res.json({ title: 'Données' });
  if (wanted === 'text') return res.type('text').send('Données');
  res.status(406).send('Format non supporté');
});

app.post('/upload', (req, res) => {
  if (!req.is('application/json')) {
    return res.status(415).json({ error: 'Content-Type doit être application/json' });
  }
  res.json({ received: req.body });
});

app.listen(3000, () => console.log('http://localhost:3000/data'));
```

- `req.accepts(types)` indique le meilleur format que le client accepte (en lisant l'en-tête `Accept`). Il existe aussi `req.acceptsCharsets`, `req.acceptsEncodings`, `req.acceptsLanguages`.
- `req.is(type)` vérifie le `Content-Type` de la requête (renvoie `false` ou `null` si ce n'est pas le bon).
- `req.range(size)` analyse l'en-tête `Range` (téléchargement partiel).

---

# L'objet réponse (`res`)

`res` sert à construire et envoyer la réponse. **Une requête ne doit recevoir qu'une seule réponse.** Envoyer deux fois provoque l'erreur `ERR_HTTP_HEADERS_SENT`.

## `res.send()` : envoyer du texte, du HTML, un tampon

```js
res.send('Texte simple');
res.send('<h1>Titre HTML</h1>');
res.send(Buffer.from('données binaires'));
res.send({ message: 'un objet est converti en JSON' });
```

`res.send` détecte le type et règle automatiquement `Content-Type`, `Content-Length` et `ETag`.

Le `Content-Type` est choisi selon le type de la valeur, **sauf s'il a déjà été défini** (par `res.type()` ou `res.set()`) :

| Valeur envoyée | `Content-Type` par défaut |
|----------------|---------------------------|
| Chaîne de caractères | `text/html; charset=utf-8` |
| `Buffer` | `application/octet-stream` |
| Objet, tableau, nombre, booléen, `null` | `application/json` (appel interne de `res.json`) |

Pour envoyer du texte brut, écrivez `res.type('text').send('...')` : sans cela, une chaîne contenant `<` sera interprétée comme du HTML par le navigateur. En Express 5, `res.send(404)` (un nombre utilisé comme statut) n'existe plus : utilisez `res.sendStatus(404)`.

## `res.json()` : envoyer du JSON

```js
res.json({ id: 1, name: 'Awa' });
res.json([1, 2, 3]);
res.json(null);
```

C'est la méthode à privilégier pour une API : `Content-Type: application/json` est défini pour vous.

`res.json` s'appuie sur `JSON.stringify`, dont il faut connaître les règles :

- les propriétés valant `undefined` (ou des fonctions) sont **omises** ;
- un objet `Date` devient une chaîne ISO (`"2026-01-15T10:00:00.000Z"`) via sa méthode `toJSON` ;
- un `BigInt` provoque une `TypeError` : convertissez-le en chaîne avant l'envoi ;
- une référence circulaire provoque aussi une `TypeError`. Dans un gestionnaire `async` d'Express 5, ces erreurs sont transmises au gestionnaire d'erreurs.

Les réglages `json spaces`, `json replacer` et `json escape` (section « Les réglages prédéfinis ») modifient cette sérialisation.

## `res.status()` : choisir le code de statut

`res.status()` **ne l'envoie pas** : elle règle le code puis renvoie `res`, ce qui permet de chaîner.

```js
res.status(201).json({ id: 5 });
res.status(404).json({ error: 'Introuvable' });
res.status(204).end(); // 204 : pas de corps
```

En Express 5, `res.status()` n'accepte que des entiers entre 100 et 999.

## `res.sendStatus()` : statut + texte standard

```js
res.sendStatus(404); // envoie 404 avec le corps "Not Found"
res.sendStatus(204); // envoie 204 avec le corps "No Content"
```

## `res.end()` : terminer sans corps

```js
res.end();            // termine la réponse
res.status(204).end();
```

## `res.redirect()`

```js
res.redirect('/login');            // 302 par défaut
res.redirect(301, '/nouvelle-url'); // redirection permanente
res.redirect('https://example.com');
res.redirect(req.get('Referrer') || '/'); // retour à la page précédente
```

En Express 5, l'ancienne valeur spéciale `'back'` a été supprimée : utilisez l'en-tête `Referrer` comme ci-dessus.

Choisir le bon code :

| Code | Utilisation |
|------|-------------|
| 301 | Déplacement permanent (le navigateur mémorise) |
| 302 | Déplacement temporaire (défaut) |
| 303 | Après un POST, rediriger vers un GET |
| 307 | Temporaire, la méthode d'origine est conservée |
| 308 | Permanent, la méthode d'origine est conservée |

## Fichiers : `sendFile` et `download`

```js
// fichier complet : fichiers.js
import express from 'express';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const app = express();

app.get('/cv', (req, res) => {
  // sendFile exige un chemin absolu, ou l'option root
  res.sendFile(path.join(__dirname, 'files', 'cv.pdf'), (error) => {
    if (error) console.error('Envoi impossible :', error.message);
  });
});

app.get('/cv/download', (req, res) => {
  // download force le téléchargement avec un nom de fichier choisi
  res.download(path.join(__dirname, 'files', 'cv.pdf'), 'mon-cv.pdf');
});

app.listen(3000, () => console.log('http://localhost:3000/cv'));
```

- `res.sendFile(chemin)` envoie le fichier pour affichage (le navigateur l'ouvre).
- `res.download(chemin, nom)` ajoute l'en-tête `Content-Disposition: attachment` : le navigateur télécharge.
- Le chemin doit être **absolu** (ou utiliser l'option `{ root: '...' }`). Ne passez **jamais** un chemin construit à partir d'une saisie utilisateur sans contrôle (risque de traversée de répertoire, section « Sécuriser une application Express »).
- En modules ES, `__dirname` n'existe pas : on le reconstruit comme ci-dessus à partir de `import.meta.url` (ou on utilise `import.meta.dirname`, disponible depuis Node 20.11).

`sendFile` accepte un objet d'options en second argument :

```js
// fragment
res.sendFile('report.pdf', {
  root: '/var/app/files',          // dossier de base : indispensable avec un chemin relatif
  dotfiles: 'deny',                // refuse les fichiers dont le nom commence par un point
  maxAge: '1d',                    // en-tête Cache-Control
  headers: { 'X-Sent': 'true' },   // en-têtes supplémentaires
});
```

`res.attachment('nom.pdf')` règle seulement l'en-tête `Content-Disposition` (et le `Content-Type` selon l'extension), sans envoyer de fichier : c'est utile lorsque vous générez vous-même le contenu (export CSV, par exemple).

## Les en-têtes de réponse

```js
res.set('X-Custom', 'valeur');                 // un en-tête
res.set({ 'X-A': '1', 'X-B': '2' });           // plusieurs
res.header('Cache-Control', 'no-store');       // alias de set
res.append('Set-Cookie', 'a=1');               // ajoute sans écraser
res.type('json');                              // règle Content-Type (application/json)
res.type('html');
res.location('/users/5');                      // en-tête Location
res.vary('Accept-Encoding');                   // en-tête Vary
res.links({ next: 'http://localhost:3000/items?page=2' }); // en-tête Link
res.get('Content-Type');                       // lire un en-tête déjà défini
```

## `res.format()` : une réponse selon le format demandé

```js
app.get('/greeting', (req, res) => {
  res.format({
    'text/plain': () => res.send('Bonjour'),
    'text/html': () => res.send('<p>Bonjour</p>'),
    'application/json': () => res.json({ message: 'Bonjour' }),
    default: () => res.status(406).send('Format non acceptable'),
  });
});
```

## Cookies : `res.cookie()` et `res.clearCookie()`

```js
res.cookie('theme', 'dark', {
  maxAge: 1000 * 60 * 60 * 24, // durée de vie en millisecondes (ici 1 jour)
  httpOnly: true,              // inaccessible depuis JavaScript côté navigateur
  secure: true,                // envoyé seulement en HTTPS
  sameSite: 'lax',             // limite l'envoi entre sites
});

res.clearCookie('theme');
```

La section « Cookies et sessions » revient en détail sur les cookies.

## `res.render()` et `res.locals`

`res.render('vue', données)` génère du HTML à partir d'un moteur de templates (section « Générer du HTML : les moteurs de templates »). `res.locals` est un objet qui stocke des variables **pour la durée d'une seule requête**, accessibles dans les vues.

## Envoi en continu (streaming) avec `res.write()`

```js
app.get('/stream', (req, res) => {
  res.setHeader('Content-Type', 'text/plain; charset=utf-8');
  let count = 0;
  const timer = setInterval(() => {
    count += 1;
    res.write(`Message ${count}\n`);
    if (count === 5) {
      clearInterval(timer);
      res.end('Fin');
    }
  }, 500);

  res.on('close', () => clearInterval(timer)); // la réponse est terminée ou le client est parti
});
```

## Le cycle de vie de la réponse

Les en-têtes d'une réponse ne sont envoyés qu'au **premier envoi de données** (`res.send`, `res.json`, `res.end`, premier `res.write`). Tant que ce n'est pas fait, vous pouvez modifier le statut et les en-têtes ; ensuite c'est impossible, et toute tentative provoque `ERR_HTTP_HEADERS_SENT`.

| Propriété ou événement | Signification |
|------------------------|---------------|
| `res.headersSent` | `true` dès que les en-têtes sont partis |
| `res.writableEnded` | `true` dès que `res.end()` a été appelé |
| événement `finish` | La réponse a été entièrement transmise au système d'exploitation |
| événement `close` | L'échange est terminé, y compris si le client a coupé la connexion avant la fin |

```js
// fragment : détecter un client qui part avant la fin de la réponse
app.get('/report', (req, res) => {
  res.on('close', () => {
    if (!res.writableFinished) {
      console.log('Le client a interrompu la requête : on peut annuler le travail en cours');
    }
  });
  // ... génération longue ...
});
```

Les réponses 204 et 304 n'ont pas de corps : Express ignore tout corps qu'on tenterait d'y joindre.

## Tableau récapitulatif des méthodes de réponse

| Méthode | Rôle |
|---------|------|
| `res.send(corps)` | Envoie texte, HTML, Buffer ou objet |
| `res.json(objet)` | Envoie du JSON |
| `res.jsonp(objet)` | Envoie du JSONP (ancien procédé) |
| `res.status(code)` | Règle le code (chaînable) |
| `res.sendStatus(code)` | Règle le code et envoie son texte standard |
| `res.end()` | Termine sans corps |
| `res.redirect([code,] url)` | Redirige |
| `res.render(vue, données)` | Génère du HTML depuis un template |
| `res.sendFile(chemin)` | Envoie un fichier |
| `res.download(chemin, nom)` | Force le téléchargement |
| `res.set()` / `res.header()` | Règle des en-têtes |
| `res.append()` | Ajoute une valeur à un en-tête |
| `res.get()` | Lit un en-tête de réponse |
| `res.type()` / `res.contentType()` | Règle `Content-Type` |
| `res.cookie()` / `res.clearCookie()` | Gère les cookies |
| `res.location()` | Règle l'en-tête `Location` |
| `res.vary()` | Règle l'en-tête `Vary` |
| `res.links()` | Règle l'en-tête `Link` |
| `res.format()` | Répond selon l'en-tête `Accept` |
| `res.attachment()` | Règle `Content-Disposition: attachment` |
| `res.headersSent` | `true` si les en-têtes sont déjà envoyés |

## L'erreur classique : envoyer deux réponses

```js
// MAUVAIS
app.get('/bad', (req, res) => {
  if (!req.query.name) {
    res.status(400).send('Nom manquant');
    // oubli du return : l'exécution continue !
  }
  res.send(`Bonjour ${req.query.name}`); // Error ERR_HTTP_HEADERS_SENT
});

// BON
app.get('/good', (req, res) => {
  if (!req.query.name) {
    return res.status(400).send('Nom manquant'); // return arrête la fonction
  }
  res.send(`Bonjour ${req.query.name}`);
});
```

Prenez l'habitude d'écrire `return res...` chaque fois que vous répondez au milieu d'une fonction.

---

# Les middlewares

C'est la notion la plus importante d'Express. Si vous comprenez les middlewares, vous comprenez Express.

## Définition

Un **middleware** est une fonction qui s'exécute **entre** l'arrivée de la requête et l'envoi de la réponse. Elle reçoit trois arguments :

```js
function middleware(req, res, next) {
  // 1. lire ou modifier req et res
  // 2. soit répondre (res.send, res.json, ...)
  // 3. soit appeler next() pour passer au middleware suivant
}
```

Analogie : imaginez un bâtiment avec plusieurs guichets successifs. Chaque guichet (middleware) vérifie quelque chose, ajoute un tampon (modifie `req`), puis laisse passer au guichet suivant (`next()`), ou refuse l'accès (envoie une réponse d'erreur).

## Un premier middleware : le journal des requêtes

```js
// fichier complet : logger.js
import express from 'express';

const app = express();

// Ce middleware s'applique à TOUTES les requêtes
app.use((req, res, next) => {
  console.log(`${new Date().toISOString()} ${req.method} ${req.originalUrl}`);
  next(); // sans cet appel, la requête reste bloquée et le client attend
});

app.get('/', (req, res) => {
  res.send('Accueil');
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

Si vous oubliez `next()` (et ne répondez pas), le navigateur tourne indéfiniment : la requête est suspendue.

## `app.use` : monter un middleware

| Écriture | Effet |
|----------|-------|
| `app.use(fn)` | `fn` s'applique à **toutes** les requêtes |
| `app.use('/admin', fn)` | `fn` s'applique aux requêtes dont le chemin **commence par** `/admin` |
| `app.get('/x', fn)` | `fn` s'applique à GET `/x` uniquement (chemin exact) |
| `app.use(fn1, fn2, fn3)` | Plusieurs middlewares à la suite |

Différence essentielle entre `app.use` et `app.get` : `app.use('/admin', fn)` correspond aussi à `/admin/users` et `/admin/a/b`, alors que `app.get('/admin', fn)` ne correspond qu'à `/admin`.

Lorsqu'un middleware est monté avec un chemin, Express retire ce préfixe de `req.url` pour la durée de son exécution, mais `req.originalUrl` conserve l'URL complète :

```js
// fragment
app.use('/admin', (req, res, next) => {
  // pour GET /admin/users?page=2
  console.log(req.originalUrl); // '/admin/users?page=2'
  console.log(req.baseUrl);     // '/admin'
  console.log(req.url);         // '/users?page=2'
  next();
});
```

## L'ordre d'exécution

```js
// fichier complet : ordre-middlewares.js
import express from 'express';

const app = express();

app.use((req, res, next) => {
  console.log('1. premier middleware');
  next();
});

app.use((req, res, next) => {
  console.log('2. second middleware');
  next();
});

app.get('/', (req, res) => {
  console.log('3. gestionnaire de route');
  res.send('Terminé');
});

app.use((req, res) => {
  console.log('4. ne sera atteint que si aucune route ne correspond');
  res.status(404).send('Introuvable');
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

Pour `GET /`, la console affiche les lignes 1, 2, 3 dans cet ordre. Pour `GET /autre`, elle affiche 1, 2, 4.

## Le code situé après `next()`

Appeler `next()` ne **termine pas** la fonction : l'exécution continue après l'appel, une fois que les middlewares suivants ont rendu la main (et seulement jusqu'à leur premier `await`). Cela provoque un bogue classique :

```js
// MAUVAIS
app.use((req, res, next) => {
  if (!req.get('X-Api-Key')) {
    res.status(401).json({ error: 'Clé manquante' });
    // oubli du return : next() est appelé aussi après la réponse
  }
  next(); // le gestionnaire suivant tentera de répondre : ERR_HTTP_HEADERS_SENT
});

// BON
app.use((req, res, next) => {
  if (!req.get('X-Api-Key')) {
    return res.status(401).json({ error: 'Clé manquante' });
  }
  next();
});
```

Contrairement à des frameworks fondés sur le modèle « oignon » (Koa), le code placé après `next()` **ne s'exécute pas après l'envoi de la réponse**. Pour mesurer une durée ou journaliser le résultat final, on écoute l'événement `finish` de `res` :

```js
// fichier complet : timing.js
import express from 'express';

const app = express();

app.use((req, res, next) => {
  const start = process.hrtime.bigint(); // horloge haute résolution, en nanosecondes

  res.on('finish', () => {
    const durationMs = Number(process.hrtime.bigint() - start) / 1e6;
    console.log(`${req.method} ${req.originalUrl} -> ${res.statusCode} en ${durationMs.toFixed(1)} ms`);
  });

  next();
});

app.get('/', async (req, res) => {
  await new Promise((resolve) => setTimeout(resolve, 120)); // simulation d'un traitement
  res.send('Terminé');
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

C'est le principe de fonctionnement de `morgan` (section « Journaliser (logger) les requêtes et les événements »).

## Partager des données entre middlewares

Un middleware peut **ajouter des propriétés à `req`**. Les middlewares suivants peuvent les lire.

```js
// fichier complet : partage.js
import express from 'express';

const app = express();

app.use((req, res, next) => {
  req.requestTime = Date.now();
  req.user = { id: 1, name: 'Awa', role: 'admin' }; // simulation d'un utilisateur connecté
  next();
});

app.get('/profile', (req, res) => {
  res.json({ user: req.user, receivedAt: req.requestTime });
});

app.listen(3000, () => console.log('http://localhost:3000/profile'));
```

Pour un partage destiné aux vues, utilisez `res.locals` (section « Générer du HTML : les moteurs de templates »).

## Les six types de middlewares

1. **Niveau application** : `app.use(...)`, `app.get(...)` (tout ce que l'on vient de voir).
2. **Niveau routeur** : `router.use(...)` (même chose, mais attaché à un `Router`).
3. **Niveau route** : une fonction passée en argument d'une route précise (`app.get('/x', auth, handler)`).
4. **Gestion d'erreurs** : fonction à **quatre** arguments `(err, req, res, next)` (section « La gestion des erreurs »).
5. **Intégrés à Express** : `express.json()`, `express.urlencoded()`, `express.static()`, `express.raw()`, `express.text()`.
6. **Tiers** : installés avec npm (`cors`, `helmet`, `morgan`, `cookie-parser`, `multer`, etc.).

## Un middleware configurable (fabrique)

Quand un middleware a besoin d'options, on écrit une **fonction qui retourne un middleware**. C'est le schéma de presque tous les middlewares tiers.

```js
// fichier complet : fabrique.js
import express from 'express';

function requireRole(role) {
  return (req, res, next) => {
    if (req.user?.role !== role) {
      return res.status(403).json({ error: `Rôle ${role} requis` });
    }
    next();
  };
}

const app = express();

// simulation d'authentification
app.use((req, res, next) => {
  req.user = { name: 'Awa', role: req.query.role || 'user' };
  next();
});

app.get('/admin', requireRole('admin'), (req, res) => {
  res.send('Zone administrateur');
});

app.listen(3000, () => console.log('http://localhost:3000/admin?role=admin'));
```

## Écrire un bon middleware : conventions

Un middleware de qualité respecte quelques règles simples :

- **une seule responsabilité** (authentifier, valider, mesurer), nommée par un verbe ou un rôle : `authenticate`, `validateBody`, `requestId` ;
- **soit il répond, soit il appelle `next()`**, jamais les deux pour une même requête (d'où le `return` systématique) ;
- les erreurs sont transmises par `next(error)` ou par un `throw` (fonctions synchrones et `async` en Express 5) ;
- s'il a besoin d'options, c'est une **fabrique** (section précédente) ;
- les propriétés qu'il ajoute à `req` sont documentées et stables (`req.user`, `req.id`) ; en TypeScript, elles sont déclarées (section « Ajouter une propriété à `Request` ») ;
- il évite tout calcul synchrone long (section « Éviter de bloquer la boucle d'événements »).

Exemple réaliste : attribuer un identifiant à chaque requête, pour relier les lignes de journal d'une même requête et pour que le client puisse le citer en cas de support.

```js
// fichier : src/middlewares/request-id.js
import { randomUUID } from 'node:crypto';

const VALID_ID = /^[A-Za-z0-9-]{8,64}$/;

export function requestId(req, res, next) {
  const incoming = req.get('X-Request-Id');
  // on réutilise l'identifiant d'un proxy amont seulement s'il a une forme sûre
  req.id = incoming && VALID_ID.test(incoming) ? incoming : randomUUID();
  res.locals.requestId = req.id;
  res.set('X-Request-Id', req.id);
  next();
}
```

La validation de l'identifiant entrant évite qu'un client injecte des caractères arbitraires (retours à la ligne, contenu trompeur) dans vos journaux.

## `next('route')` et `next('router')`

- `next()` : passe au middleware suivant.
- `next('route')` : saute **le reste des fonctions de la route courante** et passe à la prochaine route correspondante.
- `next('router')` : quitte le routeur courant.
- `next(error)` : saute directement au gestionnaire d'erreurs (voir section « La gestion des erreurs »).

```js
// fragment
app.get('/user/:id',
  (req, res, next) => {
    if (req.params.id === '0') return next('route'); // ignore la suite de CETTE route
    next();
  },
  (req, res) => res.send('Utilisateur normal')
);

app.get('/user/:id', (req, res) => res.send('Cas spécial : id égal à 0'));
```

## Des middlewares asynchrones

Un middleware peut être `async`. En Express 5, si la promesse est rejetée, l'erreur est envoyée **automatiquement** au gestionnaire d'erreurs.

```js
// fichier complet : middleware-async.js
import express from 'express';

// simulation d'une recherche asynchrone (base de données, appel réseau)
async function findUserFromToken(token) {
  await new Promise((resolve) => setTimeout(resolve, 100));
  if (token !== 'Bearer abc') throw new Error('Jeton inconnu');
  return { id: 1, name: 'Awa' };
}

const app = express();

app.use(async (req, res, next) => {
  req.user = await findUserFromToken(req.get('Authorization')); // si ça échoue : Express 5 appelle le gestionnaire d'erreurs
  next();
});

app.get('/me', (req, res) => res.json(req.user));

app.use((err, req, res, next) => {
  console.error('Erreur interceptée :', err.message);
  res.status(401).json({ error: err.message });
});

app.listen(3000, () => console.log('http://localhost:3000/me (en-tête Authorization: Bearer abc)'));
```

## Middlewares tiers courants

| Paquet | Rôle |
|--------|------|
| `cors` | Autorise les requêtes d'autres origines |
| `helmet` | Ajoute des en-têtes de sécurité |
| `morgan` | Journal des requêtes HTTP |
| `cookie-parser` | Lit les cookies |
| `multer` | Reçoit les fichiers envoyés (multipart) |
| `compression` | Compresse les réponses |
| `express-rate-limit` | Limite le nombre de requêtes |
| `express-session` | Sessions côté serveur |
| `passport` | Stratégies d'authentification |
| `express-validator` | Validation des entrées |

Avant d'installer un middleware tiers, vérifiez qu'il est **maintenu** (dernière publication, issues ouvertes), **largement utilisé** et compatible avec Express 5. Quelques précisions :

- `express-session` lit et écrit lui-même son cookie : `cookie-parser` n'est pas nécessaire pour lui (et si les deux sont utilisés, ils doivent partager le même secret) ;
- `compression`, `helmet` et `cors` se déclarent **avant** les routes qu'ils concernent ;
- chaque middleware ajouté s'exécute pour chaque requête : montez-le sur le chemin qui le concerne (`app.use('/api', cors())`) plutôt que globalement lorsque c'est possible.

---

# Les middlewares intégrés pour lire le corps de la requête

Quand un client envoie des données, elles sont dans le **corps** de la requête. Express ne les lit pas automatiquement : il faut un middleware d'analyse (en anglais : *body parser*).

## Comment fonctionne un analyseur de corps

Les trois analyseurs (`json`, `urlencoded`, `text`) suivent la même logique, fournie par le paquet `body-parser` que `express` réexporte :

```mermaid
flowchart TD
    A["Requête entrante"] --> B{"Corps présent et Content-Type conforme à l'option type ?"}
    B -->|"non"| C["next() : req.body reste intact"]
    B -->|"oui"| D{"Taille inférieure à limit ?"}
    D -->|"non"| E["next(erreur 413)"]
    D -->|"oui"| F["Lecture du flux, décompression gzip si besoin, décodage du jeu de caractères"]
    F --> G{"Analyse réussie ?"}
    G -->|"non"| H["next(erreur 400)"]
    G -->|"oui"| I["req.body renseigné puis next()"]
```

Points importants :

- un analyseur **ne fait rien** si le `Content-Type` ne correspond pas : `req.body` reste `undefined` en Express 5 ;
- les erreurs portent une propriété `type` exploitable : `entity.parse.failed` (JSON ou formulaire invalide), `entity.too.large` (dépassement de `limit`), `encoding.unsupported`, `charset.unsupported` ;
- l'analyse du JSON est un travail **synchrone** qui bloque la boucle d'événements : c'est une raison supplémentaire de garder `limit` bas.

## `express.json()`

Analyse les corps `Content-Type: application/json` et place le résultat dans `req.body`.

```js
// fichier complet : json-body.js
import express from 'express';

const app = express();

app.use(express.json()); // à déclarer AVANT les routes qui lisent req.body

app.post('/users', (req, res) => {
  console.log('Corps reçu :', req.body);
  const { name, email } = req.body ?? {};

  if (!name || !email) {
    return res.status(400).json({ error: 'name et email sont obligatoires' });
  }
  res.status(201).json({ id: 1, name, email });
});

app.listen(3000, () => console.log('POST http://localhost:3000/users'));
```

Test :

```bash
curl -X POST http://localhost:3000/users \
  -H "Content-Type: application/json" \
  -d '{"name":"Awa","email":"awa@example.com"}'
```

Options utiles :

| Option | Défaut | Rôle |
|--------|--------|------|
| `limit` | `'100kb'` | Taille maximale du corps (`'1mb'`, `'10mb'`) |
| `strict` | `true` | N'accepte que des objets et tableaux |
| `type` | `'application/json'` | Types de contenu analysés |
| `verify` | aucun | Fonction pour accéder au corps brut (signature de webhook) |

Si le JSON est invalide, ou si le corps dépasse `limit`, Express génère une erreur (statut 400 ou 413) que vous traitez dans votre gestionnaire d'erreurs.

L'option `strict` (par défaut `true`) restreint l'analyse aux objets et aux tableaux : un corps `"texte"` ou `42` est refusé avec une erreur 400. Attention : `req.body` peut donc être un **tableau**, ce qui surprend un code qui suppose un objet. La validation (section « Valider les données reçues ») doit vérifier la forme attendue.

Lorsqu'une route précise a besoin d'une limite supérieure (import de données, par exemple), déclarez son analyseur **avant** l'analyseur global, sinon ce dernier rejette la requête en premier :

```js
// fragment
app.post('/import', express.json({ limit: '5mb' }), importHandler); // limite spécifique d'abord
app.use(express.json());                                              // limite par défaut (100kb) pour le reste
```

Cela fonctionne car un analyseur qui trouve `req.body` déjà rempli laisse passer la requête.

## `express.urlencoded()`

Analyse les formulaires HTML classiques (`application/x-www-form-urlencoded`).

```js
// fichier complet : formulaire.js
import express from 'express';

const app = express();

app.use(express.urlencoded({ extended: false }));

app.get('/', (req, res) => {
  res.send(`
    <form method="POST" action="/login">
      <input name="username" placeholder="Nom" />
      <input name="password" type="password" placeholder="Mot de passe" />
      <button type="submit">Envoyer</button>
    </form>
  `);
});

app.post('/login', (req, res) => {
  console.log(req.body); // { username: '...', password: '...' }
  res.send(`Bonjour ${req.body.username}`);
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

L'option `extended` :

- `false` (défaut dans Express 5) : analyse simple, valeurs plates.
- `true` : analyse la syntaxe imbriquée `user[name]=Awa` en objets (bibliothèque `qs`).

Autres options utiles :

| Option | Défaut | Rôle |
|--------|--------|------|
| `limit` | `'100kb'` | Taille maximale du corps |
| `parameterLimit` | `1000` | Nombre maximal de champs (protège contre les envois de milliers de champs) |
| `type` | `'application/x-www-form-urlencoded'` | Types de contenu analysés |

Choisissez `extended: false` tant que vous n'avez pas un besoin explicite d'objets imbriqués : l'analyse simple est plus prévisible et moins exposée aux surprises de structure.

## `express.text()` et `express.raw()`

- `express.text()` : pour `text/plain`, `req.body` devient une chaîne.
- `express.raw()` : pour des données binaires, `req.body` devient un `Buffer`.

Le cas typique de `raw` : un **webhook** (Stripe, GitHub) dont il faut vérifier la signature sur le corps exact.

```js
// fragment
app.post('/webhook', express.raw({ type: 'application/json' }), (req, res) => {
  console.log('Taille du corps brut :', req.body.length);
  res.sendStatus(200);
});
```

## Appliquer un analyseur seulement à certaines routes

Il n'est pas obligatoire d'analyser tous les corps globalement.

```js
// fragment
const jsonParser = express.json();
app.post('/api/users', jsonParser, (req, res) => res.json(req.body));
```

## Pourquoi `req.body` est `undefined` ?

C'est l'erreur de débutant numéro un. Les causes possibles :

1. Vous n'avez pas déclaré `app.use(express.json())`, ou vous l'avez déclaré **après** la route.
2. Le client n'envoie pas l'en-tête `Content-Type: application/json`.
3. Vous utilisez `express.json()` mais le client envoie un formulaire (utilisez `express.urlencoded()`).

Un bon réflexe défensif : `const { name } = req.body ?? {};`.

4. Le client envoie une chaîne JSON **sans** l'en-tête adapté. Avec `fetch`, un corps de type chaîne reçoit par défaut `text/plain` :

```js
// fragment côté navigateur : l'en-tête Content-Type est indispensable
await fetch('/users', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ name: 'Awa' }),
});
```

5. La requête n'a pas de corps (`GET`, `DELETE` sans données) : `req.body` vaut alors `undefined`, ce qui est normal.

---

# Servir des fichiers statiques

Les fichiers **statiques** sont ceux qui ne changent pas selon la requête : images, CSS, JavaScript côté navigateur, PDF, polices.

## `express.static`

Structure du projet :

```text
mon-site/
  app.js
  public/
    index.html
    css/style.css
    images/logo.png
```

```js
// fichier complet : app.js
import express from 'express';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const app = express();

app.use(express.static(path.join(__dirname, 'public')));

app.listen(3000, () => console.log('http://localhost:3000'));
```

Résultat :

| URL | Fichier servi |
|-----|---------------|
| `/` | `public/index.html` |
| `/css/style.css` | `public/css/style.css` |
| `/images/logo.png` | `public/images/logo.png` |

Le nom du dossier (`public`) **n'apparaît pas** dans l'URL.

### Comment `express.static` fonctionne

`express.static(root)` retourne un middleware qui :

1. ne traite que les requêtes `GET` et `HEAD` (les autres méthodes passent au middleware suivant) ;
2. transforme `req.path` en chemin de fichier sous `root` ;
3. si le fichier existe, l'envoie avec les en-têtes `Content-Type`, `Last-Modified`, `ETag` et `Cache-Control`, gère les requêtes partielles (`Range`) et répond 304 si le client possède déjà la bonne version ;
4. si c'est un dossier, redirige vers l'URL avec `/` final puis sert `index.html` ;
5. si le fichier n'existe pas, appelle `next()` (option `fallthrough: true`), de sorte que les routes suivantes puissent répondre.

> **Attention.** `express.static('public')` avec un chemin **relatif** est résolu par rapport au dossier de lancement de `node` (`process.cwd()`), pas par rapport au fichier source. L'application fonctionne depuis la racine du projet mais échoue si on la lance ailleurs (Docker, PM2, service). Utilisez toujours un chemin absolu (`path.join(import.meta.dirname, 'public')`).

> **Sécurité.** Ne servez jamais la racine du projet : `.env`, `package.json` et le code source deviendraient téléchargeables. Servez un dossier dédié (`public`). Si vous servez des fichiers envoyés par des utilisateurs, un fichier HTML ou SVG hostile peut exécuter du script dans votre domaine : stockez-les dans un dossier séparé, servez-les avec `Content-Disposition: attachment` ou depuis un autre domaine, et gardez l'en-tête `X-Content-Type-Options: nosniff` (activé par Helmet).

## Ajouter un préfixe

```js
app.use('/assets', express.static(path.join(__dirname, 'public')));
// /assets/css/style.css  ->  public/css/style.css
```

## Plusieurs dossiers

```js
app.use(express.static(path.join(__dirname, 'public')));
app.use(express.static(path.join(__dirname, 'uploads')));
```

Express cherche dans le premier dossier, puis dans le second, dans l'ordre.

## Options de `express.static`

| Option | Défaut | Rôle |
|--------|--------|------|
| `index` | `'index.html'` | Fichier servi pour un dossier (`false` pour désactiver) |
| `maxAge` | `0` | Durée de cache (`'1d'`, `'1y'`, ou millisecondes) |
| `etag` | `true` | Génère un en-tête `ETag` |
| `dotfiles` | `'ignore'` | Traitement des fichiers commençant par un point (`'allow'`, `'deny'`, `'ignore'`) |
| `extensions` | `false` | Extensions essayées (`['html']` : `/about` sert `about.html`) |
| `fallthrough` | `true` | Passe à la suite si le fichier n'existe pas |
| `immutable` | `false` | Ajoute `immutable` à `Cache-Control` (fichiers à nom versionné) |
| `setHeaders` | aucun | Fonction pour définir des en-têtes personnalisés |

Exemple : cache d'un an pour des fichiers versionnés.

```js
app.use(express.static('public', { maxAge: '1y', immutable: true }));
```

L'option `redirect` (par défaut `true`) active la redirection d'un dossier vers l'URL avec `/` final.

### Servir une application monopage (SPA)

Une application React, Vue ou Angular compilée est un ensemble de fichiers statiques, mais ses routes côté navigateur (`/profile/42`) n'existent pas sur le serveur. Il faut renvoyer `index.html` pour toute URL qui n'est ni un fichier ni une route d'API.

```js
// fichier complet : spa-server.js
import express from 'express';
import path from 'node:path';

const app = express();
const distDir = path.join(import.meta.dirname, 'dist'); // dossier produit par « npm run build » du front-end

app.get('/api/health', (req, res) => res.json({ status: 'ok' }));

// les URL /api inconnues doivent renvoyer une erreur JSON, pas la page HTML
app.use('/api', (req, res) => res.status(404).json({ error: 'Route introuvable' }));

// fichiers versionnés (noms avec empreinte) : cache long ; index.html : toujours revalidé
app.use(express.static(distDir, {
  maxAge: '1y',
  immutable: true,
  setHeaders(res, filePath) {
    if (filePath.endsWith('.html')) res.setHeader('Cache-Control', 'no-cache');
  },
}));

// toute autre URL : l'application côté navigateur gère le routage (joker Express 5)
app.get('/{*splat}', (req, res) => {
  res.sendFile(path.join(distDir, 'index.html'));
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

Le motif `/{*splat}` est la syntaxe Express 5 du joker qui accepte aussi la racine ; l'ancien `'*'` d'Express 4 provoque une erreur.

---

# Formulaires et envoi de fichiers

## Le cycle d'un formulaire HTML

```mermaid
sequenceDiagram
    participant N as Navigateur
    participant E as Express
    N->>E: GET /contact (demande la page)
    E-->>N: HTML du formulaire
    N->>E: POST /contact (données du formulaire)
    E->>E: Validation et traitement
    E-->>N: 303 See Other vers /merci
    N->>E: GET /merci
    E-->>N: Page de confirmation
```

Rediriger après un POST (modèle **Post/Redirect/Get**) évite que l'utilisateur renvoie le formulaire en rafraîchissant la page.

```js
// fichier complet : contact.js
import express from 'express';

const app = express();
app.use(express.urlencoded({ extended: false }));

app.get('/contact', (req, res) => {
  res.send(`
    <form method="POST" action="/contact">
      <input name="email" type="email" required />
      <textarea name="message" required></textarea>
      <button>Envoyer</button>
    </form>
  `);
});

app.post('/contact', (req, res) => {
  console.log('Message reçu :', req.body);
  res.redirect(303, '/merci');
});

app.get('/merci', (req, res) => res.send('Merci pour votre message'));

app.listen(3000, () => console.log('http://localhost:3000/contact'));
```

Un formulaire qui modifie des données et qui s'appuie sur un cookie de session doit aussi être protégé contre la falsification de requête inter-sites (section « CSRF : comprendre et se protéger »).

## Envoyer des fichiers avec Multer

`express.json()` et `express.urlencoded()` ne savent pas lire `multipart/form-data` (le format utilisé pour les fichiers). On utilise le paquet **multer**.

```bash
npm install multer
```

```js
// fichier complet : upload.js
import express from 'express';
import multer from 'multer';
import path from 'node:path';
import crypto from 'node:crypto';

const app = express();

const storage = multer.diskStorage({
  destination: 'uploads/',
  filename: (req, file, cb) => {
    // nom aléatoire pour éviter les collisions et les noms dangereux
    const unique = crypto.randomUUID();
    cb(null, unique + path.extname(file.originalname).toLowerCase());
  },
});

const upload = multer({
  storage,
  limits: { fileSize: 2 * 1024 * 1024 }, // 2 Mo maximum
  fileFilter: (req, file, cb) => {
    const allowed = ['image/jpeg', 'image/png', 'image/webp'];
    if (!allowed.includes(file.mimetype)) {
      return cb(new Error('Seules les images JPEG, PNG et WebP sont acceptées'));
    }
    cb(null, true);
  },
});

app.use('/uploads', express.static('uploads'));

// un seul fichier, champ nommé "avatar"
app.post('/avatar', upload.single('avatar'), (req, res) => {
  if (!req.file) return res.status(400).json({ error: 'Aucun fichier reçu' });
  res.status(201).json({
    filename: req.file.filename,
    size: req.file.size,
    url: `/uploads/${req.file.filename}`,
  });
});

// plusieurs fichiers, champ "photos", 5 maximum
app.post('/gallery', upload.array('photos', 5), (req, res) => {
  res.json({ count: req.files.length });
});

// gestionnaire d'erreurs (erreurs de Multer incluses)
app.use((err, req, res, next) => {
  console.error('Erreur upload :', err.message);
  res.status(400).json({ error: err.message });
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

Créez le dossier `uploads` avant de lancer. Test :

```bash
curl -F "avatar=@photo.jpg" http://localhost:3000/avatar
```

Méthodes de Multer :

| Méthode | Usage |
|---------|-------|
| `upload.single('champ')` | Un fichier, disponible dans `req.file` |
| `upload.array('champ', max)` | Plusieurs fichiers, `req.files` (tableau) |
| `upload.fields([{ name, maxCount }, ...])` | Plusieurs champs, `req.files` (objet) |
| `upload.none()` | Aucun fichier, seulement des champs texte |

Les champs texte accompagnant les fichiers sont dans `req.body`.

Règles de sécurité pour les uploads : limiter la taille, filtrer les types, **ne jamais conserver le nom d'origine tel quel**, ne pas stocker les fichiers dans un dossier exécutable.

### Comment un fichier arrive dans la requête

Un envoi `multipart/form-data` découpe le corps en **parties** séparées par une chaîne délimiteur (*boundary*) annoncée dans le `Content-Type`. Chaque partie possède ses propres en-têtes (nom du champ, nom du fichier, type). Multer lit ce flux, écrit les fichiers selon le stockage choisi, et place les champs texte dans `req.body`. Tant que Multer n'a pas fini, `req.file` et `req.body` ne sont pas disponibles : le middleware doit donc précéder le gestionnaire.

### Stockage sur disque ou en mémoire

| Stockage | Résultat | Quand l'utiliser |
|----------|----------|------------------|
| `multer.diskStorage` | Fichier écrit sur le disque (`req.file.path`) | Cas général, fichiers volumineux |
| `multer.memoryStorage()` | Contenu dans `req.file.buffer` | Transfert immédiat vers un stockage externe (S3), petits fichiers |

Avec le stockage en mémoire, chaque envoi occupe de la RAM : la limite `fileSize` est alors une protection indispensable. Créez le dossier de destination au démarrage (`await fs.mkdir('uploads', { recursive: true })`) et utilisez un chemin absolu, pour les mêmes raisons que pour `express.static`.

### Gérer les erreurs de Multer

Multer signale ses limites par des erreurs de classe `multer.MulterError`, dont la propriété `code` indique la cause.

```js
// fragment : gestionnaire d'erreurs adapté aux envois de fichiers
import multer from 'multer';

app.use((err, req, res, next) => {
  if (err instanceof multer.MulterError) {
    const status = err.code === 'LIMIT_FILE_SIZE' ? 413 : 400;
    return res.status(status).json({ error: `Envoi refusé : ${err.code}` });
  }
  next(err); // les autres erreurs suivent le circuit normal
});
```

### Le type MIME déclaré n'est pas fiable

`file.mimetype` provient de l'en-tête de la partie, donc **du client** : un fichier exécutable peut être déclaré `image/png`. Pour une vérification sérieuse, lisez les premiers octets (la « signature » du fichier) avec une bibliothèque comme `file-type`, et supprimez le fichier s'il est refusé.

```js
// fragment : vérification du contenu réel après l'envoi
import fs from 'node:fs/promises';
import { fileTypeFromFile } from 'file-type';

app.post('/avatar', upload.single('avatar'), async (req, res) => {
  if (!req.file) return res.status(400).json({ error: 'Aucun fichier reçu' });

  const detected = await fileTypeFromFile(req.file.path);
  if (!detected || !['image/jpeg', 'image/png', 'image/webp'].includes(detected.mime)) {
    await fs.unlink(req.file.path); // on ne garde pas un fichier refusé
    return res.status(415).json({ error: 'Le contenu du fichier n\'est pas une image acceptée' });
  }
  res.status(201).json({ filename: req.file.filename });
});
```

> **Important.** Gardez Multer à jour : des failles de déni de service ont été corrigées dans ses versions récentes. Si une route échoue après l'écriture du fichier (validation, base de données), supprimez le fichier orphelin pour ne pas remplir le disque.

---

# Générer du HTML : les moteurs de templates

Une API renvoie du JSON, mais un site classique renvoie du HTML. Un **moteur de templates** (templating engine) permet d'écrire du HTML avec des « trous » remplis par des données.

## Configuration avec EJS

```bash
npm install ejs
```

Structure :

```text
mon-site/
  app.js
  views/
    index.ejs
    partials/
      header.ejs
      footer.ejs
```

```js
// fichier complet : app.js
import express from 'express';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const app = express();

app.set('view engine', 'ejs');                    // moteur utilisé
app.set('views', path.join(__dirname, 'views'));  // dossier des vues (défaut : ./views)

// variables disponibles dans TOUTES les vues
app.locals.siteName = 'Ma boutique';

app.get('/', (req, res) => {
  const products = [
    { name: 'Stylo', price: 1.5 },
    { name: 'Cahier', price: 3 },
  ];
  res.render('index', { title: 'Accueil', products });
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

```html
<!-- views/partials/header.ejs -->
<header><h1><%= siteName %></h1></header>
```

```html
<!-- views/index.ejs -->
<!DOCTYPE html>
<html lang="fr">
<head><meta charset="utf-8"><title><%= title %></title></head>
<body>
  <%- include('partials/header') %>

  <h2>Produits</h2>
  <% if (products.length === 0) { %>
    <p>Aucun produit.</p>
  <% } else { %>
    <ul>
      <% products.forEach((product) => { %>
        <li><%= product.name %> : <%= product.price %> EUR</li>
      <% }) %>
    </ul>
  <% } %>
</body>
</html>
```

## Le cycle de `res.render`

```mermaid
sequenceDiagram
    participant H as Gestionnaire
    participant E as Express
    participant M as Moteur (EJS)
    H->>E: res.render('index', données)
    E->>E: Fusion app.locals, res.locals et données
    E->>E: Recherche views/index.ejs
    E->>M: Appel du moteur avec le fichier et les données
    M-->>E: Chaîne HTML
    E-->>H: res.send(html)
```

- Les variables disponibles dans la vue sont la fusion de `app.locals`, `res.locals` et de l'objet passé à `res.render` (le dernier l'emporte en cas de conflit).
- Express déduit le moteur de l'extension du fichier (`index.ejs`) ou du réglage `view engine`. Pour associer une autre extension à un moteur : `app.engine('html', ejs.renderFile)`.
- `res.render(vue, données, callback)` accepte un callback `(error, html)` si vous voulez traiter l'erreur ou le HTML vous-même. Sans callback, une erreur de rendu est transmise au gestionnaire d'erreurs.
- En production (`NODE_ENV=production`), les vues compilées sont **mises en cache** : une modification d'un template n'est visible qu'après redémarrage.

## Syntaxe d'EJS

| Balise | Rôle |
|--------|------|
| `<%= valeur %>` | Affiche la valeur **en échappant** le HTML (sûr) |
| `<%- valeur %>` | Affiche la valeur **sans échapper** (à réserver au HTML de confiance) |
| `<% code %>` | Exécute du JavaScript sans rien afficher |
| `<%# commentaire %>` | Commentaire |
| `<%- include('fichier') %>` | Inclut un autre template |

L'échappement protège contre les attaques XSS : si une valeur contient `<script>`, elle sera affichée comme texte au lieu d'être exécutée.

EJS n'a pas de système d'héritage de gabarit intégré : on factorise l'en-tête et le pied de page avec `include`, en passant éventuellement des données :

```html
<!-- views/partials/product-card.ejs -->
<article>
  <h3><%= product.name %></h3>
  <p><%= product.price %> EUR</p>
</article>
```

```html
<!-- dans views/index.ejs -->
<% products.forEach((product) => { %>
  <%- include('partials/product-card', { product }) %>
<% }) %>
```

> **Attention.** `<%-` n'échappe pas : l'utiliser avec une valeur saisie par un utilisateur ouvre la porte aux attaques XSS. Réservez-le à `include(...)` et à du HTML que vous avez vous-même produit.

## `app.locals` et `res.locals`

| Objet | Durée de vie | Usage |
|-------|--------------|-------|
| `app.locals` | Toute la vie de l'application | Nom du site, constantes, fonctions utilitaires |
| `res.locals` | Une seule requête | Utilisateur connecté, message flash |

```js
// fragment : rendre l'utilisateur disponible dans toutes les vues
app.use((req, res, next) => {
  res.locals.currentUser = req.user ?? null;
  next();
});
```

## Autres moteurs

Express fonctionne avec Pug, Handlebars (`hbs`, `express-handlebars`), Nunjucks, Mustache, etc. Le principe reste identique : `app.set('view engine', ...)` puis `res.render(...)`.

## Quand utiliser (ou non) un moteur de templates

- **Utilisez-en un** pour un site rendu côté serveur (blog, administration, e-mails HTML).
- **Inutile** si votre front-end est une application React, Angular ou Vue : Express n'envoie alors que du JSON.

---

# La gestion des erreurs

## Les trois sources d'erreurs

1. **Erreurs synchrones** : une exception levée dans un gestionnaire. Express l'attrape.
2. **Erreurs asynchrones** : promesses rejetées. Express 5 les attrape automatiquement.
3. **Erreurs transmises** : vous appelez `next(error)` vous-même.

## Le middleware d'erreur

Il a **quatre paramètres**. Express reconnaît un middleware d'erreur à ce nombre d'arguments : ne supprimez jamais `next`, même inutilisé.

```js
// fichier complet : erreurs.js
import express from 'express';

const app = express();

app.get('/crash', (req, res) => {
  throw new Error('Quelque chose a mal tourné');
});

app.get('/async-crash', async (req, res) => {
  await Promise.reject(new Error('Promesse rejetée')); // gérée automatiquement par Express 5
});

app.get('/manual', (req, res, next) => {
  next(new Error('Erreur transmise manuellement'));
});

// 404 : après toutes les routes
app.use((req, res) => {
  res.status(404).json({ error: 'Route introuvable' });
});

// middleware d'erreur : TOUJOURS en dernier
app.use((err, req, res, next) => {
  console.error('Erreur interceptée :', err.message);

  if (res.headersSent) {
    return next(err); // la réponse est déjà commencée : on délègue au gestionnaire par défaut
  }

  res.status(err.status ?? 500).json({
    error: err.message,
  });
});

app.listen(3000, () => console.log('http://localhost:3000/crash'));
```

## Une classe d'erreur personnalisée

On crée ses propres erreurs avec un code HTTP associé, pour que le gestionnaire central réponde correctement.

```js
// fichier complet : app-error.js
import express from 'express';

class AppError extends Error {
  constructor(message, status = 500, details = undefined) {
    super(message);
    this.name = 'AppError';
    this.status = status;
    this.details = details;
  }
}

const users = [{ id: 1, name: 'Awa' }];

const app = express();
app.use(express.json());

app.get('/users/:id', (req, res) => {
  const user = users.find((u) => u.id === Number(req.params.id));
  if (!user) throw new AppError('Utilisateur introuvable', 404);
  res.json(user);
});

app.post('/users', (req, res) => {
  const { name } = req.body ?? {};
  if (!name) throw new AppError('Données invalides', 400, { name: 'Le nom est obligatoire' });
  const user = { id: users.length + 1, name };
  users.push(user);
  res.status(201).json(user);
});

app.use((req, res, next) => {
  next(new AppError(`Route introuvable : ${req.method} ${req.originalUrl}`, 404));
});

app.use((err, req, res, next) => {
  const status = err.status ?? 500;
  if (status >= 500) console.error(err); // erreur inattendue : on garde la trace complète

  res.status(status).json({
    error: status >= 500 ? 'Erreur interne du serveur' : err.message,
    details: err.details,
  });
});

app.listen(3000, () => console.log('http://localhost:3000/users/1'));
```

Pourquoi ne pas révéler le message d'une erreur 500 ? Il peut contenir des informations internes (chemins, requêtes SQL) utiles à un attaquant. On le journalise côté serveur, et on envoie un message générique au client.

## Comment Express propage une erreur

```mermaid
flowchart TD
    A["throw, promesse rejetée ou next(erreur)"] --> B["Express ignore les entrées normales de la pile"]
    B --> C{"Middleware à 4 paramètres plus loin ?"}
    C -->|"oui"| D["Exécution de ce middleware d'erreur"]
    D -->|"next(erreur)"| C
    D -->|"res.json(...)"| E["Réponse envoyée"]
    C -->|"non"| F["Gestionnaire d'erreurs par défaut d'Express"]
```

On peut chaîner plusieurs middlewares d'erreur, chacun ayant un rôle : le premier journalise puis appelle `next(err)`, le second construit la réponse.

```js
// fragment
app.use((err, req, res, next) => {
  console.error(`[${req.method} ${req.originalUrl}]`, err); // 1. journalisation
  next(err);                                                // on transmet au suivant
});

app.use((err, req, res, next) => {
  res.status(err.status ?? 500).json({ error: 'Une erreur est survenue' }); // 2. réponse
});
```

## Le gestionnaire d'erreurs par défaut

Si aucun middleware d'erreur ne traite l'erreur, Express utilise son gestionnaire final : il lit `err.status` ou `err.statusCode` (valeur entre 400 et 599, sinon 500), répond avec une page HTML minimale, et inclut la **pile d'appels** (stack trace) sauf si `NODE_ENV` vaut `production`. Si les en-têtes sont déjà partis, il ferme la connexion. Une API doit toujours définir son propre gestionnaire pour renvoyer du JSON cohérent et ne rien révéler de l'interne.

## Erreurs dans les callbacks et les événements

Express 5 attrape les exceptions synchrones et les promesses rejetées. Une exception levée dans un **callback** (ancienne API Node) se produit en dehors du cycle d'Express : elle n'est pas capturée et peut faire tomber le processus.

```js
// fichier complet : callbacks.js
import express from 'express';
import fs from 'node:fs';
import { readFile } from 'node:fs/promises';

const app = express();

// Ancien style : l'erreur doit être transmise à la main
app.get('/legacy', (req, res, next) => {
  fs.readFile('data.json', 'utf8', (error, content) => {
    if (error) return next(error); // sans cette ligne, l'erreur serait perdue
    res.type('json').send(content);
  });
});

// Style moderne : l'API à promesses rend le code linéaire et sûr
app.get('/modern', async (req, res) => {
  const content = await readFile('data.json', 'utf8'); // une erreur est transmise automatiquement
  res.type('json').send(content);
});

app.use((err, req, res, next) => {
  res.status(500).json({ error: err.code ?? 'Erreur' });
});

app.listen(3000, () => console.log('http://localhost:3000/modern'));
```

Quand une bibliothèque n'offre que des callbacks, convertissez-la avec `util.promisify`.

## Erreurs attendues et bogues

Deux familles d'erreurs demandent des traitements différents :

| Famille | Exemples | Traitement |
|---------|----------|------------|
| Erreurs **attendues** (opérationnelles) | Ressource absente, données invalides, droits insuffisants, base momentanément indisponible | Réponse 4xx ou 503 avec un message clair |
| **Bogues** (erreurs de programmation) | `TypeError`, propriété lue sur `undefined`, requête SQL erronée | Journalisation complète, réponse 500 générique, correction du code |

La classe `AppError` de ce chapitre représente la première famille ; toute autre erreur est traitée comme un bogue (statut 500 par défaut). C'est pourquoi le gestionnaire central masque le message des erreurs 500.

## Erreurs de l'analyseur JSON

Un JSON mal formé déclenche une erreur de statut 400 avec `err.type === 'entity.parse.failed'`. Une charge trop volumineuse donne `entity.too.large` (413).

```js
// fragment : dans le middleware d'erreur
if (err.type === 'entity.parse.failed') {
  return res.status(400).json({ error: 'JSON invalide' });
}
```

## Erreurs asynchrones en Express 4 (à connaître)

Dans Express 4, une promesse rejetée n'était **pas** attrapée. On devait écrire `try/catch` avec `next(error)`, ou un enrobage. En Express 5 ce n'est plus nécessaire :

```js
// Express 4 (ancien style)
app.get('/users', async (req, res, next) => {
  try {
    res.json(await getUsers());
  } catch (error) {
    next(error);
  }
});

// Express 5 (moderne)
app.get('/users', async (req, res) => {
  res.json(await getUsers());
});
```

## Erreurs hors d'Express

Certaines erreurs échappent à Express (code qui s'exécute en dehors d'une requête, callbacks non liés à Express). Gardez un filet de sécurité au niveau du processus :

```js
process.on('unhandledRejection', (reason) => {
  console.error('Promesse rejetée non gérée :', reason);
  process.exit(1); // comportement par défaut de Node depuis la version 15 : on le conserve explicitement
});

process.on('uncaughtException', (error) => {
  console.error('Exception non attrapée :', error);
  process.exit(1); // l'état de l'application est incertain : on redémarre proprement
});
```

En production, un gestionnaire de processus (PM2, Docker, systemd) relance l'application après un arrêt.

Ces gestionnaires sont un **dernier recours** pour journaliser avant l'arrêt, pas un moyen de continuer à fonctionner : après une exception non attrapée, l'état du processus (connexions, variables partagées) est imprévisible. Ne les utilisez pas pour « faire taire » les erreurs.

## Les statuts d'erreur à utiliser

| Situation | Code |
|-----------|------|
| Données mal formées ou invalides | 400 ou 422 |
| Non authentifié | 401 |
| Authentifié mais interdit | 403 |
| Ressource inexistante | 404 |
| Conflit (e-mail déjà utilisé) | 409 |
| Trop de requêtes | 429 |
| Bug du serveur | 500 |
| Service indisponible | 503 |

---

# Valider les données reçues

**Règle d'or : ne faites jamais confiance aux données du client.** Tout ce qui arrive dans `req.body`, `req.query`, `req.params` et `req.headers` peut être faux, absent ou malveillant.

## Validation manuelle

```js
// fragment
app.post('/products', (req, res) => {
  const { name, price } = req.body ?? {};
  const errors = {};

  if (typeof name !== 'string' || name.trim().length < 2) {
    errors.name = 'Le nom doit contenir au moins 2 caractères';
  }
  if (typeof price !== 'number' || price <= 0) {
    errors.price = 'Le prix doit être un nombre positif';
  }
  if (Object.keys(errors).length > 0) {
    return res.status(422).json({ errors });
  }

  res.status(201).json({ name: name.trim(), price });
});
```

## Validation, assainissement et autorisation

Trois notions voisines ne doivent pas être confondues :

| Notion | Question posée | Exemple |
|--------|----------------|---------|
| Validation | La donnée a-t-elle la forme attendue ? | `email` est une chaîne qui ressemble à une adresse |
| Assainissement (*sanitization*) | Comment la rendre sûre ou normalisée ? | Supprimer les espaces, mettre en minuscules |
| Autorisation | Cet utilisateur a-t-il le droit d'agir ? | Il est propriétaire de la ressource |

Validez à **plusieurs niveaux** : la forme des entrées dans un middleware (types, longueurs, formats), les règles métier dans le service (« cet e-mail est-il déjà utilisé ? »), et les contraintes de la base de données (colonne `UNIQUE`) comme dernier filet de sécurité.

## Validation avec une bibliothèque (Zod)

Les bibliothèques décrivent la forme attendue (un **schéma**), puis valident et convertissent.

```bash
npm install zod
```

```js
// fichier complet : zod-validation.js
import express from 'express';
import { z } from 'zod';

const productSchema = z.object({
  name: z.string().trim().min(2, 'Au moins 2 caractères'),
  price: z.number().positive('Doit être positif'),
  tags: z.array(z.string()).default([]),
});

// middleware réutilisable
function validateBody(schema) {
  return (req, res, next) => {
    const result = schema.safeParse(req.body);
    if (!result.success) {
      return res.status(422).json({
        error: 'Validation échouée',
        issues: result.error.issues.map((i) => ({ field: i.path.join('.'), message: i.message })),
      });
    }
    req.body = result.data; // données nettoyées et typées
    next();
  };
}

const app = express();
app.use(express.json());

app.post('/products', validateBody(productSchema), (req, res) => {
  res.status(201).json(req.body);
});

app.listen(3000, () => console.log('POST http://localhost:3000/products'));
```

Les exemples utilisent Zod 4 (`z.email()` est disponible à partir de cette version).

### Valider `params` et `query`

Les paramètres d'URL sont toujours des chaînes : le schéma doit les **convertir** (`z.coerce`). Comme `req.query` est en lecture seule en Express 5, on ne réécrit pas cet objet : on stocke le résultat ailleurs (c'est le rôle de `req.validated` dans le projet complet).

```js
// fragment
const listQuerySchema = z.object({
  page: z.coerce.number().int().min(1).default(1),
  limit: z.coerce.number().int().min(1).max(100).default(20),
});

app.get('/products', (req, res) => {
  const result = listQuerySchema.safeParse(req.query);
  if (!result.success) {
    return res.status(400).json({ error: 'Paramètres de requête invalides' });
  }
  const { page, limit } = result.data; // des nombres, avec valeurs par défaut
  res.json({ page, limit });
});
```

Deux comportements de Zod à connaître :

- un `z.object` **supprime** par défaut les clés inconnues, ce qui limite l'affectation de masse ; utilisez `.strict()` pour les **refuser** avec une erreur ;
- `z.coerce.number()` convertit aussi une chaîne vide en `0` : ajoutez `.min(1)` ou une autre borne lorsque 0 n'est pas valide.

Le choix entre **400** et **422** relève d'une convention d'équipe : 400 pour une requête mal formée (JSON invalide, paramètre manquant), 422 pour une requête bien formée dont le contenu est sémantiquement invalide. L'essentiel est de choisir une règle et de la garder partout.

## Autres solutions

- **express-validator** : chaînes de validations sous forme de middlewares (`body('email').isEmail()`).
- **Joi**, **Yup**, **Valibot**, **AJV** (schémas JSON Schema).

Exemple avec `express-validator`, où chaque règle est un middleware :

```js
// fragment
import { body, validationResult } from 'express-validator';

app.post(
  '/users',
  body('email').isEmail().normalizeEmail(),
  body('password').isLength({ min: 8 }),
  (req, res) => {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(422).json({ errors: errors.array() });
    }
    res.status(201).json({ email: req.body.email });
  }
);
```

Le choix entre schéma (Zod, Valibot) et chaînes de validation (express-validator) est une question de style d'équipe ; les schémas ont l'avantage de produire aussi les types TypeScript (section « Express avec TypeScript »).

## Quoi valider

| Source | À contrôler |
|--------|-------------|
| `req.params` | Format (entier, UUID) |
| `req.query` | Présence, type, bornes (`limit` ne doit pas valoir 1 000 000) |
| `req.body` | Champs obligatoires, types, longueurs, formats |
| `req.headers` | Jeton, type de contenu |
| Fichiers | Taille, type MIME, extension |

---

# Construire une API REST

## Qu'est-ce que REST ?

REST est un **style d'architecture** pour les API web. Les idées principales :

- Chaque **ressource** (utilisateur, produit, commande) a une **URL** : `/users`, `/users/42`.
- On agit sur la ressource avec les **méthodes HTTP** (GET lire, POST créer, PUT/PATCH modifier, DELETE supprimer).
- Le serveur ne garde pas d'état de conversation : chaque requête contient tout ce qu'il faut (sans état, *stateless*).
- Les réponses utilisent des **codes de statut** parlants et un format commun (JSON).

## Conventions de nommage des routes

| Action | Méthode et URL | Statut de succès |
|--------|----------------|-------------------|
| Lister | `GET /products` | 200 |
| Lire un élément | `GET /products/:id` | 200 (ou 404) |
| Créer | `POST /products` | 201 |
| Remplacer | `PUT /products/:id` | 200 |
| Modifier en partie | `PATCH /products/:id` | 200 |
| Supprimer | `DELETE /products/:id` | 204 |
| Sous-ressource | `GET /users/:id/orders` | 200 |

Règles :

- Utiliser des **noms au pluriel**, pas des verbes : `/products`, pas `/getProducts`.
- Écrire les URL en minuscules, avec des tirets : `/order-items`.
- Un `POST` qui crée renvoie **201** et idéalement l'en-tête `Location` vers la nouvelle ressource.

## Concevoir ses ressources

Une ressource est un **nom** qui désigne une entité du domaine. Quelques règles de conception :

- identifiez d'abord les entités (utilisateurs, commandes, produits), puis donnez-leur une URL de collection (`/orders`) et une URL d'élément (`/orders/42`) ;
- limitez l'imbrication à deux niveaux : `/users/42/orders` est lisible, `/users/42/orders/7/items/3` ne l'est plus. Préférez alors `/order-items/3` ou un filtre (`/orders/7/items`) ;
- lorsqu'une action ne se réduit pas à créer, lire, modifier ou supprimer, modélisez-la comme une sous-ressource ou un événement : `POST /orders/42/cancellation` ou `POST /orders/42/payments` plutôt que `POST /cancelOrder` ;
- les identifiants exposés peuvent être des entiers incrémentaux (simples, mais devinables) ou des UUID (opaques). Quel que soit le choix, ne comptez jamais sur l'opacité d'un identifiant pour protéger une ressource : vérifiez toujours les droits (section « Le contrôle d'accès à une ressource »).

## Filtrer, trier et rechercher

Les opérations de lecture sur une collection se pilotent par des paramètres de requête, jamais par de nouvelles routes :

| Besoin | Convention courante |
|--------|---------------------|
| Filtrer | `GET /tasks?done=false&priority=high` |
| Trier | `GET /tasks?sort=createdAt` ou `sort=-createdAt` (tri décroissant) |
| Rechercher | `GET /tasks?q=express` |
| Limiter les champs | `GET /users?fields=id,name` |

Comme pour tout paramètre client, **la liste des champs filtrables ou triables est une liste blanche** : le tri de l'exemple CRUD n'accepte que `id`, `name` et `price`.

## Un CRUD complet en mémoire

CRUD signifie Create, Read, Update, Delete. Cet exemple stocke les données dans un tableau, pour se concentrer sur Express (la base de données arrive section « Accéder à une base de données »).

```js
// fichier complet : api-products.js
import express from 'express';

const app = express();
app.use(express.json());

let products = [
  { id: 1, name: 'Stylo', price: 1.5, category: 'papeterie' },
  { id: 2, name: 'Cahier', price: 3, category: 'papeterie' },
  { id: 3, name: 'Sac', price: 25, category: 'accessoires' },
];
let nextId = 4;

// LIRE tous (avec filtre, tri et pagination)
app.get('/products', (req, res) => {
  const { category, sort = 'id', order = 'asc' } = req.query;
  const page = Math.max(Number(req.query.page) || 1, 1);
  const limit = Math.min(Math.max(Number(req.query.limit) || 10, 1), 100);

  let result = [...products];

  if (category) {
    result = result.filter((p) => p.category === category);
  }

  const allowedSort = ['id', 'name', 'price'];
  if (allowedSort.includes(sort)) {
    result.sort((a, b) => (a[sort] > b[sort] ? 1 : -1));
    if (order === 'desc') result.reverse();
  }

  const total = result.length;
  const start = (page - 1) * limit;
  const data = result.slice(start, start + limit);

  res.json({
    data,
    meta: { page, limit, total, totalPages: Math.ceil(total / limit) },
  });
});

// LIRE un seul
app.get('/products/:id', (req, res) => {
  const product = products.find((p) => p.id === Number(req.params.id));
  if (!product) return res.status(404).json({ error: 'Produit introuvable' });
  res.json(product);
});

// CRÉER
app.post('/products', (req, res) => {
  const { name, price, category } = req.body ?? {};
  if (typeof name !== 'string' || !name.trim() || typeof price !== 'number' || price <= 0) {
    return res.status(422).json({ error: 'name (texte) et price (nombre positif) sont obligatoires' });
  }
  const product = { id: nextId++, name: name.trim(), price, category: category ?? 'divers' };
  products.push(product);
  res.status(201).location(`/products/${product.id}`).json(product);
});

// REMPLACER (PUT : tous les champs sont attendus)
app.put('/products/:id', (req, res) => {
  const index = products.findIndex((p) => p.id === Number(req.params.id));
  if (index === -1) return res.status(404).json({ error: 'Produit introuvable' });

  const { name, price, category } = req.body ?? {};
  if (typeof name !== 'string' || typeof price !== 'number' || typeof category !== 'string') {
    return res.status(422).json({ error: 'name, price et category sont obligatoires pour PUT' });
  }
  products[index] = { id: products[index].id, name, price, category };
  res.json(products[index]);
});

// MODIFIER en partie (PATCH : seulement les champs envoyés)
app.patch('/products/:id', (req, res) => {
  const product = products.find((p) => p.id === Number(req.params.id));
  if (!product) return res.status(404).json({ error: 'Produit introuvable' });

  const allowed = ['name', 'price', 'category']; // liste blanche : on ignore le reste
  for (const key of allowed) {
    if (req.body?.[key] !== undefined) product[key] = req.body[key];
  }
  res.json(product);
});

// SUPPRIMER
app.delete('/products/:id', (req, res) => {
  const before = products.length;
  products = products.filter((p) => p.id !== Number(req.params.id));
  if (products.length === before) return res.status(404).json({ error: 'Produit introuvable' });
  res.status(204).end();
});

app.use((req, res) => res.status(404).json({ error: 'Route introuvable' }));

app.listen(3000, () => console.log('API sur http://localhost:3000/products'));
```

Tests avec curl :

```bash
curl "http://localhost:3000/products?category=papeterie&sort=price&order=desc"
curl -X POST http://localhost:3000/products -H "Content-Type: application/json" -d '{"name":"Règle","price":2}'
curl -X PATCH http://localhost:3000/products/1 -H "Content-Type: application/json" -d '{"price":2}'
curl -X DELETE http://localhost:3000/products/2 -i
```

## PUT ou PATCH ?

- `PUT` **remplace** la ressource entière : on envoie tous les champs.
- `PATCH` **modifie** seulement les champs envoyés.

Utiliser une **liste blanche** de champs autorisés (comme `allowed` ci-dessus) évite l'attaque d'affectation de masse (*mass assignment*), où un client envoie par exemple `"role": "admin"` pour s'attribuer des droits.

## Pagination

Deux méthodes courantes :

| Méthode | Principe | Avantage | Inconvénient |
|---------|----------|----------|--------------|
| Par page (`?page=2&limit=10`) | Décalage calculé (`skip = (page - 1) * limit`) | Simple, navigation par numéros | Lente sur de très grandes tables |
| Par curseur (`?after=id123`) | On repart du dernier élément vu | Rapide et stable | Pas d'accès direct à la page N |

Toujours **borner** `limit` (ici maximum 100) pour empêcher un client de demander toute la base.

Exemple de pagination par curseur, où `events` est un tableau trié par `id` croissant :

```js
// fragment
app.get('/events', (req, res) => {
  const limit = Math.min(Number(req.query.limit) || 20, 100);
  const after = Number(req.query.after) || 0; // identifiant du dernier élément déjà reçu

  // on lit un élément de plus pour savoir s'il existe une page suivante
  const items = events.filter((event) => event.id > after).slice(0, limit + 1);
  const hasMore = items.length > limit;
  const data = hasMore ? items.slice(0, limit) : items;

  res.json({ data, meta: { nextCursor: hasMore ? data.at(-1).id : null } });
});
```

Le client réutilise `nextCursor` comme valeur de `after`. Contrairement à la pagination par page, l'ajout d'éléments pendant la navigation ne provoque ni doublons ni éléments manquants. Avec une base de données, le curseur correspond à une condition `WHERE id > $1 ORDER BY id LIMIT $2`, qui s'appuie sur un index.

## Format de réponse cohérent

Choisissez une forme et gardez-la partout :

```json
{ "data": [ ... ], "meta": { "page": 1, "total": 42 } }
```

```json
{ "error": "Message lisible", "details": { "champ": "problème" } }
```

### Un format d'erreur standard : Problem Details

La norme **RFC 9457** (« Problem Details for HTTP APIs ») définit un format d'erreur JSON commun, avec le type de média `application/problem+json`. L'adopter évite d'inventer un format propre à chaque API.

```json
{
  "type": "about:blank",
  "title": "Validation échouée",
  "status": 422,
  "detail": "Le champ email est invalide",
  "instance": "/api/users"
}
```

```js
// fragment : dans le middleware d'erreur
res
  .status(status)
  .type('application/problem+json')
  .json({ type: 'about:blank', title: message, status, detail: err.details });
```

Les champs `type`, `title`, `status`, `detail` et `instance` sont définis par la norme ; vous pouvez y ajouter vos propres champs (par exemple `errors` pour le détail des champs invalides). Choisir ce format ou celui du cours (`{ error, details }`) relève d'un choix d'équipe : l'important est la cohérence.

### Requêtes conditionnelles et concurrence optimiste

Deux clients qui modifient la même ressource peuvent écraser mutuellement leurs changements. Avec un `ETag` retourné par `GET`, le client peut envoyer `If-Match` lors du `PUT` ; si la ressource a changé entre-temps, le serveur répond **412 Precondition Failed**. Pour les lectures, `If-None-Match` permet au serveur de répondre **304** sans corps (section « Le cache HTTP »).

## Versionner l'API

Pour pouvoir changer l'API sans casser les anciens clients, placez la version dans l'URL :

```js
import v1Routes from './routes/v1/index.js';
import v2Routes from './routes/v2/index.js';

app.use('/api/v1', v1Routes);
app.use('/api/v2', v2Routes);
```

Plusieurs stratégies existent :

| Stratégie | Exemple | Remarque |
|-----------|---------|----------|
| Chemin | `/api/v1/users` | La plus répandue, lisible, simple à router |
| En-tête dédié | `Api-Version: 2` | URL stable, mais moins visible et plus difficile à tester au navigateur |
| Type de média | `Accept: application/vnd.monapp.v2+json` | Fidèle à HTTP, plus complexe à mettre en oeuvre |

Ne créez une nouvelle version que pour un changement **incompatible** (suppression ou renommage d'un champ, changement de sens). L'ajout d'un champ optionnel est compatible. Lors de l'arrêt d'une version, annoncez-le avec un en-tête `Sunset` (RFC 8594) et une documentation de migration.

## Documenter l'API

Une API doit être documentée. L'outil standard est **OpenAPI** (Swagger) : un fichier décrivant routes, paramètres et réponses, que `swagger-ui-express` transforme en page interactive.

Un fichier OpenAPI minimal décrit une route ainsi :

```json
{
  "openapi": "3.0.3",
  "info": { "title": "API produits", "version": "1.0.0" },
  "paths": {
    "/products/{id}": {
      "get": {
        "summary": "Lire un produit",
        "parameters": [{ "name": "id", "in": "path", "required": true, "schema": { "type": "integer" } }],
        "responses": { "200": { "description": "Le produit" }, "404": { "description": "Produit introuvable" } }
      }
    }
  }
}
```

```js
// fragment : page interactive de documentation
import { readFile } from 'node:fs/promises';
import swaggerUi from 'swagger-ui-express';

const spec = JSON.parse(await readFile(new URL('./openapi.json', import.meta.url), 'utf8'));
app.use('/docs', swaggerUi.serve, swaggerUi.setup(spec));
```

En production, décidez si la documentation doit être publique ; pour une API interne, protégez-la comme n'importe quelle autre route.

---

# Organiser un projet Express

## Pourquoi organiser ?

Un seul fichier de 800 lignes est impossible à maintenir. On sépare les responsabilités.

## Une structure recommandée

```text
mon-api/
  package.json
  .env                      (secrets locaux, jamais dans Git)
  .gitignore
  src/
    server.js               (démarre le serveur)
    app.js                  (construit l'application Express)
    config/
      index.js              (lecture des variables d'environnement)
    routes/
      index.js              (assemble les routeurs)
      users.routes.js
    controllers/
      users.controller.js   (reçoit req, appelle le service, envoie res)
    services/
      users.service.js      (logique métier, accès aux données)
    middlewares/
      auth.js
      error-handler.js
      validate.js
    utils/
      app-error.js
  tests/
    users.test.js
```

## Deux façons d'organiser : par couche ou par fonctionnalité

La structure précédente regroupe les fichiers **par type technique** (tous les contrôleurs ensemble). Une autre organisation les regroupe **par fonctionnalité métier** :

```text
src/
  modules/
    users/
      users.routes.js
      users.controller.js
      users.service.js
      users.schema.js
    tasks/
      tasks.routes.js
      tasks.controller.js
      tasks.service.js
      tasks.schema.js
  shared/
    middlewares/
    errors.js
  app.js
  server.js
```

| Critère | Par couche | Par fonctionnalité |
|---------|------------|--------------------|
| Lecture initiale | Très simple pour un petit projet | Un peu plus de dossiers |
| Modifier une fonctionnalité | Fichiers dispersés dans plusieurs dossiers | Tout est au même endroit |
| Croissance du projet | Les dossiers deviennent longs | Chaque module reste compact |
| Extraction en service séparé | Difficile | Plus facile |

Il s'agit d'un **choix d'architecture**, pas d'une règle d'Express (la documentation officielle n'impose aucune structure). Pour un projet d'apprentissage ou une petite API, l'organisation par couche suffit ; pour une application qui grandit, l'organisation par fonctionnalité est souvent préférée. L'important est de choisir une convention et de s'y tenir.

## Conventions de nommage

| Élément | Convention | Exemple |
|---------|------------|---------|
| Dossiers et fichiers | minuscules, tirets, suffixe de rôle | `users.routes.js`, `error-handler.js` |
| Variables et fonctions | `camelCase`, verbes pour les fonctions | `findUserById`, `createTask` |
| Classes | `PascalCase` | `AppError` |
| Constantes de configuration | `UPPER_SNAKE_CASE` | `JWT_SECRET` |
| URL | minuscules, tirets, pluriel | `/order-items` |
| Variables d'environnement | `UPPER_SNAKE_CASE` | `DATABASE_URL` |

Ces conventions sont celles de la **communauté Node.js**, pas des obligations techniques ; elles rendent le code prévisible pour toute l'équipe.

## Les imports en modules ES

Avec les modules ES, un import relatif doit citer l'extension, et un dossier n'est pas résolu automatiquement vers son `index.js` :

```js
// MAUVAIS : provoque ERR_MODULE_NOT_FOUND
import usersRoutes from './routes/users.routes';
import routes from './routes';
```

```js
// BON : extension citée, fichier index.js explicite
import usersRoutes from './routes/users.routes.js';
import routes from './routes/index.js';
```

Un fichier `routes/index.js` sert couramment à **assembler les routeurs** :

```js
// fichier : src/routes/index.js
import { Router } from 'express';
import usersRoutes from './users.routes.js';
import tasksRoutes from './tasks.routes.js';

const router = Router();

router.use('/users', usersRoutes);
router.use('/tasks', tasksRoutes);

export default router;
```

Ainsi `app.js` ne contient qu'une ligne : `app.use('/api', routes)`. Node propose aussi des **alias d'import** (*subpath imports*) pour éviter les chemins `../../..` : dans `package.json`, `"imports": { "#services/*": "./src/services/*" }` permet d'écrire `import * as usersService from '#services/users.service.js'`.

## Le rôle de chaque couche

```mermaid
flowchart LR
    R[Route] --> M[Middlewares : auth, validation]
    M --> C[Contrôleur]
    C --> S[Service]
    S --> D[(Base de données)]
    C --> RES[Réponse HTTP]
```

| Couche | Responsabilité | Ne doit PAS |
|--------|----------------|-------------|
| Route | Associer URL + méthode aux middlewares et au contrôleur | Contenir de la logique |
| Contrôleur | Lire `req`, appeler le service, écrire `res` | Parler directement à la base |
| Service | Règles métier, accès aux données | Connaître `req` ni `res` |
| Middleware | Traitements transversaux | Contenir la logique métier d'une seule route |

Quelques principes qui découlent de ce tableau :

- un **contrôleur mince** : il traduit HTTP vers un appel de service, et le résultat vers HTTP. Un contrôleur qui contient des boucles, des calculs et des requêtes SQL est devenu un « gros contrôleur », difficile à tester ;
- un **service indépendant d'Express** : il reçoit des valeurs simples (`ownerId`, `data`) et lève des erreurs métier (`AppError`). On peut ainsi le réutiliser (tâche planifiée, script) et le tester sans serveur ;
- on peut ajouter une couche **dépôt** (*repository*) qui isole les requêtes à la base (section « Accéder à une base de données ») ;
- la validation de la **forme** des entrées se fait dans un middleware, la validation des **règles métier** dans le service.

## Séparer `app.js` et `server.js`

`app.js` **construit** l'application et l'exporte. `server.js` **démarre** l'écoute. Cette séparation permet de tester l'application sans ouvrir de port (section « Tester une application Express »).

```js
// src/app.js
import express from 'express';
import usersRoutes from './routes/users.routes.js';
import { notFound, errorHandler } from './middlewares/error-handler.js';

const app = express();

app.use(express.json());
app.use('/api/users', usersRoutes);
app.use(notFound);
app.use(errorHandler);

export default app;
```

```js
// src/server.js
import app from './app.js';
import { config } from './config/index.js';

app.listen(config.port, () => {
  console.log(`Serveur démarré sur le port ${config.port} (${config.env})`);
});
```

Pour faciliter les tests, on peut aller plus loin : transformer `app.js` en **fonction** qui reçoit ses dépendances (injection de dépendances). Dans un test, on lui passe un faux service sans base de données.

```js
// fichier : src/app.js (variante avec injection)
import express from 'express';

export function createApp({ usersService }) {
  const app = express();
  app.use(express.json());

  app.get('/api/users/:id', async (req, res) => {
    const user = await usersService.findById(Number(req.params.id));
    if (!user) return res.status(404).json({ error: 'Utilisateur introuvable' });
    res.json({ data: user });
  });

  return app;
}
```

```js
// fichier : src/server.js
import { createApp } from './app.js';
import * as usersService from './services/users.service.js';

createApp({ usersService }).listen(3000);
```

Cette technique est utilisée dans la section « Tester une application Express ».

## Un exemple complet de couches

```js
// src/services/users.service.js
const users = [{ id: 1, name: 'Awa', email: 'awa@example.com' }];

export function findAll() {
  return users;
}

export function findById(id) {
  return users.find((user) => user.id === id) ?? null;
}

export function create({ name, email }) {
  const user = { id: users.length + 1, name, email };
  users.push(user);
  return user;
}
```

```js
// src/controllers/users.controller.js
import * as usersService from '../services/users.service.js';
import { AppError } from '../utils/app-error.js';

export function listUsers(req, res) {
  res.json({ data: usersService.findAll() });
}

export function getUser(req, res) {
  const user = usersService.findById(Number(req.params.id));
  if (!user) throw new AppError('Utilisateur introuvable', 404);
  res.json({ data: user });
}

export function createUser(req, res) {
  const user = usersService.create(req.body);
  res.status(201).json({ data: user });
}
```

```js
// src/routes/users.routes.js
import { Router } from 'express';
import { listUsers, getUser, createUser } from '../controllers/users.controller.js';

const router = Router();

router.get('/', listUsers);
router.get('/:id', getUser);
router.post('/', createUser);

export default router;
```

```js
// src/utils/app-error.js
export class AppError extends Error {
  constructor(message, status = 500) {
    super(message);
    this.status = status;
  }
}
```

```js
// src/middlewares/error-handler.js
import { AppError } from '../utils/app-error.js';

export function notFound(req, res, next) {
  next(new AppError(`Route introuvable : ${req.method} ${req.originalUrl}`, 404));
}

export function errorHandler(err, req, res, next) {
  const status = err.status ?? 500;
  if (status >= 500) console.error(err);
  res.status(status).json({ error: status >= 500 ? 'Erreur interne du serveur' : err.message });
}
```

## Les variables d'environnement

Les réglages qui changent selon l'environnement (port, URL de la base, clés secrètes) ne doivent **pas** être écrits dans le code. On les lit depuis l'environnement.

Fichier `.env` (ne jamais le publier sur Git) :

```text
NODE_ENV=development
PORT=3000
DATABASE_URL=mongodb://localhost:27017/monapp
JWT_SECRET=une-longue-chaine-aleatoire-et-secrete
```

Depuis Node 20.6, on peut charger ce fichier sans bibliothèque :

```bash
node --env-file=.env src/server.js
```

Dans `package.json` :

```json
{
  "scripts": {
    "start": "node --env-file=.env src/server.js",
    "dev": "node --watch --env-file=.env src/server.js"
  }
}
```

Alternative : le paquet `dotenv` (`import 'dotenv/config'` en première ligne).

```js
// src/config/index.js
const required = ['JWT_SECRET'];

for (const name of required) {
  if (!process.env[name]) {
    console.error(`Variable d'environnement manquante : ${name}`);
    process.exit(1); // on refuse de démarrer avec une configuration incomplète
  }
}

export const config = {
  env: process.env.NODE_ENV ?? 'development',
  port: Number(process.env.PORT) || 3000,
  databaseUrl: process.env.DATABASE_URL,
  jwtSecret: process.env.JWT_SECRET,
};
```

Ajoutez toujours `.env` et `node_modules` dans `.gitignore`.

### Valider la configuration au démarrage

Plutôt que de tester les variables une à une, décrivez-les avec un schéma : l'application refuse de démarrer si la configuration est invalide, ce qui évite de découvrir l'erreur en production à la première requête.

```js
// fichier : src/config/index.js (variante avec Zod)
import { z } from 'zod';

const envSchema = z.object({
  NODE_ENV: z.enum(['development', 'test', 'production']).default('development'),
  PORT: z.coerce.number().int().positive().default(3000),
  DATABASE_URL: z.string().min(1),
  JWT_SECRET: z.string().min(32, 'Au moins 32 caractères'),
});

const parsed = envSchema.safeParse(process.env);

if (!parsed.success) {
  for (const issue of parsed.error.issues) {
    console.error(`Configuration invalide : ${issue.path.join('.')} : ${issue.message}`);
  }
  process.exit(1);
}

export const config = Object.freeze({
  env: parsed.data.NODE_ENV,
  port: parsed.data.PORT,
  databaseUrl: parsed.data.DATABASE_URL,
  jwtSecret: parsed.data.JWT_SECRET,
});
```

### Plusieurs environnements

- Commitez un fichier **`.env.example`** listant toutes les variables avec des valeurs factices : il sert de documentation. Le vrai `.env` reste hors de Git.
- Utilisez des fichiers distincts (`.env.test`, `.env.development`) avec `node --env-file=.env.test`.
- Node propose aussi `process.loadEnvFile()` (Node 20.12 et supérieurs) pour charger un fichier depuis le code.
- En production, les secrets proviennent du gestionnaire de secrets ou des variables de l'hébergeur, pas d'un fichier déployé avec le code. C'est le principe de la configuration par l'environnement, un des douze facteurs d'une application déployable (*Twelve-Factor App*).

---

# Cookies et sessions

## Pourquoi des cookies ?

HTTP ne se souvient de rien entre deux requêtes. Pour reconnaître un visiteur, le serveur lui donne un **cookie** : un petit texte que le navigateur renvoie automatiquement à chaque requête vers ce site.

```mermaid
sequenceDiagram
    participant N as Navigateur
    participant S as Serveur
    N->>S: POST /login (identifiants)
    S-->>N: Set-Cookie: sid=abc123
    N->>S: GET /profile (Cookie: sid=abc123)
    S-->>N: Profil de l'utilisateur lié à abc123
```

## Anatomie d'un cookie

Un cookie est transporté par deux en-têtes. Le serveur en crée un avec `Set-Cookie` ; le navigateur le renvoie ensuite dans `Cookie` à chaque requête vers le même site.

```http
HTTP/1.1 200 OK
Set-Cookie: sid=abc123; Path=/; Max-Age=3600; HttpOnly; Secure; SameSite=Lax

GET /profile HTTP/1.1
Cookie: sid=abc123
```

Quelques limites à connaître : un cookie fait environ 4 Ko au maximum ; il est envoyé avec **toutes** les requêtes vers le site (y compris les images et fichiers statiques), donc on y met peu de données ; et les paramètres (`HttpOnly`, `Secure`, `SameSite`) sont des instructions que le navigateur applique, pas des garanties valables pour d'autres clients comme `curl`.

## Lire et écrire des cookies

```bash
npm install cookie-parser
```

```js
// fichier complet : cookies.js
import express from 'express';
import cookieParser from 'cookie-parser';

const app = express();
app.use(cookieParser('un-secret-pour-signer')); // le secret permet les cookies signés

app.get('/set', (req, res) => {
  res.cookie('theme', 'dark', { maxAge: 7 * 24 * 3600 * 1000, httpOnly: true, sameSite: 'lax' });
  res.cookie('visitor', 'awa', { signed: true, httpOnly: true }); // signé : toute modification est détectée
  res.send('Cookies enregistrés');
});

app.get('/read', (req, res) => {
  console.log('Cookies :', req.cookies);        // { theme: 'dark' }
  console.log('Signés :', req.signedCookies);   // { visitor: 'awa' }
  res.json({ theme: req.cookies.theme, visitor: req.signedCookies.visitor });
});

app.get('/clear', (req, res) => {
  res.clearCookie('theme');
  res.send('Cookie supprimé');
});

app.listen(3000, () => console.log('http://localhost:3000/set'));
```

## Les options d'un cookie

| Option | Rôle |
|--------|------|
| `maxAge` | Durée de vie en millisecondes |
| `expires` | Date d'expiration |
| `httpOnly` | Interdit l'accès par JavaScript du navigateur (protège contre le vol par XSS) |
| `secure` | Envoi uniquement en HTTPS |
| `sameSite` | `'strict'`, `'lax'` ou `'none'` : limite l'envoi lors de requêtes venant d'autres sites (protège contre CSRF) |
| `domain` / `path` | Portée du cookie |
| `signed` | Signe le cookie avec le secret de `cookie-parser` |

Un cookie de session ou d'authentification doit presque toujours avoir `httpOnly`, `secure` (en production) et `sameSite`.

> **Important.** Un cookie **signé** (`signed: true`) est protégé contre la modification, pas contre la lecture : son contenu reste visible par le client. Ne placez jamais de secret dans un cookie, même signé. Pour un durcissement supplémentaire, le préfixe `__Host-` (par exemple `__Host-sid`) impose au navigateur d'accepter le cookie uniquement s'il est `Secure`, sans `Domain` et avec `Path=/`.

## Les sessions

Une **session** stocke les données de l'utilisateur **côté serveur**. Le cookie ne contient qu'un **identifiant** de session (aléatoire) : les vraies données restent sur le serveur.

```bash
npm install express-session
```

```js
// fichier complet : sessions.js
import express from 'express';
import session from 'express-session';

const app = express();
app.use(express.json());

app.use(
  session({
    name: 'sid',
    secret: process.env.SESSION_SECRET ?? 'secret-de-developpement-uniquement',
    resave: false,             // ne réécrit pas la session si elle n'a pas changé
    saveUninitialized: false,  // ne crée pas de session vide
    cookie: {
      httpOnly: true,
      secure: process.env.NODE_ENV === 'production',
      sameSite: 'lax',
      maxAge: 1000 * 60 * 60, // 1 heure
    },
  })
);

app.post('/login', (req, res) => {
  const { username, password } = req.body ?? {};
  if (username === 'awa' && password === 'secret') {
    req.session.user = { username }; // stocké côté serveur
    return res.json({ message: 'Connecté' });
  }
  res.status(401).json({ error: 'Identifiants invalides' });
});

app.get('/me', (req, res) => {
  if (!req.session.user) return res.status(401).json({ error: 'Non connecté' });
  res.json(req.session.user);
});

app.post('/logout', (req, res, next) => {
  req.session.destroy((error) => {
    if (error) return next(error);
    res.clearCookie('sid');
    res.json({ message: 'Déconnecté' });
  });
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

### Comment fonctionne une session

```mermaid
sequenceDiagram
    participant N as Navigateur
    participant E as Express (express-session)
    participant S as Stockage (mémoire, Redis...)
    N->>E: POST /login
    E->>S: Création de la session abc123
    E-->>N: Set-Cookie: sid (identifiant signé)
    N->>E: GET /me avec le cookie sid
    E->>S: Lecture de la session abc123
    S-->>E: Données de l'utilisateur
    E-->>N: 200 avec les données
```

Dans le cookie, la valeur est l'identifiant de session **signé** avec `secret` : un client ne peut pas fabriquer un identifiant valide. `req.session` est un objet rechargé à chaque requête ; ses principales méthodes sont `save` (écrit dans le stockage), `regenerate` (nouvel identifiant), `destroy` (supprime la session) et `touch` (prolonge sa durée).

### Éviter la fixation de session

Lors de la connexion, changez l'identifiant de session. Sinon, un attaquant qui a imposé un identifiant connu à la victime pourrait réutiliser la session une fois celle-ci authentifiée.

```js
// fragment : connexion avec renouvellement de l'identifiant
app.post('/login', (req, res, next) => {
  const { username, password } = req.body ?? {};
  if (username !== 'awa' || password !== 'secret') {
    return res.status(401).json({ error: 'Identifiants invalides' });
  }

  req.session.regenerate((error) => {
    if (error) return next(error);
    req.session.user = { username };
    req.session.save((saveError) => {
      if (saveError) return next(saveError);
      res.json({ message: 'Connecté' });
    });
  });
});
```

### Derrière un reverse proxy

Avec `cookie.secure: true`, `express-session` n'envoie le cookie que si la connexion est considérée comme HTTPS. Derrière un proxy qui termine le HTTPS, Express voit du HTTP : il faut régler `app.set('trust proxy', 1)` (section « Les valeurs possibles de `trust proxy` »), sinon la session ne s'établit jamais.

## Attention au stockage des sessions

Par défaut, `express-session` utilise `MemoryStore` : les sessions sont gardées en mémoire du processus. C'est **uniquement pour le développement** : fuite de mémoire, perte à chaque redémarrage, impossible avec plusieurs serveurs. En production, utilisez un stockage externe (Redis avec `connect-redis`, ou une base de données).

Exemple avec Redis (installer `redis` et `connect-redis` ; l'import ci-dessous correspond à `connect-redis` 8, vérifiez la documentation de votre version) :

```js
// fragment
import session from 'express-session';
import { createClient } from 'redis';
import { RedisStore } from 'connect-redis';

const redisClient = createClient({ url: process.env.REDIS_URL });
await redisClient.connect();

app.use(
  session({
    store: new RedisStore({ client: redisClient, prefix: 'sess:' }),
    secret: process.env.SESSION_SECRET,
    resave: false,
    saveUninitialized: false,
    cookie: { httpOnly: true, secure: true, sameSite: 'lax', maxAge: 1000 * 60 * 60 },
  })
);
```

## Sessions ou jetons (JWT) ?

| Critère | Sessions | JWT |
|---------|----------|-----|
| Où est l'état ? | Serveur | Dans le jeton, côté client |
| Révocation | Immédiate (on supprime la session) | Difficile avant l'expiration |
| Idéal pour | Sites web classiques | API consommées par mobile/SPA, services entre eux |
| Mise à l'échelle | Nécessite un stockage partagé | Aucun stockage (sans état) |

## CSRF : comprendre et se protéger

Une attaque **CSRF** (*Cross-Site Request Forgery*) exploite le fait que le navigateur joint automatiquement les cookies à toute requête vers votre site, quelle que soit la page d'où elle part.

```mermaid
sequenceDiagram
    participant V as Victime (connectée à banque.com)
    participant A as Page malveillante
    participant B as banque.com
    V->>A: Visite la page piégée
    A->>V: Formulaire caché pointant vers banque.com/transfer
    V->>B: POST /transfer avec le cookie de session
    B-->>V: Transfert exécuté
```

Protections, à combiner :

- **`SameSite`** : avec `Lax` ou `Strict`, le navigateur n'envoie pas le cookie pour la plupart des requêtes initiées depuis un autre site. C'est la protection de base ;
- **vérifier l'origine** : rejeter les requêtes qui modifient des données dont l'en-tête `Origin` n'est pas le vôtre ;
- **jeton CSRF** : une valeur secrète, liée à la session, que le formulaire renvoie et que le serveur vérifie. Le paquet historique `csurf` est **obsolète** : utilisez une alternative maintenue (`csrf-csrf`, `csrf-sync`) ;
- n'utilisez jamais `GET` pour une action qui modifie des données.

Une API qui s'authentifie uniquement par l'en-tête `Authorization: Bearer ...` n'est pas exposée au CSRF (le navigateur ne joint pas cet en-tête de lui-même), mais elle est exposée au vol du jeton si celui-ci est stocké dans un espace accessible au JavaScript (XSS).

---

# Authentification et autorisation

## Deux notions à ne pas confondre

- **Authentification** : « Qui es-tu ? » (prouver son identité).
- **Autorisation** : « As-tu le droit de faire ça ? » (contrôler les permissions).

Les codes HTTP : **401** si l'utilisateur n'est pas identifié, **403** s'il est identifié mais n'a pas le droit.

## Hacher les mots de passe

Un mot de passe ne se stocke **jamais en clair** ni chiffré de façon réversible : on stocke un **hachage** (empreinte irréversible) avec un algorithme conçu pour les mots de passe : bcrypt, scrypt ou Argon2.

```bash
npm install bcryptjs
```

```js
// fichier complet : hash.js
import bcrypt from 'bcryptjs';

const password = 'MotDePasse123!';

const hash = await bcrypt.hash(password, 12); // 12 = coût (plus c'est élevé, plus c'est lent et sûr)
console.log('Hachage stocké en base :', hash);

console.log('Bon mot de passe :', await bcrypt.compare(password, hash));   // true
console.log('Mauvais mot de passe :', await bcrypt.compare('autre', hash)); // false
```

Le hachage inclut un **sel** (valeur aléatoire) : deux utilisateurs ayant le même mot de passe obtiennent des hachages différents.

Précisions utiles :

- `bcryptjs` est une implémentation JavaScript pure ; le paquet `bcrypt` (module natif) est plus rapide. Les deux produisent des hachages compatibles. Argon2 (paquet `argon2`) est une alternative récente recommandée ;
- bcrypt ne prend en compte que les **72 premiers octets** du mot de passe : imposez une longueur maximale raisonnable ;
- le **coût** (12 ci-dessus) doit être réglé pour que le hachage prenne un temps perceptible (de l'ordre de 100 à 300 ms) sur votre serveur ; il doit être réévalué quand le matériel progresse ;
- la politique de mots de passe recommandée aujourd'hui (NIST SP 800-63B) privilégie la **longueur** et le refus de mots de passe déjà compromis, plus que des règles de composition.

Node fournit aussi `scrypt` dans son module `node:crypto`, ce qui évite une dépendance :

```js
// fichier complet : scrypt-hash.js
import { scrypt, randomBytes, timingSafeEqual } from 'node:crypto';
import { promisify } from 'node:util';

const scryptAsync = promisify(scrypt);

export async function hashPassword(password) {
  const salt = randomBytes(16);
  const key = await scryptAsync(password, salt, 64);
  return `${salt.toString('hex')}:${key.toString('hex')}`; // sel et empreinte stockés ensemble
}

export async function verifyPassword(password, stored) {
  const [saltHex, keyHex] = stored.split(':');
  const key = await scryptAsync(password, Buffer.from(saltHex, 'hex'), 64);
  return timingSafeEqual(key, Buffer.from(keyHex, 'hex')); // comparaison à durée constante
}

const stored = await hashPassword('MotDePasse123!');
console.log(await verifyPassword('MotDePasse123!', stored)); // true
console.log(await verifyPassword('autre', stored));          // false
```

## Authentification par JWT

Un **JSON Web Token** est une chaîne signée contenant des informations (identité, rôle, expiration). Le client la renvoie à chaque requête dans l'en-tête `Authorization: Bearer <jeton>`.

Un JWT a trois parties séparées par des points : `en-tête.contenu.signature`. Le contenu est **lisible** par n'importe qui (il est encodé, pas chiffré) : n'y mettez jamais de secret. La signature garantit qu'il n'a pas été modifié.

```bash
npm install jsonwebtoken bcryptjs
```

```js
// fichier complet : auth-jwt.js
import express from 'express';
import jwt from 'jsonwebtoken';
import bcrypt from 'bcryptjs';

const JWT_SECRET = process.env.JWT_SECRET ?? 'secret-de-developpement-uniquement';
const app = express();
app.use(express.json());

const users = []; // stockage en mémoire pour l'exemple

// --- Inscription ---
app.post('/auth/register', async (req, res) => {
  const { email, password } = req.body ?? {};
  if (!email || !password || password.length < 8) {
    return res.status(422).json({ error: 'email et mot de passe (8 caractères minimum) requis' });
  }
  if (users.some((u) => u.email === email)) {
    return res.status(409).json({ error: 'Cet e-mail est déjà utilisé' });
  }
  const user = {
    id: users.length + 1,
    email,
    passwordHash: await bcrypt.hash(password, 12),
    role: 'user',
  };
  users.push(user);
  res.status(201).json({ id: user.id, email: user.email });
});

// --- Connexion ---
app.post('/auth/login', async (req, res) => {
  const { email, password } = req.body ?? {};
  const user = users.find((u) => u.email === email);
  // même message dans les deux cas : on ne révèle pas si l'e-mail existe
  if (!user || !(await bcrypt.compare(password ?? '', user.passwordHash))) {
    return res.status(401).json({ error: 'Identifiants invalides' });
  }
  const token = jwt.sign({ sub: user.id, role: user.role }, JWT_SECRET, { expiresIn: '15m' });
  res.json({ token });
});

// --- Middleware d'authentification ---
function authenticate(req, res, next) {
  const header = req.get('Authorization') ?? '';
  const [scheme, token] = header.split(' ');
  if (scheme !== 'Bearer' || !token) {
    return res.status(401).json({ error: 'Jeton manquant' });
  }
  try {
    const payload = jwt.verify(token, JWT_SECRET, { algorithms: ['HS256'] }); // on impose l'algorithme attendu
    req.user = { id: payload.sub, role: payload.role };
    next();
  } catch (error) {
    console.error('Jeton refusé :', error.message);
    res.status(401).json({ error: 'Jeton invalide ou expiré' });
  }
}

// --- Middleware d'autorisation ---
function authorize(...roles) {
  return (req, res, next) => {
    if (!roles.includes(req.user.role)) {
      return res.status(403).json({ error: 'Accès interdit' });
    }
    next();
  };
}

// --- Routes protégées ---
app.get('/me', authenticate, (req, res) => {
  res.json({ id: req.user.id, role: req.user.role });
});

app.get('/admin/stats', authenticate, authorize('admin'), (req, res) => {
  res.json({ totalUsers: users.length });
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

Utilisation :

```bash
curl -X POST http://localhost:3000/auth/register -H "Content-Type: application/json" -d '{"email":"awa@example.com","password":"MotDePasse123!"}'
curl -X POST http://localhost:3000/auth/login    -H "Content-Type: application/json" -d '{"email":"awa@example.com","password":"MotDePasse123!"}'
curl http://localhost:3000/me -H "Authorization: Bearer <le jeton reçu>"
```

### Les pièges des JWT

- **Imposez l'algorithme** à la vérification (`algorithms: ['HS256']`) : accepter n'importe quel algorithme annoncé par le jeton a déjà permis des contournements de signature.
- **Un JWT valide ne peut pas être révoqué** avant son expiration sans stockage côté serveur : gardez-le court (5 à 15 minutes).
- Les champs standard (*claims*) utiles : `sub` (identifiant de l'utilisateur), `exp` (expiration, ajouté par `expiresIn`), `iss` et `aud` (émetteur et destinataire, à vérifier dans les architectures à plusieurs services).
- **Où stocker le jeton côté client ?** En mémoire de l'application (perdu au rechargement), en `localStorage` (lisible par tout script de la page, donc vulnérable au XSS), ou dans un cookie `httpOnly` (protégé du XSS, mais soumis au CSRF, d'où `SameSite`). Aucune option n'est sans compromis.
- Le secret de signature doit être long et aléatoire (32 caractères ou plus), propre à l'environnement.

## Le jeton de rafraîchissement

Un jeton d'accès court limite les dégâts en cas de vol, mais obliger l'utilisateur à se reconnecter toutes les 15 minutes est inacceptable. Le **jeton de rafraîchissement** (*refresh token*), longue durée, stocké dans un cookie `httpOnly`, permet d'obtenir un nouveau jeton d'accès. On l'enregistre côté serveur **haché** (ce qui permet de le révoquer) et on le fait **tourner** : chaque utilisation en émet un nouveau et invalide l'ancien.

```js
// fragment : rafraîchissement avec rotation (stockage en mémoire pour l'exemple, cookie-parser requis)
import crypto from 'node:crypto';

const WEEK_MS = 7 * 24 * 3600 * 1000;
const refreshTokens = new Map(); // empreinte du jeton -> { userId, role, expiresAt }

const hashToken = (token) => crypto.createHash('sha256').update(token).digest('hex');

function issueRefreshToken(res, user) {
  const token = crypto.randomBytes(48).toString('base64url'); // valeur aléatoire imprévisible
  refreshTokens.set(hashToken(token), { userId: user.id, role: user.role, expiresAt: Date.now() + WEEK_MS });

  res.cookie('refresh_token', token, {
    httpOnly: true,
    secure: process.env.NODE_ENV === 'production',
    sameSite: 'strict',
    path: '/auth/refresh', // le cookie n'est envoyé que vers cette route
    maxAge: WEEK_MS,
  });
}

app.post('/auth/refresh', (req, res) => {
  const token = req.cookies.refresh_token;
  const key = token ? hashToken(token) : null;
  const record = key ? refreshTokens.get(key) : undefined;

  if (!record || record.expiresAt < Date.now()) {
    return res.status(401).json({ error: 'Jeton de rafraîchissement invalide' });
  }

  refreshTokens.delete(key); // rotation : un jeton ne sert qu'une fois
  issueRefreshToken(res, { id: record.userId, role: record.role });

  const accessToken = jwt.sign({ sub: record.userId, role: record.role }, JWT_SECRET, { expiresIn: '15m' });
  res.json({ token: accessToken });
});
```

En production, remplacez la `Map` par une table de la base ou Redis, avec une date d'expiration ; si un jeton déjà utilisé est présenté de nouveau, c'est le signe d'un vol : révoquez alors toute la famille de jetons de l'utilisateur.

## Connexion via un fournisseur externe (OAuth 2.0 et OpenID Connect)

Pour « Se connecter avec Google ou GitHub », l'application ne reçoit jamais le mot de passe de l'utilisateur. Elle redirige vers le fournisseur, qui authentifie l'utilisateur puis renvoie un **code** temporaire, échangé côté serveur contre des jetons.

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant A as Votre application Express
    participant F as Fournisseur (Google, GitHub)
    U->>A: Clic sur Se connecter avec Google
    A-->>U: Redirection vers le fournisseur
    U->>F: Authentification et consentement
    F-->>U: Redirection vers votre application avec un code
    U->>A: GET /auth/callback?code=...
    A->>F: Échange du code contre des jetons (serveur à serveur)
    F-->>A: Jetons et identité de l'utilisateur
    A-->>U: Session ou jeton de votre application
```

Ce protocole comporte de nombreux points délicats (vérification du paramètre `state`, PKCE, validation des jetons) : utilisez une bibliothèque éprouvée (Passport.js et ses stratégies, `openid-client`) ou un service d'identité, plutôt que de l'implémenter vous-même.

## Bonnes pratiques d'authentification

- Durée de vie courte pour le jeton d'accès (5 à 15 minutes), plus un **jeton de rafraîchissement** à longue durée, stocké dans un cookie `httpOnly`, qui permet d'en obtenir un nouveau.
- Secret JWT long et aléatoire, lu depuis l'environnement.
- Même message d'erreur pour « e-mail inconnu » et « mauvais mot de passe ».
- Limiter les tentatives de connexion (section « Limiter le nombre de requêtes »).
- Imposer HTTPS.
- Pour les connexions « Se connecter avec Google/GitHub » : **Passport.js** (stratégies OAuth) ou un service dédié (Auth0, Keycloak, Clerk).

Un détail souvent négligé : si l'e-mail n'existe pas, le code de connexion revient immédiatement, alors qu'avec un e-mail valide `bcrypt.compare` prend une centaine de millisecondes. Un attaquant peut mesurer cette différence de durée pour deviner quelles adresses sont inscrites. Pour l'éviter, comparez toujours avec un hachage, même factice :

```js
// fragment
const DUMMY_HASH = await bcrypt.hash('mot-de-passe-factice', 12); // calculé une fois au démarrage

const user = users.find((u) => u.email === email);
const hashToCheck = user ? user.passwordHash : DUMMY_HASH;
const passwordOk = await bcrypt.compare(password ?? '', hashToCheck);

if (!user || !passwordOk) {
  return res.status(401).json({ error: 'Identifiants invalides' });
}
```

## Le contrôle d'accès à une ressource

Vérifier le rôle ne suffit pas. Il faut aussi vérifier que la ressource **appartient** à l'utilisateur :

```js
// fragment
app.delete('/posts/:id', authenticate, async (req, res) => {
  const post = await findPostById(Number(req.params.id));
  if (!post) return res.status(404).json({ error: 'Introuvable' });
  if (post.authorId !== req.user.id && req.user.role !== 'admin') {
    return res.status(403).json({ error: 'Ce n\'est pas votre article' });
  }
  await deletePost(post.id);
  res.status(204).end();
});
```

Lorsque les règles se multiplient, centralisez-les dans une table de **permissions** par rôle plutôt que de comparer des noms de rôles dans chaque route :

```js
// fichier : src/middlewares/permissions.js
const permissions = {
  user: ['tasks:read', 'tasks:write'],
  admin: ['tasks:read', 'tasks:write', 'users:manage'],
};

export function requirePermission(permission) {
  return (req, res, next) => {
    const allowed = permissions[req.user?.role] ?? [];
    if (!allowed.includes(permission)) {
      return res.status(403).json({ error: 'Accès interdit' });
    }
    next();
  };
}

// usage : app.delete('/users/:id', authenticate, requirePermission('users:manage'), handler);
```

Cette approche est appelée **RBAC** (*Role-Based Access Control*). Elle ne remplace pas le contrôle de **propriété** ci-dessus (« cette tâche est-elle la mienne ? »), qui dépend de la ressource et se vérifie dans le service.

---

# Accéder à une base de données

Express n'inclut aucune couche base de données. Vous choisissez parmi trois familles de solutions.

| Approche | Exemples | Description |
|----------|----------|-------------|
| Pilote natif | `pg` (PostgreSQL), `mysql2`, `mongodb`, `better-sqlite3` | Vous écrivez les requêtes vous-même |
| ORM / ODM | Mongoose (MongoDB), Sequelize, Prisma, Drizzle, TypeORM | Vous manipulez des objets JavaScript |
| Constructeur de requêtes | Knex | Requêtes SQL écrites en JavaScript |

## Exemple avec MongoDB et Mongoose

Prérequis : un serveur MongoDB lancé localement (ou une base MongoDB Atlas).

```bash
npm install mongoose
```

```js
// fichier complet : api-mongoose.js
import express from 'express';
import mongoose from 'mongoose';

const MONGO_URL = process.env.DATABASE_URL ?? 'mongodb://127.0.0.1:27017/express_demo';

// Schéma = forme des documents
const noteSchema = new mongoose.Schema(
  {
    title: { type: String, required: true, trim: true, minlength: 2 },
    content: { type: String, default: '' },
    done: { type: Boolean, default: false },
  },
  { timestamps: true } // ajoute createdAt et updatedAt
);

const Note = mongoose.model('Note', noteSchema);

const app = express();
app.use(express.json());

app.get('/notes', async (req, res) => {
  const notes = await Note.find().sort({ createdAt: -1 });
  res.json(notes);
});

app.get('/notes/:id', async (req, res) => {
  if (!mongoose.isValidObjectId(req.params.id)) {
    return res.status(400).json({ error: 'Identifiant invalide' });
  }
  const note = await Note.findById(req.params.id);
  if (!note) return res.status(404).json({ error: 'Note introuvable' });
  res.json(note);
});

app.post('/notes', async (req, res) => {
  const { title, content } = req.body ?? {};
  const note = await Note.create({ title, content }); // seuls ces champs sont pris
  res.status(201).json(note);
});

app.patch('/notes/:id', async (req, res) => {
  const { title, content, done } = req.body ?? {};
  const note = await Note.findByIdAndUpdate(
    req.params.id,
    { title, content, done },
    { new: true, runValidators: true } // renvoie le document mis à jour et applique le schéma
  );
  if (!note) return res.status(404).json({ error: 'Note introuvable' });
  res.json(note);
});

app.delete('/notes/:id', async (req, res) => {
  const note = await Note.findByIdAndDelete(req.params.id);
  if (!note) return res.status(404).json({ error: 'Note introuvable' });
  res.status(204).end();
});

// erreurs de validation Mongoose -> 422
app.use((err, req, res, next) => {
  if (err.name === 'ValidationError') {
    return res.status(422).json({ error: err.message });
  }
  console.error(err);
  res.status(500).json({ error: 'Erreur interne du serveur' });
});

// On se connecte à la base AVANT d'écouter les requêtes
try {
  await mongoose.connect(MONGO_URL);
  console.log('Connecté à MongoDB');
  app.listen(3000, () => console.log('http://localhost:3000/notes'));
} catch (error) {
  console.error('Connexion à la base impossible :', error.message);
  process.exit(1);
}
```

Remarque : le `await` au niveau supérieur du fichier fonctionne grâce aux modules ES.

## Exemple avec PostgreSQL et le pilote `pg`

```bash
npm install pg
```

```js
// fichier complet : api-postgres.js
import express from 'express';
import pg from 'pg';

const pool = new pg.Pool({
  connectionString: process.env.DATABASE_URL ?? 'postgres://user:password@localhost:5432/express_demo',
});

const app = express();
app.use(express.json());

app.get('/users', async (req, res) => {
  const { rows } = await pool.query('SELECT id, name, email FROM users ORDER BY id');
  res.json(rows);
});

app.get('/users/:id', async (req, res) => {
  // Requête PARAMÉTRÉE : $1 est remplacé par la valeur de façon sûre
  const { rows } = await pool.query('SELECT id, name, email FROM users WHERE id = $1', [req.params.id]);
  if (rows.length === 0) return res.status(404).json({ error: 'Utilisateur introuvable' });
  res.json(rows[0]);
});

app.post('/users', async (req, res) => {
  const { name, email } = req.body ?? {};
  const { rows } = await pool.query(
    'INSERT INTO users (name, email) VALUES ($1, $2) RETURNING id, name, email',
    [name, email]
  );
  res.status(201).json(rows[0]);
});

app.listen(3000, () => console.log('http://localhost:3000/users'));
```

Table attendue :

```sql
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE
);
```

## Les transactions avec `pg`

Une **transaction** regroupe plusieurs requêtes qui réussissent ou échouent ensemble. Elle exige de garder **la même connexion** pour toutes les requêtes : on emprunte un client au pool, on exécute `BEGIN`, puis `COMMIT` ou `ROLLBACK`, et on **restitue toujours** le client.

```js
// fichier : src/services/accounts.service.js
export async function transfer(pool, fromId, toId, amount) {
  const client = await pool.connect(); // une connexion dédiée à la transaction
  try {
    await client.query('BEGIN');
    await client.query('UPDATE accounts SET balance = balance - $1 WHERE id = $2', [amount, fromId]);
    await client.query('UPDATE accounts SET balance = balance + $1 WHERE id = $2', [amount, toId]);
    await client.query('COMMIT');
  } catch (error) {
    await client.query('ROLLBACK'); // annule tout en cas d'échec
    throw error;
  } finally {
    client.release(); // sans cela, le pool s'épuise progressivement
  }
}
```

Utiliser `pool.query` pour chaque instruction serait une erreur : le pool peut répartir les requêtes sur des connexions différentes, et la transaction n'aurait aucun effet.

## Isoler les requêtes dans un dépôt

Un **dépôt** (*repository*) est un module qui contient uniquement l'accès aux données. Le service ne connaît que ses fonctions ; changer de base de données ne modifie que le dépôt.

```js
// fichier : src/repositories/users.repository.js
export function createUsersRepository(pool) {
  return {
    async findById(id) {
      const { rows } = await pool.query('SELECT id, name, email FROM users WHERE id = $1', [id]);
      return rows[0] ?? null;
    },
    async create({ name, email }) {
      const { rows } = await pool.query(
        'INSERT INTO users (name, email) VALUES ($1, $2) RETURNING id, name, email',
        [name, email]
      );
      return rows[0];
    },
  };
}
```

## Traduire les erreurs de la base en erreurs HTTP

Une violation de contrainte est un cas **attendu** (l'e-mail existe déjà), pas un bogue : elle doit produire un 409, pas un 500.

```js
// fragment : dans le middleware d'erreur
if (err.code === '23505') {                 // PostgreSQL : violation de contrainte d'unicité
  return res.status(409).json({ error: 'Cette valeur existe déjà' });
}
if (err.code === 11000) {                   // MongoDB : clé dupliquée
  return res.status(409).json({ error: 'Cette valeur existe déjà' });
}
if (err.name === 'CastError') {             // Mongoose : identifiant mal formé
  return res.status(400).json({ error: 'Identifiant invalide' });
}
```

## Les migrations de schéma

La structure de la base évolue avec l'application. Une **migration** est un fichier versionné qui décrit une modification (créer une table, ajouter une colonne) et que l'on applique de façon ordonnée sur chaque environnement. Utilisez l'outil de votre bibliothèque (`node-pg-migrate`, migrations de Knex, Prisma Migrate), commitez les fichiers et ne modifiez jamais à la main la base de production. Évitez les options de synchronisation automatique du schéma (`synchronize` dans certains ORM) hors développement : elles peuvent supprimer des données.

## Le danger : l'injection SQL

Ne **jamais** construire une requête en collant du texte venant du client :

```js
// DANGEREUX : si id vaut "1; DROP TABLE users" ou "1 OR 1=1", le client contrôle la requête
await pool.query(`SELECT * FROM users WHERE id = ${req.params.id}`);

// SÛR : requête paramétrée
await pool.query('SELECT * FROM users WHERE id = $1', [req.params.id]);
```

Les ORM protègent généralement contre ce problème, sauf si vous écrivez des requêtes brutes concaténées.

## Bonnes pratiques

- Ouvrir **une seule connexion (ou un pool)** au démarrage, pas une par requête.
- Ne démarrer le serveur qu'une fois la connexion réussie.
- Fermer proprement la connexion à l'arrêt (section « Arrêt propre (graceful shutdown) »).
- Ne jamais renvoyer les champs sensibles (`passwordHash`) : sélectionnez explicitement les champs à exposer.
- Mettre des **index** sur les colonnes utilisées pour filtrer et trier.

- Réglez la taille du pool (`max` dans `pg.Pool`) en fonction de ce que supporte la base : plusieurs instances de l'application multiplient le nombre de connexions.
- Avec MongoDB, les filtres construits à partir du client sont vulnérables à l'injection de **opérateurs** : un corps `{"email": {"$ne": null}}` transforme `find({ email: req.body.email })` en « tous les utilisateurs ». Validez les types (Zod : `z.string()`), ou activez `mongoose.set('sanitizeFilter', true)`.
- Fermez proprement les connexions à l'arrêt : `await pool.end()` ou `await mongoose.disconnect()`.

---

# CORS : autoriser d'autres origines

## Le problème

Une application React sur `http://localhost:5173` appelle votre API sur `http://localhost:3000`. Pour le navigateur, ce sont deux **origines** différentes (une origine = schéma + domaine + port). Par sécurité, le navigateur **bloque** par défaut la lecture de la réponse. Vous verrez dans la console : `blocked by CORS policy`.

CORS (Cross-Origin Resource Sharing) est le mécanisme par lequel **le serveur indique quelles origines sont autorisées**, via des en-têtes de réponse.

Important : CORS est appliqué **par le navigateur**. `curl`, Postman ou un autre serveur ne sont pas concernés. CORS n'est donc pas une protection d'API, mais une règle de navigateur.

## Les requêtes préliminaires (preflight)

Pour les requêtes « non simples » (méthode PUT/PATCH/DELETE, en-tête `Authorization`, corps JSON), le navigateur envoie d'abord une requête `OPTIONS` pour demander la permission. Le serveur doit répondre avec les en-têtes CORS appropriés. Le paquet `cors` s'en charge.

Une requête est dite **simple** si elle utilise `GET`, `HEAD` ou `POST` avec un `Content-Type` parmi `text/plain`, `application/x-www-form-urlencoded` ou `multipart/form-data`, et aucun en-tête personnalisé. Toute autre requête (JSON, `Authorization`, `PUT`, `PATCH`, `DELETE`) déclenche une requête préliminaire.

```mermaid
sequenceDiagram
    participant N as Navigateur (localhost:5173)
    participant S as API Express (localhost:3000)
    N->>S: OPTIONS /api/tasks avec Origin et Access-Control-Request-Method
    S-->>N: 204 avec Access-Control-Allow-Origin, -Methods, -Headers
    N->>S: PATCH /api/tasks/1 (requête réelle)
    S-->>N: 200 avec Access-Control-Allow-Origin
    Note over N: Le JavaScript de la page peut lire la réponse
```

Les principaux en-têtes de réponse que le paquet `cors` ajoute :

| En-tête | Rôle |
|---------|------|
| `Access-Control-Allow-Origin` | Origine autorisée (jamais `*` si `credentials` est actif) |
| `Access-Control-Allow-Methods` | Méthodes autorisées (réponse préliminaire) |
| `Access-Control-Allow-Headers` | En-têtes de requête autorisés (réponse préliminaire) |
| `Access-Control-Allow-Credentials` | Autorise l'envoi des cookies et en-têtes d'authentification |
| `Access-Control-Max-Age` | Durée de mémorisation de la réponse préliminaire |
| `Vary: Origin` | Indique aux caches que la réponse dépend de l'origine |

Côté client, les cookies ne sont envoyés vers une autre origine que si la requête le demande explicitement : `fetch(url, { credentials: 'include' })`.

## Utiliser le paquet `cors`

```bash
npm install cors
```

```js
// fichier complet : cors-demo.js
import express from 'express';
import cors from 'cors';

const app = express();

const allowedOrigins = ['http://localhost:5173', 'https://monsite.com'];

app.use(
  cors({
    origin(origin, callback) {
      // pas d'origine (curl, appels serveur à serveur) : autorisé
      if (!origin || allowedOrigins.includes(origin)) return callback(null, true);
      callback(new Error('Origine non autorisée par CORS'));
    },
    methods: ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization'],
    credentials: true, // autorise l'envoi des cookies
    maxAge: 600,       // le navigateur mémorise la réponse preflight 10 minutes
  })
);

app.get('/api/hello', (req, res) => res.json({ message: 'Bonjour' }));

app.listen(3000, () => console.log('http://localhost:3000/api/hello'));
```

Pièges :

- `cors()` sans option autorise **toutes** les origines (`*`) : acceptable pour une API publique, déconseillé sinon.
- Avec `credentials: true`, l'origine ne peut pas être `*` : il faut lister des origines précises.
- Déclarez `cors` **avant** vos routes.

Dans l'exemple, `callback(new Error(...))` fait échouer la requête avec une erreur **500** côté serveur. Si vous préférez simplement ne pas ajouter les en-têtes CORS (le navigateur bloquera alors la lecture), utilisez `callback(null, false)`.

| Message ou symptôme | Cause fréquente |
|---------------------|-----------------|
| `No 'Access-Control-Allow-Origin' header` | `cors` absent, déclaré après les routes, ou origine non listée |
| Réponse préliminaire en erreur (404, 401) | Une route ou un middleware d'authentification intercepte `OPTIONS` avant `cors` |
| `Credentials flag is true, but Access-Control-Allow-Origin is '*'` | `credentials: true` avec une origine `*` |
| Les cookies ne partent pas | `credentials: 'include'` manquant côté client, ou cookie en `SameSite=Lax` sur un autre site |

> **Important.** CORS ne protège pas votre API : un attaquant n'utilise pas un navigateur. L'authentification et l'autorisation restent indispensables.

---

# Journaliser (logger) les requêtes et les événements

## Morgan : journal des requêtes HTTP

```bash
npm install morgan
```

```js
// fichier complet : morgan-demo.js
import express from 'express';
import morgan from 'morgan';

const app = express();

// 'dev' : sortie colorée et concise pour le développement
// 'combined' : format standard Apache, pour la production
app.use(morgan(process.env.NODE_ENV === 'production' ? 'combined' : 'dev'));

app.get('/', (req, res) => res.send('OK'));

app.listen(3000, () => console.log('http://localhost:3000'));
```

Sortie typique en mode `dev` : `GET / 200 3.121 ms - 2`.

## Pino : journal applicatif structuré

Les journaux structurés (une ligne JSON par événement) sont faciles à analyser par des outils (Loki, ELK, Datadog).

```bash
npm install pino pino-http
```

```js
// fichier complet : pino-demo.js
import express from 'express';
import pino from 'pino';
import pinoHttp from 'pino-http';

const logger = pino({ level: process.env.LOG_LEVEL ?? 'info' });

const app = express();
app.use(pinoHttp({ logger })); // journalise chaque requête et ajoute req.log

app.get('/', (req, res) => {
  req.log.info('Page d\'accueil demandée'); // journal lié à la requête
  res.send('OK');
});

app.use((err, req, res, next) => {
  req.log.error({ err }, 'Erreur non gérée');
  res.status(500).json({ error: 'Erreur interne du serveur' });
});

app.listen(3000, () => logger.info('Serveur démarré sur le port 3000'));
```

### Corréler les journaux avec un identifiant de requête

`pino-http` attribue un identifiant à chaque requête (`req.id`) et l'inclut dans toutes les lignes émises par `req.log`. On peut le fournir soi-même pour réutiliser celui d'un proxy :

```js
// fragment
import { randomUUID } from 'node:crypto';

app.use(
  pinoHttp({
    logger,
    genReqId: (req, res) => {
      const id = req.get('X-Request-Id') ?? randomUUID();
      res.setHeader('X-Request-Id', id); // le client peut citer cet identifiant
      return id;
    },
  })
);
```

### Masquer les données sensibles

Par défaut, `pino-http` journalise les en-têtes de la requête, donc `Authorization` et `Cookie`. L'option `redact` remplace les chemins indiqués :

```js
// fragment
const logger = pino({
  level: process.env.LOG_LEVEL ?? 'info',
  redact: {
    paths: ['req.headers.authorization', 'req.headers.cookie', 'res.headers["set-cookie"]'],
    censor: '[masqué]',
  },
});
```

En développement, `pino-pretty` (`node app.js | npx pino-pretty`) rend la sortie JSON lisible. En production, écrivez sur la **sortie standard** et laissez la plateforme collecter et conserver les journaux : l'application ne gère ni fichiers ni rotation.

## Niveaux de journalisation

| Niveau | Usage |
|--------|-------|
| `fatal` | L'application doit s'arrêter |
| `error` | Une opération a échoué |
| `warn` | Situation anormale mais gérée |
| `info` | Événements normaux importants (démarrage, connexion) |
| `debug` | Détails utiles au développement |
| `trace` | Très détaillé |

Ne **jamais** journaliser de mots de passe, jetons, numéros de carte ou autres données sensibles.

---

# Sécuriser une application Express

La sécurité n'est pas une option. Voici les protections essentielles, du plus important au plus avancé.

## Helmet : en-têtes de sécurité

```bash
npm install helmet
```

```js
import helmet from 'helmet';
app.use(helmet());
```

Helmet règle plus d'une dizaine d'en-têtes : `Content-Security-Policy` (limite les sources de scripts), `Strict-Transport-Security` (force HTTPS), `X-Content-Type-Options`, `X-Frame-Options` (anti-clickjacking), `Referrer-Policy`, etc. Il supprime aussi `X-Powered-By`.

La politique `Content-Security-Policy` par défaut de Helmet est stricte et peut bloquer des scripts ou images externes d'un site rendu côté serveur. On l'adapte au besoin :

```js
// fragment
app.use(
  helmet({
    contentSecurityPolicy: {
      directives: {
        defaultSrc: ["'self'"],
        scriptSrc: ["'self'"],
        imgSrc: ["'self'", 'data:', 'https://images.example.com'],
      },
    },
  })
);
```

Pour une API qui ne renvoie que du JSON, la CSP a peu d'effet : les en-têtes comme `Strict-Transport-Security` et `X-Content-Type-Options` restent utiles.

## Masquer la technologie

Par défaut Express envoie `X-Powered-By: Express`, ce qui aide un attaquant à cibler. Helmet l'enlève ; sinon :

```js
app.disable('x-powered-by');
```

## Limiter le nombre de requêtes

Contre les attaques par force brute et les abus :

```bash
npm install express-rate-limit
```

```js
// fichier complet : rate-limit.js
import express from 'express';
import rateLimit from 'express-rate-limit';

const app = express();
app.use(express.json());

// limite générale : 100 requêtes par 15 minutes et par IP
const globalLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 100,
  standardHeaders: 'draft-7', // renvoie RateLimit-* dans les en-têtes
  legacyHeaders: false,
  message: { error: 'Trop de requêtes, réessayez plus tard' },
});

// limite stricte pour la connexion : 5 essais par 15 minutes
const loginLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 5,
  message: { error: 'Trop de tentatives de connexion' },
});

app.use(globalLimiter);
app.post('/auth/login', loginLimiter, (req, res) => res.json({ message: 'Tentative enregistrée' }));

app.listen(3000, () => console.log('http://localhost:3000'));
```

Le compteur est en mémoire par défaut : avec plusieurs serveurs, utilisez un stockage partagé (Redis).

Options complémentaires de `express-rate-limit` :

- `skipSuccessfulRequests: true` ne compte que les échecs : pratique pour limiter les tentatives de connexion ratées sans pénaliser les connexions réussies ;
- `keyGenerator` change la clé de comptage (par défaut l'adresse IP) : on peut compter par identifiant de compte plutôt que par IP, pour résister aux attaques réparties sur plusieurs adresses ;
- `store` branche un stockage partagé (Redis) pour plusieurs instances.

Le compteur par IP n'est exact que si `trust proxy` est bien configuré (sinon tous les clients partagent l'IP du proxy et sont limités ensemble).

## `trust proxy` : derrière un reverse proxy

En production, Express est souvent derrière Nginx, un load balancer ou un service cloud. Sans réglage, `req.ip` donnerait l'IP du proxy, pas celle du client, et `req.protocol` renverrait toujours `http`.

```js
app.set('trust proxy', 1); // fait confiance à 1 niveau de proxy
```

Ne mettez pas `true` à la légère : un client pourrait falsifier l'en-tête `X-Forwarded-For`.

## Les attaques à connaître

| Attaque | Principe | Protection |
|---------|----------|------------|
| Injection SQL | Le client fait exécuter ses propres requêtes | Requêtes paramétrées, ORM |
| Injection NoSQL | Envoi d'objets comme `{"$gt": ""}` à MongoDB | Valider les types (Zod), `mongo-sanitize` |
| XSS (Cross-Site Scripting) | Injection de script dans une page | Échappement des sorties (EJS `<%= %>`), CSP via Helmet |
| CSRF | Un site tiers déclenche une action avec vos cookies | `sameSite` sur les cookies, jetons CSRF pour les formulaires |
| Traversée de répertoire | `../../etc/passwd` dans un nom de fichier | Ne jamais utiliser directement une saisie comme chemin ; `path.basename` ; `sendFile` avec `root` |
| Affectation de masse | Le client envoie des champs interdits (`role`) | Liste blanche des champs |
| Force brute | Essais massifs de mots de passe | Limitation de débit, verrouillage temporaire |
| Déni de service | Surcharge par de gros corps ou nombreuses requêtes | `limit` sur les analyseurs, limitation de débit |
| Pollution de paramètres | `?id=1&id=2` donne un tableau inattendu | Valider les types |
| Dépendances vulnérables | Faille dans un paquet npm | `npm audit`, mises à jour régulières |

Exemple de protection contre la traversée de répertoire :

```js
// fichier complet : traversee.js
import express from 'express';
import path from 'node:path';

const app = express();
const FILES_DIR = path.resolve('files');

app.get('/files/:name', (req, res) => {
  // path.basename supprime tout dossier : '../../secret.txt' devient 'secret.txt'
  const safeName = path.basename(req.params.name);
  res.sendFile(safeName, { root: FILES_DIR }, (error) => {
    if (error) {
      console.error('Fichier introuvable :', error.message);
      if (!res.headersSent) res.status(404).json({ error: 'Fichier introuvable' });
    }
  });
});

app.listen(3000, () => console.log('http://localhost:3000/files/exemple.txt'));
```

### La redirection ouverte

Une route qui redirige vers une URL fournie par l'utilisateur (`/login?next=...`) peut être utilisée pour envoyer les victimes vers un site de hameçonnage depuis votre domaine de confiance.

```js
// fragment
app.get('/after-login', (req, res) => {
  const target = String(req.query.next ?? '/');
  // on n'accepte qu'un chemin interne : un seul '/' au début, ni '//' ni '/\'
  const isInternal = target.startsWith('/') && !target.startsWith('//') && !target.startsWith('/\\');
  res.redirect(isInternal ? target : '/');
});
```

### Les dépendances et la chaîne d'approvisionnement

La majorité du code d'une application Node vient de paquets tiers. Versionnez `package-lock.json`, installez en production avec `npm ci`, lancez régulièrement `npm audit`, et automatisez les mises à jour (Dependabot, Renovate). Méfiez-vous des paquets peu connus, de noms proches de paquets populaires, et lisez les changements avant une mise à jour majeure. Exécutez l'application avec un utilisateur sans privilèges (c'est le rôle de `USER node` dans le Dockerfile du chapitre sur la production).

## HTTPS

Les données circulent en clair en HTTP. En production, **HTTPS est obligatoire**. Le plus simple : laisser un reverse proxy (Nginx, Caddy) ou la plateforme d'hébergement gérer les certificats (Let's Encrypt), et faire parler Express en HTTP derrière lui, avec `trust proxy` réglé.

Pour un cas particulier, Express peut aussi s'utiliser avec `node:https` :

```js
import https from 'node:https';
import fs from 'node:fs';
import express from 'express';

const app = express();
app.get('/', (req, res) => res.send('Connexion sécurisée'));

const options = {
  key: fs.readFileSync('certs/key.pem'),
  cert: fs.readFileSync('certs/cert.pem'),
};

https.createServer(options, app).listen(3443, () => console.log('https://localhost:3443'));
```

## Liste de contrôle de sécurité

- Helmet activé, `x-powered-by` désactivé.
- CORS limité aux origines nécessaires.
- Limitation de débit, surtout sur la connexion et l'inscription.
- Taille des corps limitée (`express.json({ limit: '100kb' })`).
- Toutes les entrées validées.
- Mots de passe hachés avec bcrypt ou Argon2.
- Cookies `httpOnly`, `secure`, `sameSite`.
- Secrets dans les variables d'environnement, jamais dans Git.
- Messages d'erreur génériques pour les erreurs 500.
- `npm audit` régulier.
- HTTPS partout.

---

# Performance, cache et compression

## Compresser les réponses

La compression (gzip, brotli) réduit la taille des réponses texte (JSON, HTML, CSS) de 60 à 80 %.

```bash
npm install compression
```

```js
// fichier complet : compression-demo.js
import express from 'express';
import compression from 'compression';

const app = express();
app.use(compression()); // à placer avant les routes

app.get('/big', (req, res) => {
  const items = Array.from({ length: 5000 }, (_, i) => ({ id: i, label: `Élément ${i}` }));
  res.json(items); // sera compressé si le client envoie Accept-Encoding: gzip
});

app.listen(3000, () => console.log('http://localhost:3000/big'));
```

En production, la compression est souvent confiée au reverse proxy (Nginx), ce qui décharge Node.

## Le cache HTTP

Le cache évite de renvoyer les mêmes données. Deux mécanismes :

1. **Cache-Control** : indique combien de temps le navigateur peut réutiliser la réponse.
2. **ETag / Last-Modified** : permettent au client de demander « est-ce que ça a changé ? ». Si non, le serveur répond **304 Not Modified** sans corps.

```js
// fichier complet : cache-demo.js
import express from 'express';

const app = express();

// Express génère un ETag automatiquement pour res.send et res.json

app.get('/catalog', (req, res) => {
  res.set('Cache-Control', 'public, max-age=300'); // 5 minutes
  res.json({ products: ['Stylo', 'Cahier'] });
});

app.get('/account', (req, res) => {
  res.set('Cache-Control', 'no-store'); // données personnelles : jamais en cache
  res.json({ balance: 120 });
});

app.listen(3000, () => console.log('http://localhost:3000/catalog'));
```

Directives courantes de `Cache-Control` :

| Directive | Sens |
|-----------|------|
| `public` / `private` | Cache partagé autorisé ou navigateur seul |
| `max-age=N` | Réutilisable pendant N secondes |
| `no-cache` | À revalider avant chaque réutilisation |
| `no-store` | Ne jamais stocker |
| `immutable` | Le contenu ne changera jamais (fichiers à nom versionné) |

Vérifier la revalidation avec `curl` :

```bash
curl -i http://localhost:3000/catalog
# repérer la ligne : ETag: W/"..."
curl -i http://localhost:3000/catalog -H 'If-None-Match: W/"valeur-copiée-ci-dessus"'
# réponse attendue : 304 Not Modified, sans corps
```

Express calcule l'`ETag` **après** avoir produit le corps : il économise la bande passante, pas le travail du serveur. Pour éviter de recalculer la réponse, il faut un cache applicatif (voir plus bas). Le réglage `etag` (section « Les réglages prédéfinis ») permet de le désactiver ou de le personnaliser. N'ajoutez `Vary` que si la réponse dépend vraiment d'un en-tête (par exemple `Accept-Language`).

## Éviter de bloquer la boucle d'événements

Node.js exécute votre JavaScript dans **un seul fil** (thread). Un calcul long bloque **toutes** les requêtes.

```js
// MAUVAIS : bloque tout le serveur pendant plusieurs secondes
app.get('/slow', (req, res) => {
  let total = 0;
  for (let i = 0; i < 5e9; i++) total += i;
  res.json({ total });
});
```

Règles :

- Utilisez les versions **asynchrones** des opérations (`fs.promises.readFile`, pas `fs.readFileSync`, dans une route).
- Déportez les calculs lourds vers des **Worker Threads** (`node:worker_threads`) ou une file de tâches (BullMQ).
- Évitez les expressions régulières complexes sur des données du client.

### Déporter un calcul avec un Worker Thread

```js
// fichier : src/workers/fib-worker.js
import { parentPort, workerData } from 'node:worker_threads';

function fib(n) {
  return n < 2 ? n : fib(n - 1) + fib(n - 2);
}

parentPort.postMessage(fib(workerData.n));
```

```js
// fichier : src/app.js (fragment)
import { Worker } from 'node:worker_threads';

function runFib(n) {
  return new Promise((resolve, reject) => {
    const worker = new Worker(new URL('./workers/fib-worker.js', import.meta.url), { workerData: { n } });
    worker.once('message', resolve);
    worker.once('error', reject);
    worker.once('exit', (code) => {
      if (code !== 0) reject(new Error(`Worker arrêté avec le code ${code}`));
    });
  });
}

app.get('/fib/:n', async (req, res) => {
  const n = Number(req.params.n);
  if (!Number.isInteger(n) || n < 0 || n > 45) {
    return res.status(400).json({ error: 'n doit être un entier entre 0 et 45' });
  }
  res.json({ n, result: await runFib(n) }); // le calcul n'occupe plus le fil principal
});
```

Créer un worker par requête est coûteux : pour un usage réel, utilisez un **pool de workers** (par exemple le paquet `piscina`).

## Autres leviers de performance

| Levier | Effet |
|--------|-------|
| Pagination et champs limités | Moins de données à lire et envoyer |
| Index de base de données | Requêtes beaucoup plus rapides |
| Cache applicatif (mémoire, Redis) | Évite de recalculer ou de relire la base |
| Pool de connexions | Évite d'ouvrir une connexion par requête |
| Mode cluster / plusieurs instances | Utilise tous les cœurs du processeur |
| `NODE_ENV=production` | Active des optimisations (cache des vues, messages d'erreur plus courts) |
| Fichiers statiques servis par Nginx ou un CDN | Décharge Express |

## Un cache applicatif simple

Un cache évite de recalculer ou de relire une donnée coûteuse qui change peu.

```js
// fichier : src/utils/memory-cache.js
export function createCache(ttlMs) {
  const store = new Map();

  return {
    get(key) {
      const entry = store.get(key);
      if (!entry) return undefined;
      if (entry.expiresAt < Date.now()) {
        store.delete(key); // entrée périmée
        return undefined;
      }
      return entry.value;
    },
    set(key, value) {
      store.set(key, { value, expiresAt: Date.now() + ttlMs });
    },
    delete(key) {
      store.delete(key);
    },
  };
}
```

```js
// fragment
import { createCache } from './utils/memory-cache.js';

const statsCache = createCache(60_000); // valide une minute

app.get('/stats', async (req, res) => {
  let stats = statsCache.get('global');
  if (!stats) {
    stats = await computeStats(); // calcul ou requête coûteuse
    statsCache.set('global', stats);
  }
  res.json(stats);
});
```

Limites : ce cache est propre à **chaque processus** (avec plusieurs instances, les valeurs divergent), sa taille n'est pas bornée, et il faut invalider les entrées quand les données changent. Au-delà d'un usage simple, utilisez Redis.

## Délais d'attente et connexions persistantes

`app.listen` retourne un `http.Server` dont les délais influencent la fiabilité derrière un load balancer.

```js
// fragment
const server = app.listen(PORT);

server.keepAliveTimeout = 65_000; // doit dépasser le délai d'inactivité du load balancer (souvent 60 s)
server.headersTimeout = 66_000;   // doit rester supérieur à keepAliveTimeout
```

Si `keepAliveTimeout` est plus court que celui du load balancer, Node ferme parfois une connexion que le load balancer croit encore ouverte : le client reçoit alors des erreurs **502** intermittentes. `server.requestTimeout` limite par ailleurs la durée de réception d'une requête, ce qui protège contre les clients très lents.

## Utiliser tous les cœurs avec `cluster`

Un processus Node n'utilise qu'un cœur. Le module `node:cluster` lance plusieurs processus qui partagent le même port.

```js
// fichier complet : cluster.js
import cluster from 'node:cluster';
import { availableParallelism } from 'node:os';

if (cluster.isPrimary) {
  for (let i = 0; i < availableParallelism(); i += 1) cluster.fork();

  cluster.on('exit', (worker, code) => {
    console.error(`Processus ${worker.process.pid} arrêté (code ${code}), relance`);
    cluster.fork();
  });
} else {
  const { default: app } = await import('./src/app.js');
  app.listen(3000, () => console.log(`Processus ${process.pid} prêt`));
}
```

Conséquence essentielle : chaque processus a sa propre mémoire. Les sessions en mémoire, les compteurs de limitation de débit et les caches applicatifs ne sont plus partagés : il faut un stockage externe (Redis). PM2 (section « Un gestionnaire de processus : PM2 ») propose le même mode sans écrire ce code.

## Mesurer avant d'optimiser

Ne devinez pas où se trouve le goulot d'étranglement. L'outil `autocannon` génère de la charge (`npx autocannon -c 50 -d 10 http://localhost:3000/`) et affiche débit et latences ; `node --cpu-prof` ou l'inspecteur de Node (`--inspect`) identifient les fonctions coûteuses. Optimisez ce que la mesure désigne, puis mesurez de nouveau.

---

# Tester une application Express

## Pourquoi tester

Un test automatique vérifie que votre code fait ce que vous croyez, et continue de le faire après vos modifications. Pour une API, on teste les **routes** : on envoie une requête et on vérifie le statut et la réponse.

## Outils

- **node:test** et **node:assert** : exécuteur de tests intégré à Node (aucune installation).
- **Supertest** : envoie des requêtes HTTP à votre application sans ouvrir de port.
- Alternatives : Jest, Vitest, Mocha.

```bash
npm install --save-dev supertest
```

Une application bien testée distingue trois niveaux :

| Niveau | Cible | Rapidité | Exemple |
|--------|-------|----------|---------|
| Test unitaire | Une fonction ou un service isolé | Très rapide | `tasksService.list(...)` |
| Test d'intégration | Une route avec ses middlewares (Supertest) | Rapide | `POST /api/tasks` renvoie 201 |
| Test de bout en bout | L'application déployée, avec base et navigateur | Lent | Parcours d'inscription complet |

Pour une API Express, la plupart des tests sont des tests d'intégration de routes : ils couvrent routage, validation, authentification et format de réponse en une seule fois.

## Un exemple complet

Rappel : séparez la construction de l'application de son démarrage (section « Séparer `app.js` et `server.js` »), pour pouvoir l'importer dans les tests.

```js
// fichier : src/app.js
import express from 'express';

const app = express();
app.use(express.json());

const todos = [];

app.get('/todos', (req, res) => res.json(todos));

app.post('/todos', (req, res) => {
  const { title } = req.body ?? {};
  if (typeof title !== 'string' || !title.trim()) {
    return res.status(422).json({ error: 'title obligatoire' });
  }
  const todo = { id: todos.length + 1, title: title.trim(), done: false };
  todos.push(todo);
  res.status(201).json(todo);
});

export default app;
```

```js
// fichier : tests/todos.test.js
import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import request from 'supertest';
import app from '../src/app.js';

describe('API todos', () => {
  test('GET /todos renvoie un tableau vide au départ', async () => {
    const response = await request(app).get('/todos');
    assert.equal(response.status, 200);
    assert.deepEqual(response.body, []);
  });

  test('POST /todos crée une tâche', async () => {
    const response = await request(app).post('/todos').send({ title: 'Apprendre Express' });
    assert.equal(response.status, 201);
    assert.equal(response.body.title, 'Apprendre Express');
    assert.equal(response.body.done, false);
  });

  test('POST /todos refuse un titre vide', async () => {
    const response = await request(app).post('/todos').send({ title: '   ' });
    assert.equal(response.status, 422);
    assert.ok(response.body.error);
  });
});
```

Lancement :

```bash
node --test
```

Ajoutez dans `package.json` : `"test": "node --test"` pour lancer `npm test`.

### Préparer l'état avant chaque test

Les tests ne doivent pas dépendre les uns des autres. Les hooks de `node:test` (`beforeEach`, `afterEach`, `before`, `after`) servent à recréer un état propre. En utilisant la variante `createApp` présentée plus haut, chaque test reçoit une application neuve avec un faux service :

```js
// fichier : tests/users.test.js
import { test, describe, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import request from 'supertest';
import { createApp } from '../src/app.js';

describe('GET /api/users/:id', () => {
  let app;

  beforeEach(() => {
    // faux service : aucune base de données nécessaire
    const usersService = {
      findById: async (id) => (id === 1 ? { id: 1, name: 'Awa' } : null),
    };
    app = createApp({ usersService });
  });

  test('renvoie l\'utilisateur existant', async () => {
    const response = await request(app).get('/api/users/1');
    assert.equal(response.status, 200);
    assert.equal(response.body.data.name, 'Awa');
  });

  test('renvoie 404 pour un utilisateur inconnu', async () => {
    const response = await request(app).get('/api/users/99');
    assert.equal(response.status, 404);
  });
});
```

> **Remarque.** Les exports d'un module ES sont en lecture seule : `mock.method(usersService, 'findById')` ne fonctionne pas sur un `import * as usersService`. C'est une raison supplémentaire de recourir à l'injection de dépendances pour remplacer un service par un faux.

### Tester une route protégée

```js
// fragment : suppose le projet complet (routes /api/auth et /api/tasks)
test('une tâche exige un jeton valide', async () => {
  const anonymous = await request(app).get('/api/tasks');
  assert.equal(anonymous.status, 401);

  const credentials = { email: 'test@example.com', password: 'MotDePasse123!' };
  await request(app).post('/api/auth/register').send(credentials);
  const login = await request(app).post('/api/auth/login').send(credentials);

  const response = await request(app)
    .get('/api/tasks')
    .set('Authorization', `Bearer ${login.body.token}`);
  assert.equal(response.status, 200);
});
```

Le projet exige `JWT_SECRET` : placez une valeur de test dans un fichier `.env.test` et lancez `node --env-file=.env.test --test`.

### Cookies, couverture et base de données

- `request.agent(app)` crée un client qui **conserve les cookies** entre les requêtes : indispensable pour tester une session.
- `node --test --experimental-test-coverage` affiche la couverture de code.
- Pour une base réelle, utilisez une base **dédiée aux tests**, vidée avant chaque test ou chaque fichier, jamais la base de développement.

## Que tester

- Le cas normal (succès).
- Les cas d'erreur : données invalides, ressource inexistante, accès non autorisé.
- Les cas limites : listes vides, valeurs extrêmes.
- La protection des routes (sans jeton : 401, mauvais rôle : 403).

Pour les bases de données, utilisez une base **dédiée aux tests**, vidée entre les tests.

---

# Temps réel : SSE et WebSocket

HTTP fonctionne par « demande puis réponse ». Pour pousser des informations vers le client dès qu'elles arrivent (chat, notifications, cours de bourse), il existe trois solutions.

| Technique | Sens | Principe |
|-----------|------|----------|
| Polling | Client vers serveur | Le client redemande toutes les N secondes (simple, peu efficace) |
| SSE (Server-Sent Events) | Serveur vers client | Une connexion HTTP longue, le serveur envoie des événements |
| WebSocket | Dans les deux sens | Connexion permanente bidirectionnelle |

## Server-Sent Events avec Express

Aucune bibliothèque requise : on garde la réponse ouverte et on écrit au format `text/event-stream`.

```js
// fichier complet : sse.js
import express from 'express';

const app = express();

app.get('/events', (req, res) => {
  res.set({
    'Content-Type': 'text/event-stream',
    'Cache-Control': 'no-cache',
    Connection: 'keep-alive',
  });
  res.flushHeaders();

  let counter = 0;
  const timer = setInterval(() => {
    counter += 1;
    res.write(`data: ${JSON.stringify({ counter, time: new Date().toISOString() })}\n\n`);
  }, 1000);

  res.on('close', () => {
    clearInterval(timer); // le client a fermé la page : on libère les ressources
    console.log('Client SSE déconnecté');
  });
});

app.get('/', (req, res) => {
  res.send(`
    <h1>Événements</h1>
    <pre id="out"></pre>
    <script>
      const source = new EventSource('/events');
      source.onmessage = (event) => {
        document.getElementById('out').textContent += event.data + '\\n';
      };
    </script>
  `);
});

app.listen(3000, () => console.log('http://localhost:3000'));
```

Chaque message se termine par une **ligne vide** (`\n\n`).

### Le format d'un événement SSE

Un message est un bloc de lignes `champ: valeur` terminé par une ligne vide :

| Champ | Rôle |
|-------|------|
| `data:` | Contenu du message (plusieurs lignes `data:` sont concaténées) |
| `event:` | Nom de l'événement (écouté avec `source.addEventListener('nom', ...)`) |
| `id:` | Identifiant ; le navigateur le renvoie dans `Last-Event-ID` à la reconnexion |
| `retry:` | Délai de reconnexion en millisecondes |
| `: texte` | Commentaire, ignoré par le client (sert de signal de vie) |

Le navigateur **se reconnecte automatiquement** si la connexion est coupée. Voici une diffusion vers tous les clients connectés :

```js
// fichier complet : sse-broadcast.js
import express from 'express';

const app = express();
app.use(express.json());

const clients = new Set(); // réponses ouvertes

app.get('/events', (req, res) => {
  res.set({ 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-cache', Connection: 'keep-alive' });
  res.flushHeaders();
  res.write('retry: 5000\n\n'); // reconnexion après 5 secondes

  clients.add(res);
  res.on('close', () => clients.delete(res)); // sans cela, la mémoire fuit
});

function broadcast(eventName, data) {
  const payload = `event: ${eventName}\ndata: ${JSON.stringify(data)}\n\n`;
  for (const client of clients) client.write(payload);
}

app.post('/notify', (req, res) => {
  broadcast('notification', { message: req.body?.message ?? '' });
  res.status(202).json({ delivered: clients.size });
});

// signal de vie : empêche les proxys de couper une connexion inactive
setInterval(() => {
  for (const client of clients) client.write(': ping\n\n');
}, 25_000).unref();

app.listen(3000, () => console.log('http://localhost:3000/events'));
```

Points d'attention : le middleware `compression` met les réponses en mémoire tampon et peut retarder les événements (excluez cette route de la compression) ; Nginx met aussi en tampon par défaut (ajoutez `proxy_buffering off;` ou l'en-tête de réponse `X-Accel-Buffering: no`) ; en HTTP/1.1, un navigateur limite le nombre de connexions simultanées vers un même domaine (environ six), ce qui limite le nombre d'onglets utilisant SSE.

## WebSocket avec Socket.IO

Socket.IO simplifie les WebSocket (reconnexion automatique, salles, diffusion).

```bash
npm install socket.io
```

```js
// fichier complet : chat.js
import express from 'express';
import http from 'node:http';
import { Server } from 'socket.io';

const app = express();
const server = http.createServer(app);   // Express ET Socket.IO partagent le même serveur HTTP
const io = new Server(server);

app.get('/', (req, res) => {
  res.send(`
    <ul id="messages"></ul>
    <input id="input" /><button id="send">Envoyer</button>
    <script src="/socket.io/socket.io.js"></script>
    <script>
      const socket = io();
      const list = document.getElementById('messages');
      socket.on('chat message', (text) => {
        const li = document.createElement('li');
        li.textContent = text; // textContent : pas d'injection HTML
        list.appendChild(li);
      });
      document.getElementById('send').onclick = () => {
        const input = document.getElementById('input');
        socket.emit('chat message', input.value);
        input.value = '';
      };
    </script>
  `);
});

io.on('connection', (socket) => {
  console.log('Utilisateur connecté :', socket.id);

  socket.on('chat message', (text) => {
    io.emit('chat message', String(text).slice(0, 500)); // diffuse à tous, taille limitée
  });

  socket.on('disconnect', () => console.log('Utilisateur parti :', socket.id));
});

server.listen(3000, () => console.log('http://localhost:3000'));
```

Point clé : on appelle `server.listen`, **pas** `app.listen`, car `server` est l'objet qui porte à la fois Express et Socket.IO. (Rappel : `app.listen` crée simplement un serveur HTTP à votre place.)

L'alternative légère est la bibliothèque `ws`, qui offre des WebSocket « bruts » sans les fonctions avancées de Socket.IO.

### Le handshake WebSocket

Une connexion WebSocket débute par une requête HTTP ordinaire qui demande de **changer de protocole** ; ensuite la connexion reste ouverte et chaque côté peut envoyer des messages à tout moment.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Serveur
    C->>S: GET /socket avec Upgrade: websocket
    S-->>C: 101 Switching Protocols
    C->>S: Message
    S->>C: Message
    S->>C: Message
```

### Authentifier, regrouper en salles

Une connexion WebSocket n'est pas protégée par vos middlewares Express : il faut authentifier **à la connexion**, avec un middleware Socket.IO. Les **salles** permettent de cibler un groupe de clients.

```js
// fragment
import jwt from 'jsonwebtoken';
import { Server } from 'socket.io';

const io = new Server(server, {
  cors: { origin: 'http://localhost:5173' }, // CORS est aussi à configurer pour Socket.IO
});

io.use((socket, next) => {
  try {
    const payload = jwt.verify(socket.handshake.auth.token, process.env.JWT_SECRET, { algorithms: ['HS256'] });
    socket.data.userId = payload.sub;
    next();
  } catch {
    next(new Error('Non autorisé')); // la connexion est refusée
  }
});

io.on('connection', (socket) => {
  socket.on('join', (roomId) => socket.join(`room:${roomId}`));
  socket.on('message', ({ roomId, text }) => {
    io.to(`room:${roomId}`).emit('message', { from: socket.data.userId, text: String(text).slice(0, 500) });
  });
});
```

Avec plusieurs instances, les messages d'une instance n'atteignent pas les clients des autres : il faut un **adaptateur** (par exemple l'adaptateur Redis de Socket.IO) et un load balancer qui garde un même client sur la même instance (sessions collantes).

### Alternative légère : la bibliothèque `ws`

```js
// fragment
import { WebSocketServer } from 'ws';

const wss = new WebSocketServer({ server }); // partage le serveur HTTP d'Express

wss.on('connection', (socket) => {
  socket.on('message', (data) => {
    socket.send(`Écho : ${data.toString()}`); // data est un Buffer
  });
});
```

### Quelle technique choisir ?

| Besoin | Choix |
|--------|-------|
| Mise à jour occasionnelle, simplicité | Polling |
| Notifications du serveur vers le client (flux, progression, alertes) | SSE |
| Échanges fréquents dans les deux sens (chat, jeu, édition collaborative) | WebSocket |

---

# Les réglages et fonctions avancées de l'application

## `app.set`, `app.get`, `app.enable`, `app.disable`

Express a une table de **réglages** (settings).

```js
app.set('port', 3000);         // définir
app.get('port');               // lire : 3000 (avec un seul argument, app.get lit un réglage)
app.enable('trust proxy');     // équivaut à app.set('trust proxy', true)
app.disable('x-powered-by');   // équivaut à app.set('x-powered-by', false)
app.enabled('x-powered-by');   // false
app.disabled('x-powered-by');  // true
```

## Les réglages prédéfinis

| Réglage | Défaut | Rôle |
|---------|--------|------|
| `case sensitive routing` | `false` | `/Users` et `/users` sont-ils distincts ? |
| `strict routing` | `false` | `/users` et `/users/` sont-ils distincts ? |
| `etag` | `'weak'` | Génération de l'ETag (`false` pour désactiver) |
| `env` | `process.env.NODE_ENV` ou `'development'` | Mode d'exécution |
| `json escape` | `false` | Échappe `<`, `>`, `&` dans le JSON |
| `json replacer` | aucun | Fonction de transformation pour `JSON.stringify` |
| `json spaces` | aucun | Indentation du JSON (`2` pour un JSON lisible en développement) |
| `query parser` | `'simple'` (Express 5) | `'simple'`, `'extended'`, `false` ou une fonction |
| `subdomain offset` | `2` | Nombre de segments du domaine à ignorer pour `req.subdomains` |
| `trust proxy` | `false` | Confiance envers les en-têtes d'un proxy |
| `views` | `./views` | Dossier des templates |
| `view cache` | `true` en production | Mise en cache des templates compilés |
| `view engine` | aucun | Moteur de templates par défaut |
| `x-powered-by` | `true` | En-tête `X-Powered-By: Express` |

### Les valeurs possibles de `trust proxy`

Le réglage `trust proxy` indique à Express quels proxys sont dignes de confiance pour fournir `X-Forwarded-For` et `X-Forwarded-Proto`. Un mauvais réglage donne des adresses IP fausses, ou permet à un client de falsifier la sienne.

| Valeur | Signification |
|--------|---------------|
| `false` (défaut) | Aucun proxy : `req.ip` est l'adresse de la connexion directe |
| `1`, `2`, ... | Nombre de proxys entre le client et l'application (cas courant : `1`) |
| `'loopback'`, `'linklocal'`, `'uniquelocal'` | Plages d'adresses prédéfinies |
| `'10.0.0.0/8, 192.168.0.1'` | Adresses ou sous-réseaux de confiance |
| `true` | Fait confiance à tous : le client peut falsifier `X-Forwarded-For` |
| Une fonction `(ip) => boolean` | Logique personnalisée |

Si votre application est directement exposée sur Internet, laissez `false`. Si elle est derrière **un** reverse proxy (Nginx, Render, Railway), utilisez `1`. Le résultat se vérifie en affichant `req.ip` et `req.protocol` derrière le proxy.

### Personnaliser l'analyse de la chaîne de requête

```js
// fragment
import qs from 'qs';

app.set('query parser', (str) => qs.parse(str, { depth: 1, arrayLimit: 20, parameterLimit: 50 }));
```

Limiter la profondeur et le nombre de paramètres réduit la surface d'attaque des analyseurs étendus.

## Le mode d'exécution `NODE_ENV`

La variable d'environnement `NODE_ENV` vaut classiquement `development`, `test` ou `production`.

```js
if (app.get('env') === 'development') {
  app.set('json spaces', 2); // JSON indenté pour le confort de lecture
}
```

En production, lancez avec `NODE_ENV=production` : Express met en cache les vues et les bibliothèques réduisent leurs messages détaillés.

## Sous-applications et `app.mountpath`

Une application Express peut en contenir une autre.

```js
// fichier complet : sous-app.js
import express from 'express';

const admin = express(); // une application complète, indépendante

admin.get('/', (req, res) => {
  console.log('Chemin de montage :', admin.mountpath); // '/admin'
  res.send('Accueil administration');
});

admin.on('mount', (parent) => {
  console.log('Sous-application montée sur', parent.get('env'));
});

const app = express();
app.use('/admin', admin); // GET /admin -> admin.get('/')

app.listen(3000, () => console.log('http://localhost:3000/admin'));
```

Une sous-application a ses propres réglages (vues, moteur) ; c'est la différence avec un simple `Router`.

### Router ou sous-application ?

| Critère | `express.Router()` | Sous-application `express()` |
|---------|--------------------|------------------------------|
| Réglages propres (`view engine`, `trust proxy`) | Non (ceux de l'application) | Oui |
| Poids | Très léger | Application complète |
| Usage typique | Organiser les routes | Isoler un module autonome (administration avec ses propres vues) |

Dans la grande majorité des cas, un `Router` suffit.

## Sous-domaines

```js
// fragment
app.get('/', (req, res) => {
  console.log(req.subdomains); // pour 'api.monsite.com' : ['api']
  res.send(req.subdomains.includes('api') ? 'API' : 'Site');
});
```

## `app.locals` et `res.locals` (rappel)

- `app.locals` : variables communes à toute l'application.
- `res.locals` : variables liées à une seule requête.

## JSON : personnaliser la sérialisation

```js
// fragment
app.set('json spaces', 2);
app.set('json replacer', (key, value) => (key === 'passwordHash' ? undefined : value));
// res.json({ name: 'Awa', passwordHash: 'x' }) enverra seulement { "name": "Awa" }
```

Une bonne pratique plus simple : ne jamais mettre de champ sensible dans l'objet à envoyer.

## Les ordres de démarrage et d'arrêt

`app.listen` retourne l'objet serveur HTTP de Node (`http.Server`), utile pour l'arrêt propre (section « Arrêt propre (graceful shutdown) ») :

```js
const server = app.listen(3000);
server.close(() => console.log('Serveur arrêté'));
```

Autres méthodes utiles de l'application : `app.path()` retourne le chemin de montage complet, `app.render(vue, données, callback)` génère du HTML sans l'envoyer (e-mails HTML), et `app.engine(ext, fonction)` enregistre un moteur de templates. Les erreurs du serveur HTTP (`EADDRINUSE`, `EACCES`) peuvent aussi être écoutées avec `server.on('error', ...)`.

---

# Express avec TypeScript

TypeScript ajoute des **types** à JavaScript : le compilateur détecte beaucoup d'erreurs avant l'exécution.

## Installation

```bash
npm install express
npm install --save-dev typescript tsx @types/node @types/express
npx tsc --init
```

- `tsx` exécute directement les fichiers TypeScript (`npx tsx src/server.ts`), sans étape de compilation, ce qui est pratique en développement.
- `@types/express` fournit les types d'Express.

Pour un projet TypeScript en modules ES, un `tsconfig.json` de départ :

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "rootDir": "src",
    "outDir": "dist",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true
  },
  "include": ["src"]
}
```

Avec `NodeNext`, les imports relatifs doivent garder l'extension `.js` même dans les fichiers `.ts` (`import { x } from './utils.js'`). Scripts habituels :

```json
{
  "scripts": {
    "dev": "tsx watch src/server.ts",
    "build": "tsc",
    "start": "node dist/server.js"
  }
}
```

Installez des types dont la version majeure correspond à Express (`@types/express` en version 5 pour Express 5). Les versions récentes de Node savent aussi exécuter directement des fichiers `.ts` en retirant les annotations de types (*type stripping*) ; cette fonction impose de n'utiliser que de la syntaxe TypeScript « effaçable » et de citer l'extension `.ts` dans les imports : vérifiez la documentation de votre version de Node avant de l'adopter.

## Exemple typé

```ts
// fichier complet : src/server.ts
import express, { Request, Response, NextFunction } from 'express';

interface User {
  id: number;
  name: string;
}

const users: User[] = [{ id: 1, name: 'Awa' }];

const app = express();
app.use(express.json());

// Request<ParamsDict, ResBody, ReqBody, Query>
app.get('/users/:id', (req: Request<{ id: string }>, res: Response<User | { error: string }>) => {
  const user = users.find((u) => u.id === Number(req.params.id));
  if (!user) {
    res.status(404).json({ error: 'Utilisateur introuvable' });
    return;
  }
  res.json(user);
});

app.post('/users', (req: Request<{}, User, { name: string }>, res: Response<User>) => {
  const user: User = { id: users.length + 1, name: req.body.name };
  users.push(user);
  res.status(201).json(user);
});

app.use((err: Error, req: Request, res: Response, next: NextFunction) => {
  console.error(err.message);
  res.status(500).json({ error: 'Erreur interne du serveur' });
});

app.listen(3000, () => console.log('http://localhost:3000/users/1'));
```

Attention : les types TypeScript n'existent qu'à la compilation. **Ils ne valident pas les données reçues à l'exécution.** Combinez TypeScript avec une validation (Zod) pour les entrées du client.

### Déduire les types depuis un schéma Zod

Les types ne valident rien à l'exécution : on déclare donc la forme **une seule fois** dans un schéma, qui valide les données et fournit le type.

```ts
// fragment
import { z } from 'zod';

const createUserSchema = z.object({ name: z.string().trim().min(2) });
type CreateUserBody = z.infer<typeof createUserSchema>; // { name: string }

app.post('/users', (req: Request, res: Response) => {
  const result = createUserSchema.safeParse(req.body); // req.body est de type any : on le valide
  if (!result.success) {
    res.status(422).json({ error: 'Validation échouée' });
    return;
  }
  const body: CreateUserBody = result.data; // ici le type est garanti
  res.status(201).json({ name: body.name });
});
```

Les gestionnaires peuvent être `async` : leur type de retour est une promesse, et Express 5 transmet un rejet au gestionnaire d'erreurs.

## Ajouter une propriété à `Request`

Si un middleware ajoute `req.user`, déclarez-le pour que TypeScript le connaisse :

```ts
// fichier : src/types/express.d.ts
declare global {
  namespace Express {
    interface Request {
      user?: { id: number; role: string };
    }
  }
}
export {};
```

---

# Mise en production et déploiement

## De l'ordinateur au serveur

```mermaid
flowchart LR
    U[Utilisateur] --> P[Reverse proxy : Nginx, Caddy, load balancer]
    P --> A1[Instance Express 1]
    P --> A2[Instance Express 2]
    A1 --> DB[(Base de données)]
    A2 --> DB
```

## Avant de déployer

- `NODE_ENV=production`.
- Secrets dans les variables d'environnement de l'hébergeur.
- Port lu depuis `process.env.PORT` (la plupart des hébergeurs l'imposent).
- Helmet, CORS, limitation de débit, HTTPS (section « Sécuriser une application Express »).
- Stockage de sessions externe si vous utilisez des sessions.
- Journaux envoyés sur la sortie standard (l'hébergeur les collecte).
- Un script `start` dans `package.json`.

Ces recommandations recoupent les conseils officiels d'Express pour la production : activer TLS, utiliser Helmet, protéger les cookies, éviter les fonctions synchrones, journaliser correctement, gérer les exceptions, définir `NODE_ENV=production`, relancer automatiquement l'application, utiliser un reverse proxy, mettre en cache et répartir la charge sur plusieurs instances.

## Configuration par environnement et secrets

- Le **même artefact** (image Docker, archive) est déployé partout ; seules les variables d'environnement changent entre test, préproduction et production.
- Les secrets (clés de signature, mots de passe de base de données) viennent du gestionnaire de secrets de la plateforme, jamais du dépôt Git ni de l'image.
- Utilisez des secrets **différents** selon l'environnement : la compromission de la préproduction ne doit pas donner accès à la production.

## Un gestionnaire de processus : PM2

En production, il faut relancer l'application si elle plante, et utiliser tous les cœurs du processeur.

```bash
npm install --global pm2
pm2 start src/server.js --name mon-api -i max   # -i max : un processus par cœur
pm2 status
pm2 logs mon-api
pm2 restart mon-api
pm2 startup && pm2 save                          # relance au redémarrage de la machine
```

Un fichier de configuration évite de répéter les options en ligne de commande. Dans un projet en modules ES, il porte l'extension `.cjs` car PM2 le charge en CommonJS :

```js
// fichier : ecosystem.config.cjs
module.exports = {
  apps: [
    {
      name: 'mon-api',
      script: 'src/server.js',
      instances: 'max',      // un processus par cœur
      exec_mode: 'cluster',
      env_production: { NODE_ENV: 'production', PORT: 3000 },
    },
  ],
};
```

```bash
pm2 start ecosystem.config.cjs --env production
```

Sur une plateforme qui relance déjà les conteneurs (Docker, Kubernetes, Render), PM2 n'est généralement pas nécessaire : un processus par conteneur suffit.

## Docker

```dockerfile
# fichier : Dockerfile
FROM node:22-alpine
WORKDIR /app

COPY package*.json ./
RUN npm ci --omit=dev

COPY . .

ENV NODE_ENV=production
EXPOSE 3000

USER node
CMD ["node", "src/server.js"]
```

Fichier `.dockerignore` :

```text
node_modules
.env
.git
```

Construction et lancement :

```bash
docker build -t mon-api .
docker run -p 3000:3000 -e JWT_SECRET=un-secret mon-api
```

Le Dockerfile ci-dessus convient à un projet JavaScript. Choisissez comme image de base une version **LTS** de Node en cours de support (vérifiez nodejs.org/releases) plutôt qu'un numéro figé dans le temps. Pour un projet TypeScript, un build en **deux étapes** évite d'embarquer le compilateur :

```dockerfile
# fichier : Dockerfile (TypeScript)
FROM node:22-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:22-alpine
WORKDIR /app
ENV NODE_ENV=production
COPY package*.json ./
RUN npm ci --omit=dev
COPY --from=build /app/dist ./dist
USER node
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s CMD node -e "fetch('http://localhost:3000/health').then((r) => process.exit(r.ok ? 0 : 1)).catch(() => process.exit(1))"
CMD ["node", "dist/server.js"]
```

Deux points de vigilance : lancez `node` directement (`CMD ["node", ...]`) et non `npm start`, car npm ne relaie pas toujours le signal `SIGTERM` à l'application, ce qui empêche l'arrêt propre ; et si le processus se comporte mal comme processus principal du conteneur (processus zombies), démarrez le conteneur avec `docker run --init`.

## Arrêt propre (graceful shutdown)

Quand l'hébergeur arrête votre application, il envoie un signal `SIGTERM`. Au lieu de couper brutalement les requêtes en cours, on arrête d'accepter de nouvelles connexions, on termine les requêtes en cours, puis on ferme la base.

```js
// fichier complet : graceful.js
import express from 'express';

const app = express();

app.get('/slow', async (req, res) => {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  res.send('Terminé');
});

const server = app.listen(3000, () => console.log('http://localhost:3000/slow'));

function shutdown(signal) {
  console.log(`${signal} reçu : arrêt en cours...`);

  server.close(async (error) => {
    if (error) {
      console.error('Erreur à la fermeture du serveur :', error.message);
      process.exit(1);
    }
    // ici : fermer la base de données (await mongoose.disconnect(), await pool.end(), etc.)
    console.log('Arrêt propre terminé');
    process.exit(0);
  });

  // filet de sécurité : si ça traîne, on force l'arrêt après 10 secondes
  setTimeout(() => {
    console.error('Arrêt forcé après délai dépassé');
    process.exit(1);
  }, 10_000).unref();
}

process.on('SIGTERM', () => shutdown('SIGTERM'));
process.on('SIGINT', () => shutdown('SIGINT')); // Ctrl+C
```

Un point subtil : `server.close()` cesse d'accepter de nouvelles connexions mais **attend la fin des connexions persistantes** (keep-alive), même inactives. Les versions récentes de Node ferment les connexions inactives lors de `close()` ; sur d'autres versions, ou pour fermer de force les connexions restantes, utilisez `server.closeIdleConnections()` puis `server.closeAllConnections()` après un délai :

```js
// fragment : dans la fonction shutdown, après server.close(...)
server.closeIdleConnections(); // coupe les connexions inactives tout de suite
setTimeout(() => server.closeAllConnections(), 8_000).unref(); // puis les autres, si elles traînent
```

Les connexions longues (SSE, WebSocket) ne se terminent pas d'elles-mêmes : fermez-les explicitement avant d'attendre la fin du serveur.

## Routes de santé

Les orchestrateurs (Docker, Kubernetes, load balancers) vérifient qu'une application est vivante en appelant une route dédiée :

```js
app.get('/health', (req, res) => res.json({ status: 'ok', uptime: process.uptime() }));
```

Distinguez deux questions : l'application est-elle **vivante** (*liveness* : faut-il la redémarrer ?) et est-elle **prête** à recevoir du trafic (*readiness* : sa base est-elle accessible ?). Une route de vivacité ne dépend d'aucun service externe, sinon une panne de base provoquerait le redémarrage en boucle de toutes les instances.

```js
// fragment
app.get('/health/live', (req, res) => res.json({ status: 'ok' }));

app.get('/health/ready', async (req, res) => {
  try {
    await pool.query('SELECT 1'); // vérifie la connexion à la base
    res.json({ status: 'ready' });
  } catch {
    res.status(503).json({ status: 'unavailable' }); // le load balancer cessera d'envoyer du trafic
  }
});
```

## Reverse proxy Nginx (configuration minimale)

```nginx
server {
    listen 80;
    server_name api.monsite.com;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

N'oubliez pas `app.set('trust proxy', 1)` côté Express pour que `req.ip` et `req.protocol` soient corrects.

Pour des WebSocket, ajoutez les en-têtes de changement de protocole ; pour du SSE, désactivez la mise en tampon :

```nginx
location /socket.io/ {
    proxy_pass http://127.0.0.1:3000;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
}

location /events {
    proxy_pass http://127.0.0.1:3000;
    proxy_http_version 1.1;
    proxy_buffering off;
}
```

Le HTTPS se configure au même endroit : Certbot (Let's Encrypt) automatise l'obtention et le renouvellement des certificats, et Caddy les gère sans configuration.

## Où héberger

Render, Railway, Fly.io, Heroku, un VPS (DigitalOcean, Hetzner, OVH) ou un service cloud (AWS, Google Cloud, Azure). Pour un début, une plateforme gérée (Render, Railway) est la plus simple.

## Intégration et déploiement continus

Automatisez la chaîne qui mène du code à la production : chaque modification est vérifiée avant d'être déployée.

```mermaid
flowchart LR
    A["Commit sur Git"] --> B["Intégration continue : installation, tests, npm audit"]
    B -->|"échec"| X["Arrêt : le code n'est pas déployé"]
    B -->|"succès"| C["Construction de l'image Docker"]
    C --> D["Déploiement"]
    D --> E["Vérification de la route de santé"]
    E -->|"échec"| F["Retour à la version précédente"]
    E -->|"succès"| G["Version en production"]
```

## Observabilité et passage à l'échelle

- **Journaux** : structurés, sur la sortie standard, avec identifiant de requête.
- **Métriques** : durée et nombre de requêtes, taux d'erreur, utilisation mémoire. Le paquet `prom-client` expose des métriques au format Prometheus.
- **Suivi d'erreurs** : un service comme Sentry regroupe les exceptions avec leur contexte.
- **Application sans état** : pour ajouter des instances, rien d'important ne doit vivre dans la mémoire d'un processus. Sessions, limitation de débit, caches et fichiers envoyés doivent passer par un stockage partagé (Redis, base de données, stockage d'objets).

---

# Migrer d'Express 4 vers Express 5

Si vous lisez un tutoriel ancien ou maintenez un vieux projet, voici les changements importants.

| Sujet | Express 4 | Express 5 |
|-------|-----------|-----------|
| Version de Node minimale | Très ancienne | Node 18 |
| Erreurs dans les gestionnaires `async` | Non gérées (il fallait `try/catch` + `next`) | Transmises automatiquement au gestionnaire d'erreurs |
| Jokers dans les chemins | `'/*'` | `'/*splat'` (joker nommé) ; `'/{*splat}'` pour inclure la racine |
| Paramètre optionnel | `'/:id?'` | `'/{:id}'` |
| `req.body` sans analyseur | `{}` | `undefined` |
| `express.urlencoded` : `extended` | `true` | `false` |
| Analyseur de `req.query` | `'extended'` (`qs`) | `'simple'` |
| `res.redirect('back')` | Supporté | Supprimé : utiliser `req.get('Referrer') \|\| '/'` |
| `res.send(status)` | Supporté (obsolète) | Supprimé : `res.sendStatus(status)` |
| `res.json(obj, status)` | Supporté (obsolète) | Supprimé : `res.status(status).json(obj)` |
| `res.sendfile` (minuscule) | Obsolète | Supprimé : `res.sendFile` |
| `app.del()` | Obsolète | Supprimé : `app.delete()` |
| `req.param(name)` | Obsolète | Supprimé : `req.params`, `req.body`, `req.query` |
| `app.listen` callback | Sans paramètre | Reçoit l'erreur éventuelle |
| `res.status(code)` | Accepte n'importe quoi | Entier entre 100 et 999 seulement |
| `express.static` et fichiers cachés (`.xxx`) | Servis | Ignorés par défaut (`dotfiles: 'ignore'`) |
| `res.clearCookie` | Pouvait recevoir `maxAge`/`expires` | Ces options sont ignorées |
| `req.query` | Propriété modifiable | Accesseur en lecture seule, recalculé à chaque lecture |
| `req.host` | Sans le numéro de port | Inclut le port s'il est présent |
| Paramètre avec expression régulière `'/:id(\\d+)'` | Accepté | Non supporté : `RegExp` JavaScript, `app.param` ou validation |
| `req.acceptsCharset`, `req.acceptsEncoding`, `req.acceptsLanguage` | Noms au singulier | Supprimés : noms au pluriel (`req.acceptsCharsets`, etc.) |
| `app.param(fonction)` | Forme à un seul argument supportée | Supprimée : `app.param(nom, fonction)` |

Exemples de conversion :

```js
// Express 4
app.get('/files/*', handler);
app.get('/users/:id?', handler);

// Express 5
app.get('/files/*path', handler);
app.get('/users{/:id}', handler);
```

Un outil de migration automatique existe : `npx @expressjs/codemod upgrade`.

## Procédure de migration recommandée

1. **Préparez l'environnement** : Node 18 au minimum, idéalement une version LTS récente, et une suite de tests qui passe sur Express 4.
2. **Travaillez sur une branche** : `npm install express@5`.
3. **Lancez l'outil de migration** : `npx @expressjs/codemod upgrade` corrige automatiquement une partie des changements (méthodes supprimées, signatures). Relisez son résultat, il ne remplace pas la revue.
4. **Corrigez les chemins** : recherchez les routes contenant `*`, `?`, `+` ou des parenthèses dans une chaîne ; une erreur de syntaxe de chemin se manifeste dès le démarrage (message du type `Missing parameter name`).
5. **Vérifiez les lectures de `req.body`** : un code qui supposait `req.body` toujours défini doit gérer `undefined` (`req.body ?? {}`).
6. **Cherchez les écritures dans `req.query`** et les anciennes signatures (`res.send(404)`, `res.json(obj, status)`, `res.redirect('back')`).
7. **Vérifiez les middlewares tiers** : consultez les notes de version de chaque paquet pour sa compatibilité avec Express 5, et mettez-les à jour.
8. **Supprimez les enrobages `try/catch` + `next(error)`** devenus inutiles dans les gestionnaires `async` (facultatif, mais simplifie le code).
9. **Testez les chemins d'erreur** : une route `async` qui échoue doit désormais atteindre votre middleware d'erreur ; vérifiez qu'elle renvoie bien le format attendu.
10. **Déployez progressivement** avec surveillance des erreurs 5xx, et gardez la possibilité de revenir en arrière.

## Erreurs fréquentes après migration

| Symptôme | Cause | Correction |
|----------|-------|------------|
| Erreur au démarrage sur un chemin | Syntaxe `*` ou `?` d'Express 4 | `/*splat`, `{/:id}` |
| `TypeError` en écrivant dans `req.query` | `req.query` est en lecture seule | Stocker dans une autre propriété |
| `Cannot destructure property of undefined` sur `req.body` | Corps non analysé | `express.json()` avant la route, ou `req.body ?? {}` |
| Les paramètres imbriqués `a[b]=1` ont disparu | Analyseur `simple` par défaut | `app.set('query parser', 'extended')` |
| Les fichiers cachés ne sont plus servis | `dotfiles: 'ignore'` | Déplacer le fichier, ou `dotfiles: 'allow'` si c'est voulu |

---

# Les pièges fréquents et les bonnes pratiques

## Les erreurs de débutant

| Symptôme | Cause probable | Solution |
|----------|----------------|----------|
| La page tourne sans fin | `next()` oublié ou aucune réponse envoyée | Toujours répondre ou appeler `next()` |
| `Cannot set headers after they are sent` (`ERR_HTTP_HEADERS_SENT`) | Deux réponses pour une requête | `return res.json(...)` |
| `req.body` vaut `undefined` | `express.json()` absent ou placé après la route | Le déclarer avant les routes |
| `Cannot GET /xxx` | Route absente, mauvaise méthode ou mauvais chemin | Vérifier méthode et URL ; ordre des routes |
| `EADDRINUSE` | Le port est déjà utilisé | Changer de port ou arrêter l'autre processus |
| `Cannot use import statement outside a module` | `"type": "module"` absent | L'ajouter dans `package.json`, ou utiliser `require` |
| `__dirname is not defined` | Modules ES | `import.meta.dirname` (Node 20.11+) ou `fileURLToPath` |
| Erreur CORS dans le navigateur | CORS non configuré | Section « CORS : autoriser d'autres origines » |
| Le middleware d'erreur ne se déclenche pas | Moins de 4 paramètres, ou placé avant les routes | `(err, req, res, next)` en dernier |
| La route `/users/:id` capture `/users/new` | Ordre des routes | Placer les routes précises avant les routes à paramètre |
| `req.params.id` est une chaîne | Normal | `Number(req.params.id)` |
| Le serveur plante au premier `throw` dans un callback | Erreur hors du cycle Express | `try/catch`, filet `process.on('uncaughtException')` |

## Les différences entre développement et production

| Sujet | Développement | Production |
|-------|---------------|------------|
| `NODE_ENV` | `development` | `production` (cache des vues, messages d'erreur sobres) |
| Messages d'erreur | Détaillés, pile d'appels visible | Génériques côté client, détaillés dans les journaux |
| HTTPS et cookies `secure` | Souvent HTTP local | HTTPS obligatoire, `trust proxy` réglé |
| CORS | Origine locale (`localhost:5173`) | Liste précise des domaines réels |
| Sessions, limitation de débit, cache | Mémoire du processus | Stockage partagé (Redis) |
| Fichiers statiques et compression | Servis par Express | Souvent déléguées au reverse proxy ou à un CDN |
| Secrets | Fichier `.env` local | Gestionnaire de secrets de la plateforme |
| Redémarrage | `node --watch` | Gestionnaire de processus ou orchestrateur |

## L'ordre idéal des déclarations

```js
// 1. Middlewares de sécurité et d'infrastructure
app.use(helmet());
app.use(cors(corsOptions));
app.use(compression());
app.use(morgan('dev'));

// 2. Analyse du corps
app.use(express.json({ limit: '100kb' }));
app.use(express.urlencoded({ extended: false }));

// 3. Fichiers statiques
app.use(express.static('public'));

// 4. Routes
app.use('/api/v1', apiRoutes);

// 5. Route inconnue (404)
app.use(notFound);

// 6. Gestionnaire d'erreurs (toujours en dernier)
app.use(errorHandler);
```

## Bonnes pratiques à retenir dans la durée

- Une seule responsabilité par fichier, par fonction, par middleware.
- Un format de réponse et un format d'erreur uniques dans toute l'API.
- Des codes HTTP exacts : ne renvoyez pas 200 pour une erreur.
- Valider toutes les entrées, ne renvoyer que les champs nécessaires.
- Journaliser les erreurs côté serveur, ne pas les détailler au client.
- Écrire des tests pour les routes critiques.
- Garder les dépendances à jour (`npm outdated`, `npm audit`).
- Ne jamais mettre de secret dans le code ou dans Git.

### D'où viennent ces recommandations ?

Toutes les pratiques ne se valent pas : certaines sont des recommandations officielles, d'autres des conventions de la communauté, d'autres de simples choix d'architecture.

| Origine | Exemples dans ce cours |
|---------|------------------------|
| **Recommandations officielles** d'Express et de Node | `NODE_ENV=production`, Helmet, TLS, cookies sécurisés, éviter les fonctions synchrones dans les routes, journalisation avec un outil dédié, gestion des exceptions, relance automatique, reverse proxy, mise en cache |
| **Conventions de la communauté** | Découpage routes, contrôleurs, services ; fichiers `users.routes.js` ; format `{ data, meta }` ; `app.js` séparé de `server.js` |
| **Choix d'architecture** (selon le projet) | Organisation par couche ou par fonctionnalité, sessions ou JWT, ORM ou pilote natif, Zod ou express-validator, Fastify ou Express |

Les deux dernières lignes se discutent et se justifient ; la première se suit sauf raison précise.

### Le code défensif au quotidien

- Considérez que toute valeur venant de `req` est inconnue : `typeof`, bornes, formats.
- Écrivez `return` devant chaque réponse envoyée au milieu d'une fonction.
- N'utilisez jamais de variable globale mutable pour stocker l'état partagé entre requêtes : elle est partagée par **tous** les utilisateurs, et perdue ou dupliquée avec plusieurs instances.
- N'envoyez pas d'objet de base de données entier : sélectionnez les champs exposés.
- Gardez `await` devant chaque appel asynchrone : une promesse oubliée s'exécute sans que son erreur soit attrapée par Express.

---

# Projet complet : une API de gestion de tâches avec authentification

Ce projet rassemble les notions du cours : structure en couches, validation, authentification JWT, routes protégées, gestion d'erreurs, sécurité, arrêt propre. Les données sont en mémoire pour que l'exemple soit exécutable sans base de données ; remplacer la couche `services` par une base (section « Accéder à une base de données ») ne change pas le reste du code.

## Vue d'ensemble de l'architecture

```mermaid
flowchart LR
    C["Client"] --> A["app.js : helmet, cors, morgan, express.json"]
    A --> R["Routeurs : auth.routes, tasks.routes"]
    R --> M["Middlewares : authenticate, validate"]
    M --> S["Services : users, tasks"]
    S --> R
    A -.->|"erreur"| E["notFound puis errorHandler"]
    M -.->|"erreur"| E
    S -.->|"erreur"| E
```

Le parcours d'une requête `POST /api/tasks` illustre le rôle de chaque couche :

```mermaid
sequenceDiagram
    participant C as Client
    participant A as app.js
    participant T as tasks.routes
    participant M as authenticate et validate
    participant S as tasks.service
    C->>A: POST /api/tasks avec jeton et JSON
    A->>A: helmet, cors, express.json
    A->>T: Routeur monté sur /api/tasks
    T->>M: Vérification du jeton, puis validation du corps
    M->>S: tasksService.create(userId, données)
    S-->>T: Tâche créée
    T-->>C: 201 Created avec Location
```

## Installation

```bash
mkdir tasks-api && cd tasks-api
npm init -y
npm pkg set type=module
npm install express helmet cors morgan express-rate-limit jsonwebtoken bcryptjs zod
```

Arborescence :

```text
tasks-api/
  package.json
  .env
  src/
    server.js
    app.js
    config.js
    errors.js
    middlewares/
      auth.js
      validate.js
      error-handler.js
    routes/
      auth.routes.js
      tasks.routes.js
    services/
      users.service.js
      tasks.service.js
```

Fichier `.env` :

```text
NODE_ENV=development
PORT=3000
JWT_SECRET=remplacez-par-une-longue-chaine-aleatoire
```

Dans `package.json` :

```json
{
  "scripts": {
    "start": "node --env-file=.env src/server.js",
    "dev": "node --watch --env-file=.env src/server.js"
  }
}
```

## Configuration et erreurs

```js
// src/config.js
if (!process.env.JWT_SECRET) {
  console.error('JWT_SECRET est obligatoire (voir le fichier .env)');
  process.exit(1);
}

export const config = {
  env: process.env.NODE_ENV ?? 'development',
  port: Number(process.env.PORT) || 3000,
  jwtSecret: process.env.JWT_SECRET,
};
```

```js
// src/errors.js
export class AppError extends Error {
  constructor(message, status = 500, details = undefined) {
    super(message);
    this.status = status;
    this.details = details;
  }
}
```

## Services

```js
// src/services/users.service.js
import bcrypt from 'bcryptjs';
import { AppError } from '../errors.js';

const users = [];

export async function register({ email, password }) {
  if (users.some((user) => user.email === email)) {
    throw new AppError('Cet e-mail est déjà utilisé', 409);
  }
  const user = {
    id: users.length + 1,
    email,
    passwordHash: await bcrypt.hash(password, 12),
    role: 'user',
  };
  users.push(user);
  return { id: user.id, email: user.email };
}

export async function verifyCredentials({ email, password }) {
  const user = users.find((u) => u.email === email);
  const valid = user && (await bcrypt.compare(password, user.passwordHash));
  if (!valid) throw new AppError('Identifiants invalides', 401);
  return user;
}
```

```js
// src/services/tasks.service.js
import { AppError } from '../errors.js';

const tasks = [];
let nextId = 1;

export function list(ownerId, { done, page, limit }) {
  let result = tasks.filter((task) => task.ownerId === ownerId);
  if (done !== undefined) result = result.filter((task) => task.done === done);

  const total = result.length;
  const start = (page - 1) * limit;
  return { data: result.slice(start, start + limit), meta: { page, limit, total } };
}

export function getOwned(ownerId, id) {
  const task = tasks.find((t) => t.id === id);
  if (!task) throw new AppError('Tâche introuvable', 404);
  if (task.ownerId !== ownerId) throw new AppError('Accès interdit', 403);
  return task;
}

export function create(ownerId, { title, description }) {
  const task = { id: nextId++, ownerId, title, description, done: false, createdAt: new Date().toISOString() };
  tasks.push(task);
  return task;
}

export function update(ownerId, id, changes) {
  const task = getOwned(ownerId, id);
  Object.assign(task, changes);
  return task;
}

export function remove(ownerId, id) {
  const task = getOwned(ownerId, id);
  tasks.splice(tasks.indexOf(task), 1);
}
```

## Middlewares

```js
// src/middlewares/validate.js
import { AppError } from '../errors.js';

// source : 'body', 'query' ou 'params'
export function validate(schema, source = 'body') {
  return (req, res, next) => {
    const result = schema.safeParse(req[source]);
    if (!result.success) {
      const details = result.error.issues.map((issue) => ({
        field: issue.path.join('.'),
        message: issue.message,
      }));
      throw new AppError('Validation échouée', 422, details);
    }
    // req.query est en lecture seule dans Express 5 : on stocke le résultat ailleurs
    req.validated = { ...(req.validated ?? {}), [source]: result.data };
    next();
  };
}
```

```js
// src/middlewares/auth.js
import jwt from 'jsonwebtoken';
import { config } from '../config.js';
import { AppError } from '../errors.js';

export function authenticate(req, res, next) {
  const [scheme, token] = (req.get('Authorization') ?? '').split(' ');
  if (scheme !== 'Bearer' || !token) throw new AppError('Jeton manquant', 401);

  try {
    const payload = jwt.verify(token, config.jwtSecret, { algorithms: ['HS256'] }); // algorithme imposé
    req.user = { id: payload.sub, role: payload.role };
    next();
  } catch (error) {
    console.error('Jeton refusé :', error.message);
    throw new AppError('Jeton invalide ou expiré', 401);
  }
}
```

```js
// src/middlewares/error-handler.js
import { AppError } from '../errors.js';

export function notFound(req, res, next) {
  next(new AppError(`Route introuvable : ${req.method} ${req.originalUrl}`, 404));
}

export function errorHandler(err, req, res, next) {
  if (res.headersSent) return next(err);

  let status = err.status ?? 500;
  let message = err.message;

  if (err.type === 'entity.parse.failed') {
    status = 400;
    message = 'JSON invalide';
  }

  if (err.type === 'entity.too.large') {
    status = 413;
    message = 'Corps de requête trop volumineux';
  }

  if (status >= 500) {
    console.error(err);
    message = 'Erreur interne du serveur';
  }

  res.status(status).json({ error: message, details: err.details });
}
```

## Routes

```js
// src/routes/auth.routes.js
import { Router } from 'express';
import jwt from 'jsonwebtoken';
import rateLimit from 'express-rate-limit';
import { z } from 'zod';
import { config } from '../config.js';
import { validate } from '../middlewares/validate.js';
import * as usersService from '../services/users.service.js';

const router = Router();

const credentialsSchema = z.object({
  email: z.string().trim().toLowerCase().pipe(z.email('E-mail invalide')),
  password: z.string().min(8, 'Au moins 8 caractères'),
});

const authLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 20,
  message: { error: 'Trop de tentatives, réessayez plus tard' },
});

router.use(authLimiter);

router.post('/register', validate(credentialsSchema), async (req, res) => {
  const user = await usersService.register(req.validated.body);
  res.status(201).json({ data: user });
});

router.post('/login', validate(credentialsSchema), async (req, res) => {
  const user = await usersService.verifyCredentials(req.validated.body);
  const token = jwt.sign({ sub: user.id, role: user.role }, config.jwtSecret, { expiresIn: '15m' });
  res.json({ token });
});

export default router;
```

```js
// src/routes/tasks.routes.js
import { Router } from 'express';
import { z } from 'zod';
import { authenticate } from '../middlewares/auth.js';
import { validate } from '../middlewares/validate.js';
import * as tasksService from '../services/tasks.service.js';

const router = Router();
router.use(authenticate); // toutes les routes de ce routeur exigent un jeton

const idSchema = z.object({ id: z.coerce.number().int().positive() });

const createSchema = z.object({
  title: z.string().trim().min(2).max(100),
  description: z.string().trim().max(500).default(''),
});

const updateSchema = z
  .object({
    title: z.string().trim().min(2).max(100),
    description: z.string().trim().max(500),
    done: z.boolean(),
  })
  .partial()
  .refine((value) => Object.keys(value).length > 0, 'Au moins un champ à modifier');

const listSchema = z.object({
  page: z.coerce.number().int().min(1).default(1),
  limit: z.coerce.number().int().min(1).max(50).default(10),
  done: z.enum(['true', 'false']).transform((value) => value === 'true').optional(),
});

router.get('/', validate(listSchema, 'query'), (req, res) => {
  res.json(tasksService.list(req.user.id, req.validated.query));
});

router.post('/', validate(createSchema), (req, res) => {
  const task = tasksService.create(req.user.id, req.validated.body);
  res.status(201).location(`/api/tasks/${task.id}`).json({ data: task });
});

router.get('/:id', validate(idSchema, 'params'), (req, res) => {
  res.json({ data: tasksService.getOwned(req.user.id, req.validated.params.id) });
});

router.patch('/:id', validate(idSchema, 'params'), validate(updateSchema), (req, res) => {
  const task = tasksService.update(req.user.id, req.validated.params.id, req.validated.body);
  res.json({ data: task });
});

router.delete('/:id', validate(idSchema, 'params'), (req, res) => {
  tasksService.remove(req.user.id, req.validated.params.id);
  res.status(204).end();
});

export default router;
```

## Application et serveur

```js
// src/app.js
import express from 'express';
import helmet from 'helmet';
import cors from 'cors';
import morgan from 'morgan';
import { config } from './config.js';
import authRoutes from './routes/auth.routes.js';
import tasksRoutes from './routes/tasks.routes.js';
import { notFound, errorHandler } from './middlewares/error-handler.js';

const app = express();

app.set('trust proxy', 1);
app.use(helmet());
app.use(cors({ origin: ['http://localhost:5173'], credentials: true }));
if (config.env !== 'test') app.use(morgan(config.env === 'production' ? 'combined' : 'dev'));

app.use(express.json({ limit: '100kb' }));

app.get('/health', (req, res) => res.json({ status: 'ok', uptime: process.uptime() }));

app.use('/api/auth', authRoutes);
app.use('/api/tasks', tasksRoutes);

app.use(notFound);
app.use(errorHandler);

export default app;
```

```js
// src/server.js
import app from './app.js';
import { config } from './config.js';

const server = app.listen(config.port, () => {
  console.log(`API prête sur http://localhost:${config.port} (${config.env})`);
});

function shutdown(signal) {
  console.log(`${signal} reçu : arrêt en cours`);
  server.close((error) => {
    if (error) {
      console.error('Erreur à la fermeture :', error.message);
      process.exit(1);
    }
    process.exit(0);
  });
  setTimeout(() => process.exit(1), 10_000).unref();
}

process.on('SIGTERM', () => shutdown('SIGTERM'));
process.on('SIGINT', () => shutdown('SIGINT'));
```

## Utilisation

```bash
npm run dev

# 1. S'inscrire
curl -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"awa@example.com","password":"MotDePasse123!"}'

# 2. Se connecter et récupérer le jeton
curl -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"awa@example.com","password":"MotDePasse123!"}'

# 3. Créer une tâche (remplacez TOKEN)
curl -X POST http://localhost:3000/api/tasks \
  -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
  -d '{"title":"Apprendre Express"}'

# 4. Lister, modifier, supprimer
curl "http://localhost:3000/api/tasks?done=false&page=1&limit=5" -H "Authorization: Bearer TOKEN"
curl -X PATCH http://localhost:3000/api/tasks/1 -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d '{"done":true}'
curl -X DELETE http://localhost:3000/api/tasks/1 -H "Authorization: Bearer TOKEN" -i
```

## Tester le projet

Les tests s'exécutent sans serveur grâce à Supertest (section « Tester une application Express »). Créez un fichier `.env.test` contenant `NODE_ENV=test` et un `JWT_SECRET` de test, puis ajoutez dans `package.json` le script `"test": "node --env-file=.env.test --test"` après `npm install --save-dev supertest`.

```js
// fichier complet : tests/tasks.test.js
import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import request from 'supertest';
import app from '../src/app.js';

describe('API tâches', () => {
  const credentials = { email: 'awa@example.com', password: 'MotDePasse123!' };
  let token;

  test('inscription puis connexion', async () => {
    const register = await request(app).post('/api/auth/register').send(credentials);
    assert.equal(register.status, 201);

    const login = await request(app).post('/api/auth/login').send(credentials);
    assert.equal(login.status, 200);
    token = login.body.token;
    assert.ok(token);
  });

  test('refuse l\'accès sans jeton', async () => {
    const response = await request(app).get('/api/tasks');
    assert.equal(response.status, 401);
  });

  test('crée puis liste une tâche', async () => {
    const created = await request(app)
      .post('/api/tasks')
      .set('Authorization', `Bearer ${token}`)
      .send({ title: 'Apprendre Express' });
    assert.equal(created.status, 201);
    assert.match(created.headers.location, /^\/api\/tasks\/\d+$/);

    const list = await request(app).get('/api/tasks').set('Authorization', `Bearer ${token}`);
    assert.equal(list.body.data.length, 1);
  });

  test('refuse un titre trop court', async () => {
    const response = await request(app)
      .post('/api/tasks')
      .set('Authorization', `Bearer ${token}`)
      .send({ title: 'a' });
    assert.equal(response.status, 422);
  });
});
```

Les tests de ce fichier partagent volontairement l'état en mémoire et dépendent de leur ordre ; avec une vraie base, on préférera un état propre avant chaque test.

## Pistes d'évolution

Le projet est volontairement minimal. Pour l'amener vers une application réelle :

- remplacer les services en mémoire par une base de données et un dépôt (section « Accéder à une base de données ») ;
- ajouter le jeton de rafraîchissement (section « Le jeton de rafraîchissement ») ;
- ajouter la journalisation avec Pino et un identifiant de requête ;
- distinguer routes de vivacité et de disponibilité (liveness et readiness) et créer un Dockerfile (section « Mise en production et déploiement ») ;
- documenter l'API avec OpenAPI ;
- migrer vers TypeScript en conservant les schémas Zod comme source des types.

## Ce que ce projet applique

| Notion | Où la trouver dans le projet |
|--------|-------------------------------|
| Routage et routeurs | `routes/*.routes.js`, `app.use('/api/...')` |
| Middlewares (application, routeur, route, erreur) | `app.js`, `router.use(authenticate)`, `validate(...)`, `error-handler.js` |
| Analyse du corps | `express.json({ limit })` |
| Validation | `validate.js` + schémas Zod |
| Authentification et autorisation | `auth.js`, `jwt.sign`, contrôle de propriétaire dans `getOwned` |
| Gestion d'erreurs | `AppError`, `notFound`, `errorHandler` |
| Sécurité | Helmet, CORS, limitation de débit, hachage bcrypt, limite de taille |
| Organisation en couches | routes, services, middlewares, configuration |
| Variables d'environnement | `.env`, `config.js` |
| Arrêt propre et route de santé | `server.js`, `/health` |

---

Fin du cours. Pour aller plus loin, la documentation officielle (expressjs.com) détaille chaque méthode de l'API, et chaque paquet cité (Helmet, Multer, Mongoose, Zod, Socket.IO) dispose de sa propre documentation.
