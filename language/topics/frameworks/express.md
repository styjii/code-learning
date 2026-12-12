# Avant de commencer : comment utiliser ce cours

*Guide complet d'Express.js pour débutants, de la première route à la mise en production : Express 5 et Node.js 20 ou plus récent*

Ce cours explique Express.js depuis zéro. Il suppose que vous savez écrire un peu de JavaScript (variables, fonctions, objets, tableaux). Tout le reste (HTTP, serveur, API, base de données, sécurité, déploiement) est expliqué pas à pas.

Version de référence : **Express 5** (la version actuelle) avec **Node.js 20 ou plus récent**. Les chapitres sur les bases de données relationnelles utilisent **PostgreSQL** et **Prisma ORM 7**. Les différences avec Express 4 sont indiquées au fil du cours et regroupées dans la section « Migrer d'Express 4 vers Express 5 ».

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
    K --> K2["Modélisation relationnelle et Prisma ORM"]
    K2 --> K3["Authentification persistée avec Prisma"]
    K3 --> L["CORS, journalisation, sécurité, performance"]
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

## `app.listen` en détail

### Syntaxe

```text
app.listen([port [, hôte [, file_attente]]] [, callback])
```

| Paramètre | Rôle | Valeur par défaut |
|-----------|------|-------------------|
| `port` | Numéro de port (0 à 65535). Avec **`0`**, le système choisit un port libre (pratique pour les tests) | Un port aléatoire si omis |
| `hôte` | Adresse d'une interface réseau à écouter : `'127.0.0.1'` (cette machine seulement), `'0.0.0.0'` (toutes les interfaces IPv4) | Toutes les interfaces |
| `file_attente` (*backlog*) | Nombre maximal de connexions en attente d'acceptation | Valeur du système |
| `callback` | Fonction appelée quand le serveur écoute, ou **avec l'erreur** si le démarrage échoue (Express 5) | Aucune |

### Ce qu'elle fait réellement

`app.listen` n'est qu'un raccourci. L'objet `app` est une **fonction** `(req, res) => {...}`, que le module `http` de Node sait utiliser comme gestionnaire de requêtes. Les deux écritures suivantes sont **équivalentes** :

```js
// fragment
import http from 'node:http';

app.listen(3000);                          // raccourci Express

const server = http.createServer(app);     // écriture explicite
server.listen(3000);
```

`app.listen` **retourne** l'objet `http.Server` de Node. On le conserve pour lire le port réel, fermer proprement le serveur ou régler ses délais :

```js
// fichier complet : listen-detail.js
import express from 'express';

const app = express();
app.get('/', (req, res) => res.send('ok'));

const server = app.listen(0, '127.0.0.1', (error) => {   // port 0 : le système choisit
  if (error) {
    console.error(error.code); // 'EADDRINUSE' (port occupé), 'EACCES' (port < 1024 sans droits)...
    process.exit(1);
  }
  const { address, port } = server.address();            // { address: '127.0.0.1', port: 38273, family: 'IPv4' }
  console.log(`Serveur sur http://${address}:${port}`);
});

// arrêt propre : cesse d'accepter de nouvelles connexions, termine celles en cours
process.on('SIGTERM', () => server.close(() => process.exit(0)));
```

Pour servir en **HTTPS**, ou pour attacher un serveur WebSocket (Socket.IO) au même port, on crée le serveur soi-même avec `http.createServer(app)` ou `https.createServer(options, app)`, puis on appelle `server.listen`. Les chapitres sur le temps réel et le déploiement s'appuient sur cette écriture.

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

### La forme générale : `app.METHOD(chemin, ...gestionnaires)`

Toutes les méthodes de routage ont la même forme : le nom de la méthode HTTP, écrit en minuscules, suivi d'un chemin et d'une ou plusieurs fonctions.

```text
app.get(  chemin,  gestionnaire1,  gestionnaire2, ...  )
│   │     │        └─ fonctions exécutées dans l'ordre (la dernière envoie la réponse)
│   │     └─ le chemin d'URL à reconnaître : '/books', '/books/:id', un tableau, une RegExp
│   └─ la méthode HTTP : get, post, put, patch, delete, head, options...
└─ l'application (ou un routeur : router.get(...) fonctionne de la même façon)
```

Une route **correspond** à une requête quand **la méthode ET le chemin** sont identiques. Une requête `POST /books` n'active jamais `app.get('/books', ...)`, même si le chemin est le même.

```mermaid
flowchart LR
    R["Requête<br/>POST /books"] --> T1{"app.get('/books')<br/>méthode GET ?"}
    T1 -- "non (POST)" --> T2{"app.post('/books')<br/>méthode POST ?"}
    T2 -- "oui" --> H["Exécute le gestionnaire"]
    T1 -- "oui" --> H
```

**Le gestionnaire** est une fonction à trois paramètres, que l'on nomme presque toujours `req`, `res` et `next` :

| Paramètre | Rôle | Obligatoire dans la signature ? |
|-----------|------|---------------------------------|
| `req` | La requête reçue : méthode, URL, paramètres, en-têtes, corps | Oui (c'est le premier) |
| `res` | La réponse à construire et à envoyer | Oui pour répondre |
| `next` | Passe la main à la fonction suivante, ou à la gestion d'erreur si on lui donne une erreur | Seulement si le gestionnaire ne répond pas lui-même |

Le gestionnaire peut s'écrire avec une fonction fléchée ou une fonction nommée, et peut être `async` (Express 5 transmet automatiquement à la gestion d'erreurs une promesse rejetée). Ce qu'il **retourne** est ignoré : c'est l'appel à `res.send`, `res.json`, `res.end`, etc. qui envoie la réponse. Un gestionnaire qui ne répond pas et n'appelle pas `next` laisse la requête **en attente** jusqu'à l'expiration du délai du client.

```js
// fragment : trois écritures équivalentes d'un même gestionnaire
app.get('/ping', (req, res) => res.send('pong'));            // fonction fléchée

function ping(req, res) { res.send('pong'); }                 // fonction nommée, réutilisable
app.get('/ping', ping);

app.get('/ping', async (req, res) => {                        // fonction asynchrone
  const data = await fetchSomething();
  res.json(data);
});
```

**La valeur retournée par `app.get` et ses sœurs** est l'application elle-même : on peut donc enchaîner les déclarations (`app.get(...).post(...)`). Pour regrouper les méthodes d'un même chemin, utilisez plutôt `app.route` (section dédiée plus bas).

> **Attention.** `app.get` a **deux rôles** selon le nombre d'arguments. Avec **un seul** argument (`app.get('env')`), elle **lit un réglage** de l'application et ne crée aucune route. Avec deux arguments ou plus (`app.get('/env', handler)`), elle déclare une route. Une faute de frappe qui oublie le gestionnaire (`app.get('/books')`) ne déclare donc pas une route vide : elle renvoie simplement la valeur d'un réglage inexistant (`undefined`), sans erreur, et la route n'existe pas.

### Les verbes HTTP et leurs propriétés

Le choix d'une méthode n'est pas décoratif : il indique au client, aux caches, aux proxys et aux navigateurs ce que la requête **fait**. Deux propriétés comptent :

- une méthode **sûre** (*safe*) ne modifie rien côté serveur : on peut la répéter ou la précharger sans danger ;
- une méthode **idempotente** produit le **même état final** qu'on l'envoie une fois ou dix fois (la réponse peut différer, l'état des données non).

| Méthode | Intention | Sûre | Idempotente | Corps de requête | Statuts de succès habituels |
|---------|-----------|------|-------------|------------------|-----------------------------|
| `GET` | **Lire** une ressource ou une liste | Oui | Oui | Non | `200` |
| `POST` | **Créer** une ressource ou déclencher une action | Non | **Non** | Oui | `201` (création), `200` ou `202` (action) |
| `PUT` | **Remplacer entièrement** une ressource | Non | Oui | Oui | `200`, `204` ; `201` si elle est créée |
| `PATCH` | **Modifier partiellement** une ressource | Non | Pas garanti | Oui | `200`, `204` |
| `DELETE` | **Supprimer** une ressource | Non | Oui | Rarement utilisé | `204`, `200` |
| `HEAD` | Lire **seulement les en-têtes** d'un `GET` | Oui | Oui | Non | `200` |
| `OPTIONS` | Demander les méthodes et options **autorisées** | Oui | Oui | Non | `200`, `204` |

L'exemple suivant utilise les cinq méthodes principales sur une même ressource, un tableau de livres en mémoire. Il sert de fil conducteur aux sections suivantes.

```js
// fichier complet : books-api.js
import express from 'express';

const app = express();
app.use(express.json()); // sans cela, req.body vaut undefined (voir « Les middlewares intégrés »)

// « base de données » en mémoire, remise à zéro à chaque redémarrage
let books = [
  { id: 1, title: 'Une si longue lettre', author: 'Mariama Bâ' },
  { id: 2, title: 'Things Fall Apart', author: 'Chinua Achebe' },
];
let nextId = 3;

// GET : lire la liste
app.get('/books', (req, res) => {
  res.json(books);
});

// GET : lire un livre
app.get('/books/:id', (req, res) => {
  const book = books.find((b) => b.id === Number(req.params.id));
  if (!book) return res.status(404).json({ error: 'Livre introuvable' });
  res.json(book);
});

// POST : créer un livre
app.post('/books', (req, res) => {
  const { title, author } = req.body;
  if (!title || !author) return res.status(400).json({ error: 'title et author sont obligatoires' });

  const book = { id: nextId++, title, author };
  books.push(book);
  res.status(201).location(`/books/${book.id}`).json(book);
});

// PUT : remplacer un livre entier
app.put('/books/:id', (req, res) => {
  const index = books.findIndex((b) => b.id === Number(req.params.id));
  if (index === -1) return res.status(404).json({ error: 'Livre introuvable' });

  const { title, author } = req.body;
  if (!title || !author) return res.status(400).json({ error: 'title et author sont obligatoires' });

  books[index] = { id: books[index].id, title, author }; // tout est remplacé, sauf l'identifiant
  res.json(books[index]);
});

// PATCH : modifier seulement certains champs
app.patch('/books/:id', (req, res) => {
  const book = books.find((b) => b.id === Number(req.params.id));
  if (!book) return res.status(404).json({ error: 'Livre introuvable' });

  const { title, author } = req.body;
  if (title !== undefined) book.title = title;
  if (author !== undefined) book.author = author;
  res.json(book);
});

// DELETE : supprimer un livre
app.delete('/books/:id', (req, res) => {
  const before = books.length;
  books = books.filter((b) => b.id !== Number(req.params.id));
  if (books.length === before) return res.status(404).json({ error: 'Livre introuvable' });
  res.status(204).end(); // 204 : succès, sans corps
});

app.listen(3000, () => console.log('http://localhost:3000/books'));
```

### `app.get` : lire des données

**Rôle.** `GET` demande une **représentation** d'une ressource (un document, une liste). C'est la méthode que le navigateur utilise quand on tape une adresse ou qu'on clique sur un lien.

**Caractéristiques.**

- les paramètres de la requête passent dans l'URL : le chemin (`/books/2`, lu avec `req.params`) et la chaîne de requête (`/books?author=Achebe`, lue avec `req.query`) ;
- une requête `GET` n'a **pas de corps** : n'attendez rien dans `req.body` ;
- elle ne doit **jamais modifier de données** : un navigateur, un moteur de recherche ou un proxy peut la rejouer, la précharger ou la mettre en cache sans prévenir. Une suppression déclenchée par `GET /books/2/delete` serait exécutée par un simple robot qui suit les liens ;
- sa réponse peut être mise en cache (en-têtes `Cache-Control`, `ETag`, voir le chapitre sur la performance).

```js
// fragment : filtrer et trier avec la chaîne de requête
app.get('/books', (req, res) => {
  let result = books;

  if (req.query.author) {
    result = result.filter((b) => b.author.toLowerCase().includes(String(req.query.author).toLowerCase()));
  }
  if (req.query.sort === 'title') {
    result = [...result].sort((a, b) => a.title.localeCompare(b.title));
  }
  res.json(result);
});
```

```bash
curl http://localhost:3000/books
curl "http://localhost:3000/books?author=achebe&sort=title"   # guillemets : le & a un sens pour le shell
curl -i http://localhost:3000/books/99                        # 404 : livre inexistant
```

Une collection vide est une réponse **normale** : `GET /books` renvoie `200` avec `[]`, et non `404`. Le `404` s'applique à une ressource **précise** qui n'existe pas (`/books/99`).

### `app.post` : créer une ressource

**Rôle.** `POST` envoie des données au serveur pour qu'il les **traite**. Dans une API REST, c'est la méthode de **création** : le client envoie les données, le serveur choisit l'identifiant et le renvoie.

**Caractéristiques.**

- les données sont dans le **corps** de la requête, lu avec `req.body` (à condition d'avoir installé `express.json()` ou `express.urlencoded()`) ;
- la méthode n'est **pas idempotente** : envoyer deux fois la même requête crée **deux** ressources. C'est pourquoi un navigateur demande une confirmation avant de renvoyer un formulaire `POST` lors d'un rechargement de page ;
- la réponse de succès standard est `201 Created`, accompagnée de l'en-tête `Location` (l'adresse de la ressource créée) et, en général, du corps de la ressource ;
- `POST` sert aussi pour les **actions** qui ne sont pas des créations (`POST /orders/5/cancel`, `POST /auth/login`).

```bash
curl -i -X POST http://localhost:3000/books \
  -H "Content-Type: application/json" \
  -d '{"title":"Americanah","author":"Chimamanda Ngozi Adichie"}'
# HTTP/1.1 201 Created
# Location: /books/3
# {"id":3,"title":"Americanah","author":"Chimamanda Ngozi Adichie"}
```

> **Remarque.** Le `Content-Type: application/json` de la requête est **indispensable** : sans lui, `express.json()` ignore le corps et `req.body` reste `undefined` (section « Pourquoi `req.body` est `undefined` ? »). Les erreurs de saisie du client se traduisent par `400` (requête mal formée) ou `422` (données invalides), jamais par `200`.

### `app.put` : remplacer une ressource

**Rôle.** `PUT` **remplace entièrement** la ressource désignée par l'URL. Le client envoie la représentation **complète** ; les champs absents du corps ne sont pas « conservés », ils sont considérés comme supprimés ou remis à leur valeur par défaut.

**Caractéristiques.**

- l'URL **identifie** la ressource (`/books/2`) : le client la connaît déjà ;
- la méthode est **idempotente** : envoyer dix fois le même `PUT` laisse la ressource dans le même état final qu'avec un seul envoi ;
- réponses usuelles : `200` avec la ressource, ou `204` sans corps ; `404` si la ressource n'existe pas (ou `201` si votre API crée la ressource à l'adresse indiquée) ;
- `PUT` exige un corps **complet** : sans `author`, le code ci-dessus répond `400`.

```bash
curl -X PUT http://localhost:3000/books/2 \
  -H "Content-Type: application/json" \
  -d '{"title":"Le Monde s'\''effondre","author":"Chinua Achebe"}'
```

### `app.patch` : modifier partiellement

**Rôle.** `PATCH` applique une **modification partielle** : le client n'envoie que les champs à changer.

| | `PUT` | `PATCH` |
|--|-------|---------|
| Corps attendu | La ressource **complète** | Seulement les **champs modifiés** |
| Champ absent du corps | Perdu ou remis par défaut | **Inchangé** |
| Idempotence | Garantie | Dépend de l'opération (`{ "title": "X" }` est idempotent, « ajouter 1 au compteur » ne l'est pas) |
| Usage typique | Formulaire d'édition complet | Changer une seule case (marquer comme terminé, renommer) |

Dans le code de `PATCH`, la différence entre un champ **absent** (`undefined`, on ne touche pas) et un champ valant `null` (on efface la valeur) est essentielle : c'est pourquoi le test se fait avec `!== undefined` et non avec un simple `if (title)`, qui ignorerait aussi la chaîne vide ou `0`.

```bash
curl -X PATCH http://localhost:3000/books/2 \
  -H "Content-Type: application/json" \
  -d '{"title":"Things Fall Apart (édition anniversaire)"}'
```

### `app.delete` : supprimer

**Rôle.** `DELETE` supprime la ressource désignée par l'URL.

**Caractéristiques.**

- la méthode est **idempotente** : après la suppression, la ressource n'existe plus, quel que soit le nombre de requêtes envoyées. Il est admis que la **première** réponse soit `204` et les suivantes `404` : l'état final est le même ;
- `204 No Content` (succès sans corps) est la réponse la plus courante ; `200` convient aussi si l'on renvoie la ressource supprimée ;
- un corps de requête `DELETE` n'est pas interdit mais **n'a pas de signification définie** : Express exécute la route sans l'ignorer ni le refuser, et de nombreux clients ou proxys le suppriment. L'identifiant se met dans l'URL ;
- dans une application réelle, vérifiez que l'utilisateur a le **droit** de supprimer cette ressource avant d'agir (section « Le contrôle d'accès à une ressource »).

```bash
curl -i -X DELETE http://localhost:3000/books/1   # HTTP/1.1 204 No Content
curl -i -X DELETE http://localhost:3000/books/1   # HTTP/1.1 404 Not Found
```

### `app.head` et `app.options`

**`HEAD`** fonctionne comme `GET` mais le serveur ne renvoie **que les en-têtes**, sans corps. Un client s'en sert pour vérifier qu'une ressource existe, connaître sa taille (`Content-Length`) ou sa date de modification sans la télécharger. Express **répond automatiquement** aux requêtes `HEAD` avec votre route `GET` (en retirant le corps) : il est rarement nécessaire d'écrire `app.head`. On ne le déclare que pour faire un traitement différent, par exemple éviter une requête de base de données coûteuse.

**`OPTIONS`** demande quelles méthodes une ressource accepte. Express répond **automatiquement** pour toute route existante, avec un `200` et l'en-tête `Allow` :

```bash
curl -i -X OPTIONS http://localhost:3000/books
# HTTP/1.1 200 OK
# Allow: GET, HEAD, POST
```

Cette réponse automatique ne concerne pas les chemins inconnus (ils répondent `404`). Les navigateurs envoient aussi une requête `OPTIONS` de **pré-vérification** (*preflight*) avant certaines requêtes entre origines : elle est gérée par le middleware `cors` (chapitre « CORS : autoriser d'autres origines »). Le cas particulier du statut `405` est traité dans la section « Le cas de HEAD, OPTIONS et du statut 405 ».

### Les autres méthodes HTTP

Express génère une méthode de routage pour **chaque verbe** listé par `http.METHODS` dans votre version de Node (`app.copy`, `app.lock`, `app.purge`, `app.search`, `app.trace`, `app.query`...). Les plus rares servent à des protocoles particuliers (WebDAV pour `propfind`, `mkcol`, `lock`...). Un nom qui contient un tiret s'écrit entre crochets : `app['m-search']`. Pour réagir à une méthode **quelconque**, y compris un verbe inconnu d'Express, on utilise `app.all` (section suivante).

```js
// fragment : afficher les méthodes disponibles dans votre version de Node
import http from 'node:http';
console.log(http.METHODS); // ['ACL', 'BIND', 'CHECKOUT', 'CONNECT', 'COPY', 'DELETE', 'GET', ...]
```

### Choisir la bonne méthode et le bon statut

| Situation | Méthode et chemin | Réponse de succès |
|-----------|-------------------|--------------------|
| Afficher tous les livres | `GET /books` | `200` + tableau |
| Afficher un livre | `GET /books/2` | `200` + objet, ou `404` |
| Ajouter un livre | `POST /books` | `201` + `Location` + objet |
| Remplacer un livre | `PUT /books/2` | `200` ou `204` |
| Changer le titre seulement | `PATCH /books/2` | `200` ou `204` |
| Supprimer un livre | `DELETE /books/2` | `204` |
| Connexion | `POST /auth/login` | `200` + jeton |
| Annuler une commande | `POST /orders/5/cancel` | `200` ou `204` |

Une règle simple : **le chemin désigne un nom** (une ressource : `/books/2`), **la méthode exprime le verbe** (lire, créer, remplacer...). Éviter `/getBook`, `/createBook`, `/deleteBook?id=2` : le verbe est déjà dans la méthode HTTP.

## `app.all` : toutes les méthodes

`app.all` réagit à **toutes** les méthodes pour un chemin. C'est utile pour appliquer un traitement commun.

```js
app.all('/secret', (req, res, next) => {
  console.log(`Accès à /secret avec la méthode ${req.method}`);
  next(); // passe à la route suivante
});
```

### La syntaxe de `app.all`

```text
app.all(chemin, ...gestionnaires)
```

`app.all` se comporte exactement comme `app.get`, `app.post`, etc., mais **sans condition sur la méthode** : elle s'applique à `GET`, `POST`, `PUT`, `DELETE`, `OPTIONS`, et même à une méthode rare comme `PROPFIND`. Seul le **chemin** doit correspondre, et il doit correspondre **en entier**.

| | `app.get(chemin, fn)` | `app.all(chemin, fn)` | `app.use(chemin, fn)` |
|--|------------------------|------------------------|------------------------|
| Méthodes concernées | `GET` (et `HEAD`) | **Toutes** | **Toutes** |
| Correspondance du chemin | Exacte | Exacte | Par **préfixe** : `/api` couvre `/api`, `/api/users`, `/api/users/5` |
| `req.url` dans le gestionnaire | Chemin complet | Chemin complet | Chemin **sans le préfixe** (`/users/5`) ; `req.originalUrl` garde l'original |
| Usage typique | Route de lecture | Traitement commun à une route précise | Middleware global ou montage d'un routeur |

### Quand utiliser `app.all`

Trois usages reviennent régulièrement.

**1. Appliquer un traitement commun à une route précise, quelle que soit la méthode.**

```js
// fragment : journal et contrôle avant toute méthode sur /secret
app.all('/secret', (req, res, next) => {
  console.log(`Accès à /secret avec la méthode ${req.method}`);
  if (!req.get('Authorization')) return res.status(401).json({ error: 'Authentification requise' });
  next(); // continue vers la route suivante qui correspond (get, post...)
});

app.get('/secret', (req, res) => res.send('Contenu secret'));
app.post('/secret', (req, res) => res.send('Secret enregistré'));
```

Le gestionnaire de `app.all` appelle `next()` pour **laisser passer** la requête vers la route suivante qui correspond : sans cet appel, la requête resterait sans réponse.

**2. Répondre `405 Method Not Allowed` aux méthodes non prévues pour un chemin.** Déclarée **après** les routes précises, `app.all` ne reçoit que les méthodes qui n'ont pas trouvé de route :

```js
// fragment : à placer APRÈS app.get('/books') et app.post('/books')
app.all('/books', (req, res) => {
  res.set('Allow', 'GET, POST').status(405).json({ error: `Méthode ${req.method} non autorisée` });
});
```

**3. Une route « attrape-tout » finale pour les URL inconnues (404).** Dans Express 5, le joker `*` seul est interdit : il doit être **nommé** et placé entre accolades pour inclure la racine `/`.

```js
// fragment : à placer tout à la fin des routes
app.all('/{*splat}', (req, res) => {
  res.status(404).json({ error: `Route inconnue : ${req.method} ${req.originalUrl}` });
});
```

> **Attention.** `app.all` n'applique pas de « préfixe » : `app.all('/api/{*splat}', ...)` reconnaît `/api/users` et `/api/users/5`, mais **pas** `/api` lui-même (le joker nommé exige au moins un segment). Pour couvrir aussi `/api`, écrivez `app.all('/api{/*splat}', ...)` ou, plus simplement, utilisez `app.use('/api', ...)`. Comme toute route, `app.all` est testée **dans l'ordre de déclaration** : placée tout en haut avec le chemin `/{*splat}`, elle intercepterait toutes les requêtes avant les autres routes.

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

### Les paramètres de route en détail

**Définition.** Un paramètre de route est un « trou » dans le chemin, écrit `:nom`. Quand une requête correspond, Express **extrait** la partie de l'URL située à cet endroit et la range dans l'objet `req.params`, sous la clé `nom`.

```text
Route déclarée :  /users/:userId/posts/:postId
Requête reçue  :  /users/42/posts/7
                         └┬┘       └┬┘
req.params     :  { userId: '42', postId: '7' }
```

**Règles à connaître.**

| Règle | Détail |
|-------|--------|
| Nom du paramètre | Lettres, chiffres et `_` ; il sert de clé dans `req.params` |
| Étendue | Un paramètre ne couvre qu'**un seul segment** : `/users/:id` ne reconnaît pas `/users/5/posts` |
| Type de la valeur | **Toujours une chaîne**, même pour `42` : convertir avec `Number(...)` puis vérifier avec `Number.isInteger(...)` |
| Décodage | Les caractères encodés sont **décodés** : `/users/Awa%20Diop` donne `'Awa Diop'`, `/users/caf%C3%A9` donne `'café'` |
| Encodage invalide | Une séquence comme `%E0%A4%A` provoque une erreur `400` avant même que votre route ne s'exécute |
| Plusieurs paramètres dans un segment | Possible quand ils sont séparés par un `-` ou un `.` : `/flights/:from-:to` ou `/plantae/:genus.:species` |
| Paramètre optionnel | Entre accolades : `/users{/:id}` ; s'il est absent, la clé **n'existe pas** dans `req.params` |
| Prototype | `req.params` est un objet **sans prototype** : `req.params.hasOwnProperty('id')` n'existe pas, utilisez `Object.hasOwn(req.params, 'id')` ou `'id' in req.params` |

```js
// fichier complet : params-detail.js
import express from 'express';

const app = express();

// deux paramètres séparés par un tiret dans le même segment
app.get('/flights/:from-:to', (req, res) => {
  res.json(req.params); // GET /flights/LAX-SFO -> { "from": "LAX", "to": "SFO" }
});

// un point sépare aussi deux paramètres
app.get('/plantae/:genus.:species', (req, res) => {
  res.json(req.params); // GET /plantae/Prunus.persica -> { "genus": "Prunus", "species": "persica" }
});

// conversion et vérification d'un identifiant
app.get('/users/:id', (req, res) => {
  const id = Number(req.params.id);
  if (!Number.isInteger(id) || id < 1) {
    return res.status(400).json({ error: 'id doit être un entier positif' });
  }
  res.json({ id, type: typeof id }); // GET /users/42 -> { "id": 42, "type": "number" }
});

app.listen(3000, () => console.log('http://localhost:3000/users/42'));
```

### Paramètre de route, chaîne de requête ou corps : lequel choisir ?

Une même information peut parfois voyager par trois chemins. La règle usuelle :

| Emplacement | Lecture | Sert à | Exemple |
|-------------|---------|--------|---------|
| **Chemin** (paramètre de route) | `req.params` | **Identifier** une ressource | `/books/42` |
| **Chaîne de requête** | `req.query` | **Filtrer, trier, paginer** une collection (valeurs facultatives) | `/books?author=Bâ&page=2` |
| **Corps** | `req.body` | **Envoyer des données** à créer ou modifier | `POST /books` avec `{ "title": "..." }` |

Une valeur **obligatoire** qui identifie la ressource va dans le chemin ; un réglage **facultatif** qui modifie la présentation va dans la chaîne de requête ; des données volumineuses ou sensibles vont dans le corps (une URL est journalisée par les serveurs et les proxys, un mot de passe n'y a jamais sa place).

### Le chemin : les formes acceptées

Le premier argument d'une route (`path`) n'est pas obligatoirement une chaîne :

| Forme | Exemple | Reconnaît |
|-------|---------|-----------|
| Chaîne fixe | `'/about'` | `/about` (la casse et le `/` final sont ignorés par défaut) |
| Chaîne avec paramètres | `'/users/:id'` | `/users/42` |
| Tableau de chemins | `['/home', '/accueil']` | L'un ou l'autre |
| Joker nommé | `'/files/*path'` | `/files/a/b.pdf` avec `req.params.path` valant `['a', 'b.pdf']` |
| Segment optionnel | `'/users{/:id}'` | `/users` et `/users/5` |
| Expression régulière | `/^\/order\/(\d+)$/` | `/order/123`, avec `req.params[0]` valant `'123'` |

Les formes d'Express 4 comme `'/users/:id?'` ou `'/files/*'` provoquent une erreur **au démarrage** (« Unexpected ? » ou « Missing parameter name ») : c'est volontaire, et c'est un signal que le code vient d'Express 4 (section « Migrer d'Express 4 vers Express 5 »).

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

### `app.route` en détail

**Définition.** `app.route(chemin)` crée **un seul objet route** pour ce chemin et retourne un objet sur lequel on enchaîne les méthodes HTTP (`.get`, `.post`, `.put`, `.patch`, `.delete`, `.all`...). Le chemin n'est écrit qu'**une fois**.

**Pourquoi s'en servir.** Écrire `app.get('/books/:id', ...)`, puis `app.put('/books/:id', ...)`, puis `app.delete('/books/:id', ...)` répète le chemin trois fois : une faute de frappe dans l'un d'eux crée une route différente sans erreur. Avec `app.route`, le chemin est défini à un endroit.

```js
// fichier complet : books-route.js
import express from 'express';

const app = express();
app.use(express.json());

app.route('/books/:id')
  // .all() s'exécute avant la méthode correspondante : idéal pour charger la ressource une seule fois
  .all((req, res, next) => {
    console.log(`${req.method} sur le livre ${req.params.id}`);
    next();
  })
  .get((req, res) => res.json({ id: req.params.id }))
  .put((req, res) => res.json({ remplace: req.params.id, corps: req.body }))
  .delete((req, res) => res.status(204).end());

app.listen(3000, () => console.log('http://localhost:3000/books/1'));
```

- chaque méthode accepte **plusieurs gestionnaires**, comme `app.get` : `.post(validate, create)` ;
- un `.all(...)` placé **après** les méthodes précises sert de **solution de repli** pour les autres méthodes (par exemple répondre `405`), tandis que placé **avant** il agit comme préambule commun ;
- `router.route('/books/:id')` fonctionne de la même façon sur un routeur (`express.Router`) ;
- `app.route` ne change rien au comportement : c'est un confort d'écriture, équivalent à plusieurs appels `app.get`, `app.put`... avec le même chemin.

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

`req.params` est un objet qui contient les **valeurs des paramètres de route** déclarés avec `:nom` dans le chemin. Chaque clé est le nom du paramètre, chaque valeur est la **chaîne** extraite de l'URL (jamais un nombre).

```js
// fichier complet : req-params.js
import express from 'express';

const app = express();

app.get('/users/:userId/posts/:postId', (req, res) => {
  console.log(req.params);            // { userId: '42', postId: '7' } pour GET /users/42/posts/7
  const { userId, postId } = req.params;
  res.json({ userId: Number(userId), postId: Number(postId) });
});

app.listen(3000, () => console.log('http://localhost:3000/users/42/posts/7'));
```

| À savoir | Explication |
|----------|-------------|
| Existe seulement pour les routes avec paramètres | Pour `/about`, `req.params` vaut `{}` |
| Valeurs décodées | `/users/Awa%20Diop` donne `'Awa Diop'` |
| Joker : tableau | `/files/*path` donne `req.params.path` sous forme de tableau de segments |
| Expression régulière : indices | Pour une `RegExp`, les groupes sont `req.params[0]`, `req.params[1]`... |
| Dans un routeur monté | Les paramètres du **préfixe** ne sont visibles que si le routeur est créé avec `express.Router({ mergeParams: true })` |
| Contenu fiable ? | **Non** : c'est une saisie du client. Vérifiez le format et la plage avant de l'utiliser (section « Valider les données reçues ») |

```js
// fragment : les paramètres du préfixe avec mergeParams
const postsRouter = express.Router({ mergeParams: true }); // sans cette option, req.params.userId serait undefined ici
postsRouter.get('/', (req, res) => res.json({ userId: req.params.userId }));

app.use('/users/:userId/posts', postsRouter);               // GET /users/42/posts -> { "userId": "42" }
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

### Lire un en-tête de requête

Un **en-tête de requête** est une information supplémentaire envoyée par le client (type de contenu, navigateur, jeton d'authentification...). Il existe deux façons de le lire :

| Méthode | Syntaxe | Casse du nom | Remarques |
|---------|---------|--------------|-----------|
| Objet `req.headers` | `req.headers['user-agent']` | Clés **toujours en minuscules** | Propriété de Node : un en-tête absent donne `undefined` |
| Méthode `req.get(nom)` | `req.get('User-Agent')` | **Insensible** à la casse | Fonction d'Express, plus pratique ; alias `req.header(nom)` |

`req.get('Referrer')` et `req.get('Referer')` donnent le même résultat : Express gère l'orthographe historique `Referer` de l'en-tête HTTP.

| En-tête | Contenu | Utilisation courante |
|---------|---------|----------------------|
| `Content-Type` | Format du corps envoyé (`application/json`) | Choix de l'analyseur de corps |
| `Accept` | Formats que le client sait lire | Négociation de contenu (`req.accepts`) |
| `Authorization` | Identifiants, souvent `Bearer <jeton>` | Authentification |
| `User-Agent` | Logiciel du client | Journalisation, statistiques |
| `Host` | Nom de domaine demandé | Sous-domaines, `req.hostname` |
| `Cookie` | Cookies du client | `req.cookies` (avec `cookie-parser`) |
| `X-Forwarded-For`, `X-Forwarded-Proto` | Adresse et protocole **d'origine** derrière un proxy | `req.ip`, `req.protocol` quand `trust proxy` est actif |

```js
// fichier complet : req-headers.js
import express from 'express';

const app = express();

app.get('/whoami', (req, res) => {
  const authorization = req.get('Authorization');          // 'Bearer abc123' ou undefined
  const [scheme, token] = (authorization ?? '').split(' ');

  res.json({
    userAgent: req.get('User-Agent'),
    isBearer: scheme === 'Bearer',
    token: token ?? null,
  });
});

app.listen(3000, () => console.log('curl -H "Authorization: Bearer abc123" http://localhost:3000/whoami'));
```

> **Attention.** Un en-tête est une **saisie du client** comme une autre : `User-Agent`, `Referer` ou `X-Forwarded-For` peuvent être falsifiés par n'importe qui. Ne basez aucune décision de sécurité sur eux, hors des en-têtes ajoutés par **votre propre** proxy de confiance.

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

### Pourquoi `req.url`, `req.originalUrl`, `req.baseUrl` et `req.path` ?

Quand un routeur est monté sur un préfixe, Express **retire** ce préfixe de `req.url` pour que le routeur n'ait pas à le connaître. Quatre propriétés décrivent alors la même requête sous des angles différents.

```js
// fichier complet : req-urls.js
import express from 'express';

const app = express();
const router = express.Router();

router.get('/users/:id', (req, res) => {
  res.json({
    originalUrl: req.originalUrl, // '/api/v1/users/5?x=1'  l'URL complète reçue, jamais modifiée
    baseUrl: req.baseUrl,         // '/api/v1'              le préfixe sur lequel le routeur est monté
    url: req.url,                 // '/users/5?x=1'         l'URL vue par le routeur (préfixe retiré)
    path: req.path,               // '/users/5'             le chemin de req.url, sans chaîne de requête
    route: req.route.path,        // '/users/:id'           le motif de la route qui a correspondu
  });
});

app.use('/api/v1', router);
app.listen(3000, () => console.log('http://localhost:3000/api/v1/users/5?x=1'));
```

| Propriété | Utilisation recommandée |
|-----------|--------------------------|
| `req.originalUrl` | Journaux, redirections vers la page courante : la valeur reste fidèle à la requête |
| `req.baseUrl` | Construire des liens relatifs au routeur |
| `req.path` | Décisions de routage dans un middleware (`if (req.path.startsWith('/public'))`) |
| `req.url` | À éviter en lecture : sa valeur change selon l'endroit où l'on se trouve dans la pile |
| `req.route` | Savoir quelle route a été choisie (disponible dans le gestionnaire de la route, pas dans un middleware global placé avant) |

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

### Syntaxe, valeur retournée et effet

```text
res.status(code)  →  retourne res (pour chaîner), n'envoie rien
```

| Élément | Détail |
|---------|--------|
| Paramètre `code` | Un **entier** compris entre 100 et 999 |
| Valeur retournée | L'objet `res` lui-même, d'où l'enchaînement `res.status(201).json(...)` |
| Effet | Mémorise le code ; la réponse ne part que lors de l'appel à `send`, `json`, `end`, `redirect`... |
| Sans appel à `res.status` | Le code vaut `200` |

Un code invalide **lève une exception** dans Express 5 : `res.status('201')` (chaîne), `res.status(200.5)` (décimal) et `res.status(1000)` provoquent une erreur « Invalid status code ». Convertissez d'abord les valeurs en entier.

```js
// fichier complet : status.js
import express from 'express';

const app = express();

app.get('/ok', (req, res) => res.json({ ok: true }));                  // 200 implicite
app.post('/items', (req, res) => res.status(201).json({ id: 5 }));     // 201 : ressource créée
app.get('/missing', (req, res) => res.status(404).json({ error: 'Introuvable' }));
app.get('/empty', (req, res) => res.status(204).end());                // 204 : succès sans corps

// ERREUR fréquente : le statut est réglé mais rien n'est envoyé, la requête reste en attente
app.get('/oups', (req, res) => {
  res.status(404);
});

app.listen(3000, () => console.log('http://localhost:3000/ok'));
```

> **Attention.** Le code de statut doit **refléter le résultat réel**. Répondre `res.json({ status: 404, error: '...' })` envoie un `200` : les clients HTTP, les caches, les outils de supervision et les navigateurs ne lisent que le code, jamais un champ du corps. Les réponses `204` et `304` n'ont par définition **pas de corps** : `res.status(204).json({ a: 1 })` n'envoie que les en-têtes.

### Les codes de statut les plus utilisés

| Code | Nom | Utilisation dans une API |
|------|-----|--------------------------|
| `200` | OK | Succès avec un corps (lecture, modification) |
| `201` | Created | Ressource créée (avec `Location`) |
| `202` | Accepted | Demande acceptée, traitement différé |
| `204` | No Content | Succès sans corps (suppression, `PUT`) |
| `301`, `302`, `303`, `307`, `308` | Redirections | Voir `res.redirect()` |
| `304` | Not Modified | Le cache du client est à jour (géré par Express avec `ETag`) |
| `400` | Bad Request | Requête mal formée (JSON invalide, paramètre manquant) |
| `401` | Unauthorized | **Non authentifié** : jeton absent ou invalide |
| `403` | Forbidden | Authentifié mais **non autorisé** |
| `404` | Not Found | Ressource ou route inexistante |
| `405` | Method Not Allowed | Méthode non prévue pour ce chemin (avec `Allow`) |
| `409` | Conflict | Conflit avec l'état actuel (doublon, version périmée) |
| `422` | Unprocessable Content | Données bien formées mais invalides (validation) |
| `429` | Too Many Requests | Limitation de débit dépassée |
| `500` | Internal Server Error | Bogue côté serveur |
| `502`, `503`, `504` | Erreurs de passerelle | Service en aval en panne, surchargé ou trop lent |

Retenez les **familles** : `2xx` succès, `3xx` redirection, `4xx` erreur **du client** (il doit corriger sa requête), `5xx` erreur **du serveur** (le client n'y peut rien).

## `res.sendStatus()` : statut + texte standard

```js
res.sendStatus(404); // envoie 404 avec le corps "Not Found"
res.sendStatus(204); // envoie 204 avec le corps "No Content"
```

### Syntaxe et fonctionnement

```text
res.sendStatus(code)  ≈  res.status(code).type('txt').send(texte standard du code)
```

`res.sendStatus` fait **deux choses en une** : elle règle le code de statut **et envoie** la réponse, avec pour corps le texte officiel associé au code (`'Not Found'` pour 404, `'Created'` pour 201...). Pour un code absent de la table standard, le corps est simplement le nombre (`res.sendStatus(599)` envoie `599`). Contrairement à `res.status`, elle **termine** la réponse : on n'écrit rien après.

| | `res.status(404).json({...})` | `res.sendStatus(404)` |
|--|-------------------------------|------------------------|
| Envoie la réponse | Non (il faut `json`, `send`, `end`...) | **Oui** |
| Corps | Celui que vous fournissez | Le texte standard du code, en `text/plain` |
| Usage typique | Réponses d'API avec un message d'erreur détaillé | Réponses minimales : `204`, `401`, `403`, `404` sans détail |

```js
// fragment
app.delete('/items/:id', (req, res) => {
  deleteItem(req.params.id);
  res.sendStatus(204);          // succès : pas de corps (le texte standard n'est pas envoyé avec 204)
});

app.get('/admin', (req, res) => {
  if (!req.user) return res.sendStatus(401);   // corps : "Unauthorized"
  res.send('Zone admin');
});
```

Dans une API qui renvoie des erreurs en JSON, préférez `res.status(401).json({ error: '...' })` pour garder un **format de réponse uniforme** (section « Un format d'erreur standard : Problem Details »).

## `res.end()` : terminer sans corps

```js
res.end();            // termine la réponse
res.status(204).end();
```

### Syntaxe et fonctionnement

```text
res.end([données [, encodage]])
```

`res.end` vient de Node (`http.ServerResponse`) : elle **termine** la réponse et envoie ce qui a été préparé. Elle est le niveau le plus bas : Express n'ajoute rien.

| | `res.end()` | `res.send()` / `res.json()` |
|--|-------------|------------------------------|
| `Content-Type` automatique | **Non** | Oui (`text/html`, `application/json`, `application/octet-stream`) |
| `ETag` (validation du cache) | **Non** | Calculé automatiquement |
| Conversion d'un objet en JSON | Non (il faut une chaîne ou un `Buffer`) | Oui pour `res.json` |
| Usage | Réponse **sans corps** (`204`, `HEAD`), fin d'un flux commencé avec `res.write` | Cas général |

```js
// fragment
app.get('/health', (req, res) => res.status(204).end());        // aucun corps

app.get('/stream', (req, res) => {
  res.write('début\n');                                          // envoi en continu
  res.end('fin\n');                                              // dernière donnée + fin de la réponse
});
```

Une réponse **doit** être terminée : sinon la connexion reste ouverte. `res.send`, `res.json`, `res.sendFile` et `res.redirect` appellent `res.end` pour vous ; seul `res.write` laisse la réponse ouverte.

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

### Les méthodes d'en-têtes, une par une

Un **en-tête de réponse** est une ligne `Nom: valeur` envoyée **avant** le corps. Les noms sont insensibles à la casse. Tous les en-têtes doivent être réglés **avant** l'envoi du corps : après `res.send`, toute tentative lève l'erreur `ERR_HTTP_HEADERS_SENT`.

| Méthode | Syntaxe | Effet |
|---------|---------|-------|
| `res.set(nom, valeur)` | `res.set('X-Mode', 'demo')` | Règle un en-tête (remplace une valeur existante) |
| `res.set(objet)` | `res.set({ 'X-A': '1', 'X-B': '2' })` | Règle plusieurs en-têtes d'un coup |
| `res.header(...)` | Identique à `res.set` | Alias |
| `res.append(nom, valeur)` | `res.append('X-List', 'b')` | **Ajoute** une valeur sans écraser ; deux appels donnent `X-List: a, b` |
| `res.get(nom)` | `res.get('Content-Type')` | Lit un en-tête déjà réglé sur la réponse (`undefined` s'il est absent) |
| `res.type(type)` | `res.type('json')`, `res.type('.png')` | Règle `Content-Type` à partir d'une extension ou d'un type MIME complet |
| `res.location(url)` | `res.location('/books/7')` | Règle `Location` (utilisé avec `201` ou une redirection) |
| `res.vary(nom)` | `res.vary('Accept-Encoding')` | Ajoute un nom à `Vary` : le cache doit distinguer les réponses selon cet en-tête |
| `res.links(objet)` | `res.links({ next: '...?page=2' })` | Construit l'en-tête `Link` (pagination) |

```js
// fichier complet : headers.js
import express from 'express';

const app = express();

app.get('/demo', (req, res) => {
  res.set({ 'X-Mode': 'demo', 'Cache-Control': 'no-store' });
  res.append('X-List', 'a');
  res.append('X-List', 'b');                       // X-List: a, b
  res.set('Content-Type', 'text/plain');           // Express ajoute « ; charset=utf-8 »
  res.send('Bonjour');
});

app.get('/items', (req, res) => {
  res.links({
    next: 'http://localhost:3000/items?page=2',
    last: 'http://localhost:3000/items?page=5',
  });
  // Link: <http://localhost:3000/items?page=2>; rel="next", <http://localhost:3000/items?page=5>; rel="last"
  res.json([]);
});

app.listen(3000, () => console.log('curl -i http://localhost:3000/demo'));
```

**`res.type` et `Content-Type`.** `res.type('json')` donne `application/json`, `res.type('html')` donne `text/html`, `res.type('.png')` donne `image/png`. `res.send` et `res.json` règlent déjà le type selon ce que vous envoyez : n'appelez `res.type` que pour un type particulier (CSV, SVG, XML...).

**`res.set` contre `res.setHeader`.** `res.setHeader(nom, valeur)` est la méthode de Node : elle fonctionne, mais ne traite ni objets ni tableaux comme `res.set`, et n'ajoute pas le `charset` pour `Content-Type`. Dans Express, utilisez `res.set`.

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

### Fonctionnement de `res.format`

`res.format(objet)` lit l'en-tête **`Accept`** de la requête (le client indique les formats qu'il sait lire), choisit dans l'objet **le meilleur format disponible**, règle `Content-Type` et exécute la fonction associée.

- les clés sont des types MIME complets (`'application/json'`) ou des extensions abrégées (`json`, `html`, `text`) ;
- la clé spéciale `default` est utilisée quand **aucun** format ne convient ;
- sans `default`, une requête dont l'`Accept` ne correspond à rien reçoit automatiquement une erreur **`406 Not Acceptable`** ;
- le choix tient compte des priorités (`q=`) envoyées par le client, comme `req.accepts` (section « Négociation de contenu : `req.accepts()` et `req.is()` »).

```bash
curl -H "Accept: application/json" http://localhost:3000/greeting   # {"message":"Bonjour"}
curl -H "Accept: text/plain"       http://localhost:3000/greeting   # Bonjour
curl -H "Accept: image/png"        http://localhost:3000/greeting   # 406 : format non acceptable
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

### Les options de `res.cookie`

```text
res.cookie(nom, valeur [, options])
```

| Option | Type | Rôle |
|--------|------|------|
| `maxAge` | nombre (millisecondes) | Durée de vie ; Express écrit à la fois `Max-Age` (en secondes) et `Expires` |
| `expires` | `Date` | Date d'expiration absolue (sans `maxAge`, le cookie disparaît à la fermeture du navigateur) |
| `httpOnly` | booléen | Interdit la lecture par JavaScript (`document.cookie`) : protège des vols par XSS |
| `secure` | booléen | N'envoie le cookie qu'en HTTPS |
| `sameSite` | `'strict'`, `'lax'`, `'none'` | Limite l'envoi du cookie lors de requêtes venant d'un autre site (protection CSRF) ; `'none'` exige `secure: true` |
| `domain` | chaîne | Domaine concerné (par défaut, le domaine courant seulement) |
| `path` | chaîne | Chemins pour lesquels le navigateur renvoie le cookie (`/` par défaut) |
| `signed` | booléen | Signe la valeur (demande `cookie-parser` configuré avec un secret) |

- une valeur **objet** est sérialisée en JSON avec le préfixe `j:` (`res.cookie('panier', { n: 1 })`) ;
- `res.clearCookie(nom, options)` ne fait qu'envoyer un cookie **expiré** : le navigateur ne le supprime que si `path` et `domain` sont identiques à ceux de sa création. En Express 5, les options `maxAge` et `expires` passées à `clearCookie` sont ignorées ;
- la lecture se fait avec `req.cookies` (middleware `cookie-parser`).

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

### Les formes d'appel de `app.use`

`app.use` accepte des arguments de natures différentes :

```js
// fragment : toutes les formes de app.use
app.use(fn);                          // 1. un middleware, pour toutes les requêtes
app.use(fn1, fn2, fn3);               // 2. plusieurs middlewares à la suite
app.use([fn1, fn2]);                  // 3. un tableau de middlewares
app.use('/admin', fn);                // 4. avec un préfixe de chemin
app.use(['/admin', '/staff'], fn);    // 5. avec plusieurs préfixes
app.use('/api', apiRouter);           // 6. un routeur (express.Router) : une mini-application
app.use('/sub', subApp);              // 7. une autre application Express montée comme sous-application
app.use((err, req, res, next) => {}); // 8. quatre paramètres : middleware de gestion d'erreur (section dédiée)
```

Chaque appel ajoute une **couche** à la pile d'Express. Les couches sont parcourues **dans l'ordre exact de déclaration**, une requête à la fois. Deux règles de comportement :

- un middleware monté avec `app.use` s'applique à **toutes les méthodes** HTTP ;
- Express distingue un middleware ordinaire d'un middleware d'erreur **uniquement par le nombre de paramètres** de la fonction : exactement quatre (`err, req, res, next`). Retirer le paramètre `next` d'un middleware d'erreur (même inutilisé) le transforme en middleware ordinaire qui ne sera jamais appelé pour une erreur.

### `next()` : les trois façons de l'appeler

`next` est la fonction qui fait avancer la requête dans la pile. Son effet dépend de l'argument :

| Appel | Effet |
|-------|-------|
| `next()` | Passe au **middleware ou à la route suivante** qui correspond |
| `next(erreur)` | Saute tous les middlewares ordinaires et va au **premier middleware d'erreur** (les routes restantes sont ignorées) |
| `next('route')` | Abandonne les gestionnaires restants de **cette route** et passe à la **route suivante** qui correspond (section « `next('route')` et `next('router')` ») |

Ce qu'il faut se rappeler :

- **un middleware doit toujours faire exactement l'une de ces trois choses** : envoyer une réponse, appeler `next()` ou `next(erreur)`. S'il ne fait rien, la requête reste **suspendue** jusqu'à l'expiration du délai du client ;
- appeler `next()` **ne termine pas** la fonction : le code situé après continue de s'exécuter. Écrivez `return next()` pour sortir tout de suite, sinon la suite du code peut envoyer une seconde réponse ;
- appeler `next()` **après** avoir déjà répondu provoque l'erreur « Cannot set headers after they are sent » dès qu'un middleware suivant tente de répondre à son tour ;
- `next(erreur)` accepte n'importe quelle valeur, mais utilisez un objet `Error` (ou `AppError`) : le gestionnaire d'erreur y lit `message`, `status` et `stack`.

```js
// fichier complet : next-demo.js
import express from 'express';

const app = express();

app.use((req, res, next) => {
  console.log('1. journal');
  next();                              // continue
});

app.use((req, res, next) => {
  if (req.query.stop === '1') {
    return res.status(403).send('Refusé'); // répond : la suite n'est PAS exécutée (return évite d'appeler next)
  }
  if (req.query.boom === '1') {
    return next(new Error('Panne simulée')); // erreur : saute vers le middleware d'erreur
  }
  next();
});

app.get('/', (req, res) => res.send('3. route finale'));

app.use((err, req, res, next) => {     // 4 paramètres : gestion d'erreur
  res.status(500).send(`Erreur : ${err.message}`);
});

app.listen(3000, () => console.log('http://localhost:3000/?stop=1  puis  ?boom=1'));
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

## Le contexte de requête avec `AsyncLocalStorage`

Un identifiant de requête, l'utilisateur connecté ou l'heure de début servent dans tout le code : services, dépôts, journaux. Les transmettre en paramètre de chaque fonction alourdit les signatures, et un service ne doit pas dépendre de `req` (section « Le rôle de chaque couche »). Node.js propose `AsyncLocalStorage` (module `node:async_hooks`) : un espace de stockage **attaché à la chaîne d'appels asynchrones** d'une requête. Tout code exécuté pendant le traitement de cette requête, même après des `await`, y retrouve les mêmes données, sans les avoir reçues en argument.

```js
// fichier : src/utils/request-context.js
import { AsyncLocalStorage } from 'node:async_hooks';
import { randomUUID } from 'node:crypto';

const storage = new AsyncLocalStorage();

// middleware : ouvre un contexte pour toute la suite du traitement de la requête
export function requestContext(req, res, next) {
  const requestId = req.get('X-Request-Id') ?? randomUUID();
  res.set('X-Request-Id', requestId);
  storage.run({ requestId }, next); // next() est appelé À L'INTÉRIEUR de run
}

// lecture depuis n'importe quel module
export function getContext() {
  return storage.getStore() ?? {}; // vide hors requête (script, tâche planifiée)
}

export function setContextValue(key, value) {
  const store = storage.getStore();
  if (store) store[key] = value;
}
```

```js
// fichier : src/utils/logger.js
import { getContext } from './request-context.js';

export function log(message) {
  const { requestId = '-' } = getContext();
  console.log(`[${requestId}] ${message}`);
}
```

```js
// fragment : mise en place
app.use(requestContext);                    // tout en haut, avant les autres middlewares

// dans authenticate, après la vérification du jeton :
setContextValue('userId', req.user.id);

// dans un service, sans aucun paramètre supplémentaire :
export async function createTask(userId, data) {
  log(`création d'une tâche pour l'utilisateur ${userId}`); // [a1b2-...] création d'une tâche...
  // ...
}
```

Points de vigilance :

- le contexte n'existe que si `next` est appelé **dans** `storage.run(...)` : si un middleware appelle `next()` en dehors, la suite perd le contexte ;
- le stockage appartient à **un seul processus** : il ne traverse ni les files de messages ni les `Worker` ;
- n'y rangez que de petites valeurs d'identification (identifiants, dates), pas des objets volumineux ni des données sensibles ;
- c'est un mécanisme **implicite** : à utiliser pour les préoccupations transversales (journaux, traçage), pas pour passer les données métier d'une fonction à l'autre, qui restent des paramètres explicites.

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

## Centraliser la traduction des erreurs

Jusqu'ici, chaque source d'erreur a été traitée séparément : `AppError`, JSON invalide, erreurs de validation, contraintes de la base. Une application complète les rencontre toutes. Plutôt que de répéter des `try/catch` dans les routes, on **traduit** chaque famille d'erreurs en réponse HTTP à **un seul endroit**, le middleware d'erreur.

```mermaid
flowchart LR
    A["Erreur levée<br/>ou transmise à next(err)"] --> B{"Type de l'erreur"}
    B -- "AppError" --> C["Statut et message de l'erreur"]
    B -- "ZodError" --> D["422 + liste des champs"]
    B -- "Prisma P2002" --> E["409 : valeur déjà existante"]
    B -- "Prisma P2025" --> F["404 : ressource introuvable"]
    B -- "Erreur du parseur JSON" --> G["400 ou 413"]
    B -- "Autre" --> H["500 générique + journal"]
```

```js
// fichier : src/middlewares/error-handler.js
import { z } from 'zod';
import { Prisma } from '../generated/prisma/client.ts';
import { AppError } from '../utils/app-error.js';

// retourne { status, message, details } pour n'importe quelle erreur
function translate(err) {
  if (err instanceof AppError) {
    return { status: err.status, message: err.message, details: err.details };
  }

  if (err instanceof z.ZodError) {
    return {
      status: 422,
      message: 'Validation échouée',
      details: err.issues.map((issue) => ({ field: issue.path.join('.'), message: issue.message })),
    };
  }

  if (err instanceof Prisma.PrismaClientKnownRequestError) {
    switch (err.code) {
      case 'P2002': return { status: 409, message: 'Cette valeur existe déjà' };               // contrainte UNIQUE
      case 'P2025': return { status: 404, message: 'Ressource introuvable' };                  // update/delete/OrThrow sans résultat
      case 'P2003': return { status: 409, message: 'Opération impossible : ressource liée' };  // clé étrangère
      default: break;
    }
  }

  if (err?.type === 'entity.parse.failed') return { status: 400, message: 'JSON invalide' };
  if (err?.type === 'entity.too.large') return { status: 413, message: 'Corps de requête trop volumineux' };

  // erreurs HTTP des bibliothèques (ex. 415 du parseur) : on garde leur statut s'il est valide
  const status = Number.isInteger(err?.status) && err.status >= 400 && err.status < 600 ? err.status : 500;
  return { status, message: status >= 500 ? 'Erreur interne du serveur' : err.message };
}

export function notFound(req, res, next) {
  next(new AppError(`Route introuvable : ${req.method} ${req.originalUrl}`, 404));
}

export function errorHandler(err, req, res, next) {
  if (res.headersSent) return next(err); // la réponse est commencée : on délègue

  const { status, message, details } = translate(err);

  if (status >= 500) console.error(err); // trace complète pour les bogues, jamais envoyée au client

  res.status(status).json({ error: message, details });
}
```

Quelques remarques sur ce gestionnaire :

- l'ordre des tests va du plus spécifique au plus général, et le **dernier cas** garantit qu'une erreur inconnue donne toujours un `500` générique ;
- `instanceof` est préférable à une comparaison sur `err.name` : il fonctionne même si un message d'erreur est modifié ;
- le contenu de `err.meta` (par exemple le nom du champ fautif d'une violation d'unicité) **dépend du pilote** de base de données : ne le renvoyez pas tel quel au client, et ne construisez pas de logique critique dessus sans l'avoir vérifié avec votre configuration ;
- un message **générique** pour `P2002` évite de révéler qu'une adresse e-mail existe ; pour l'inscription, une réponse « 409 : e-mail déjà utilisé » est un compromis assumé, alors que pour la réinitialisation de mot de passe on répond toujours la même chose (section « Réinitialiser un mot de passe »).

Un test d'intégration doit couvrir chaque famille d'erreurs : une entrée invalide renvoie 422, un doublon 409, une ressource absente 404, un bogue 500 **sans fuite** du message interne (section « Tester une application Express »).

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

## Zod en profondeur

Les exemples précédents utilisent quelques briques de Zod. Cette section présente le reste de ce qu'il faut connaître pour décrire des entrées réelles (Zod 4).

### Les types et formats usuels

| Schéma | Valide | Remarques |
|--------|--------|-----------|
| `z.string()` | Une chaîne | Contrôles : `.min(n)`, `.max(n)`, `.length(n)`, `.regex(re)`, `.startsWith(s)`, `.includes(s)` |
| `z.email()`, `z.url()`, `z.uuid()` | Une chaîne au format donné | Écriture de Zod 4 ; `z.string().email()` existe encore mais est dépréciée |
| `z.iso.datetime()`, `z.iso.date()` | Date-heure ou date ISO 8601 | `"2026-12-10T08:30:00Z"`, `"2026-12-10"` |
| `z.number()` | Un nombre | `.int()`, `.positive()`, `.min(n)`, `.max(n)`, `.multipleOf(n)` ; rejette `NaN` |
| `z.boolean()` | `true` ou `false` | Pour une chaîne `"true"`, utilisez `z.stringbool()` |
| `z.enum(['USER', 'ADMIN'])` | Une valeur de la liste | Accepte aussi un objet de constantes |
| `z.literal('v1')` | Exactement cette valeur | Sert aux unions discriminées |
| `z.array(schéma)` | Un tableau | `.min(1)`, `.max(50)`, `.nonempty()` |
| `z.object({...})` | Un objet | Supprime les clés inconnues par défaut |
| `z.record(z.string(), z.number())` | Un objet dont toutes les valeurs ont le même type | Dictionnaires |
| `z.coerce.date()` | Une date construite avec `new Date(valeur)` | Pratique pour les paramètres d'URL |

### Absent, `null` ou valeur par défaut

JSON distingue trois situations qu'un schéma doit décrire explicitement :

| Modificateur | Accepte | Exemple de champ |
|--------------|---------|------------------|
| (aucun) | La valeur seulement | `title` d'une tâche |
| `.optional()` | La valeur ou **l'absence** (`undefined`) | `description` facultative |
| `.nullable()` | La valeur ou `null` | `dueDate` : `null` signifie « pas d'échéance » |
| `.nullish()` | La valeur, `null` ou l'absence | |
| `.default(valeur)` | Remplace l'absence par la valeur | `done` vaut `false` si absent |

Cette distinction compte pour `PATCH` : un champ **absent** signifie « ne pas modifier », alors que `null` signifie « effacer la valeur ».

### Transformer et normaliser les valeurs

`.transform()` applique une fonction après la validation, et `.pipe()` enchaîne deux schémas. Les contrôles s'exécutent **dans l'ordre d'écriture** : normalisez *avant* de vérifier un format.

```js
// fragment
import { z } from 'zod';

// MAUVAIS : le format est vérifié sur la valeur brute, " Awa@Example.com " est refusé
const emailKo = z.email().trim().toLowerCase();

// BON : on nettoie d'abord, puis on vérifie le format du résultat
const email = z.string().trim().toLowerCase().pipe(z.email());

email.parse('  Awa@Example.com '); // 'awa@example.com'
```

```js
// fragment : transformer une chaîne en liste, une date en objet Date
const tags = z.string().transform((value) => value.split(',').map((tag) => tag.trim()).filter(Boolean));
tags.parse('node, express ,,api'); // ['node', 'express', 'api']
```

### Règles qui portent sur plusieurs champs

`.refine()` ajoute une règle personnalisée à un schéma, et `.superRefine()` permet d'émettre **plusieurs** erreurs, chacune avec son propre chemin.

```js
// fragment
const registerSchema = z
  .object({
    email: z.string().trim().toLowerCase().pipe(z.email()),
    password: z.string().min(8, 'Au moins 8 caractères').max(72, 'Au plus 72 caractères'),
    confirmPassword: z.string(),
  })
  .refine((data) => data.password === data.confirmPassword, {
    error: 'Les mots de passe sont différents',
    path: ['confirmPassword'], // l'erreur est rattachée à ce champ
  });

const periodSchema = z
  .object({ from: z.coerce.date(), to: z.coerce.date() })
  .superRefine((value, ctx) => {
    if (value.from > value.to) {
      ctx.addIssue({ code: 'custom', path: ['to'], message: 'La date de fin précède la date de début' });
    }
  });
```

> **Remarque.** La limite de 72 octets pour le mot de passe correspond à la contrainte de bcrypt (section « Hacher les mots de passe »). Un contrôle d'unicité de l'e-mail (« existe-t-il déjà ? ») ne se met **pas** dans un schéma : il demanderait une requête à la base, et deux requêtes simultanées passeraient toutes les deux. C'est la contrainte `UNIQUE` de la base qui garantit l'unicité (section « Les erreurs de Prisma »).

### Dériver des schémas : un schéma de base, plusieurs variantes

Écrire trois fois les mêmes champs (création, modification, réponse) est source d'incohérences. Zod permet de dériver :

| Méthode | Effet |
|---------|-------|
| `.pick({ a: true })` | Garde seulement certains champs |
| `.omit({ a: true })` | Retire des champs |
| `.partial()` | Rend tous les champs facultatifs |
| `.extend({ ... })` | Ajoute ou remplace des champs |
| `z.strictObject({...})` | Refuse les clés inconnues avec une erreur (au lieu de les supprimer) |

```js
// fichier : src/modules/tasks/tasks.schema.js (première version, avec un piège)
import { z } from 'zod';

const taskBase = z.object({
  title: z.string().trim().min(1, 'Titre obligatoire').max(120),
  description: z.string().trim().max(2000).nullable().default(null),
  dueDate: z.coerce.date().nullable().default(null),
});

export const createTaskSchema = z.strictObject(taskBase.shape);

// PATCH : tous les champs deviennent facultatifs, mais il en faut au moins un
export const updateTaskSchema = z
  .strictObject(taskBase.partial().shape)
  .extend({ done: z.boolean().optional() })
  .refine((data) => Object.keys(data).length > 0, { error: 'Aucun champ à modifier' });

```

> **Attention.** `taskBase.partial()` **conserve** les valeurs `.default()`. Avec ce premier schéma, un `PATCH` qui envoie seulement `{ "title": "x" }` produit `{ title: 'x', description: null, dueDate: null }` : il **efface** la description et l'échéance existantes. Pire, `updateTaskSchema.parse({})` réussit, car les valeurs par défaut remplissent l'objet et la règle « au moins un champ » ne se déclenche jamais. Un schéma de modification ne doit donc contenir **aucune** valeur par défaut.

On corrige en définissant les champs sans valeur par défaut, puis en ajoutant les défauts uniquement dans le schéma de création :

```js
// fichier : src/modules/tasks/tasks.schema.js (version corrigée)
const taskFields = {
  title: z.string().trim().min(1, 'Titre obligatoire').max(120),
  description: z.string().trim().max(2000).nullable(),
  dueDate: z.coerce.date().nullable(),
};

export const createTaskSchema = z.strictObject({
  ...taskFields,
  description: taskFields.description.default(null),
  dueDate: taskFields.dueDate.default(null),
});

export const updateTaskSchema = z
  .strictObject({ ...taskFields, done: z.boolean() })
  .partial()
  .refine((data) => Object.keys(data).length > 0, { error: 'Aucun champ à modifier' });
```

Les schémas des paramètres d'URL et de la chaîne de requête complètent le fichier :

```js
// fichier : src/modules/tasks/tasks.schema.js (suite)
export const taskIdParamsSchema = z.object({ id: z.coerce.number().int().positive() });

export const listTasksQuerySchema = z.object({
  page: z.coerce.number().int().min(1).default(1),
  limit: z.coerce.number().int().min(1).max(100).default(20),
  done: z.stringbool().optional(),
  search: z.string().trim().min(1).max(100).optional(),
});
```

Le résultat se vérifie facilement : `updateTaskSchema.parse({ title: 'x' })` renvoie `{ title: 'x' }`, `updateTaskSchema.parse({ description: null })` renvoie `{ description: null }` (effacement voulu), et `updateTaskSchema.parse({})` échoue.

### Unions et variantes

Quand la forme d'un objet dépend d'un champ (le « type »), `z.discriminatedUnion` choisit le bon schéma d'après la valeur de ce champ, et produit des erreurs précises.

```js
// fragment
const notificationSchema = z.discriminatedUnion('channel', [
  z.object({ channel: z.literal('email'), to: z.email() }),
  z.object({ channel: z.literal('sms'), phone: z.string().regex(/^\+\d{8,15}$/) }),
]);

notificationSchema.parse({ channel: 'sms', phone: '+261321234567' }); // valide
```

### Personnaliser et exploiter les erreurs

Chaque règle accepte un message, ou une **fonction** qui le calcule. Quand la validation échoue, `error.issues` liste les problèmes (`path`, `code`, `message`). Zod 4 fournit trois formats de présentation :

```js
// fragment
const schema = z.object({
  name: z.string({ error: (issue) => (issue.input === undefined ? 'Champ obligatoire' : 'Doit être du texte') }),
  age: z.number().min(18, { error: 'Majorité requise' }),
});

const result = schema.safeParse({ age: 12 });
if (!result.success) {
  console.log(result.error.issues);              // liste brute : [{ path: ['name'], code, message }, ...]
  console.log(z.flattenError(result.error));     // { formErrors: [], fieldErrors: { name: [...], age: [...] } }
  console.log(z.treeifyError(result.error));     // arbre imbriqué, adapté aux objets profonds
  console.log(z.prettifyError(result.error));    // texte lisible, adapté aux journaux
}
```

> **Version.** Zod 3 utilisait l'option `message` ; Zod 4 préfère `error`. L'ancienne écriture reste acceptée mais est dépréciée. Lorsque vous suivez un tutoriel, vérifiez la version de Zod avant de recopier `z.string().email()`, `z.nativeEnum()` ou `error.format()`.

### Les types déduits des schémas

En TypeScript, `z.infer<typeof schéma>` produit le type de la donnée **validée**, `z.input<>` celui de la donnée **avant** transformation, et `z.output<>` celui après. Un seul schéma décrit alors la validation à l'exécution et le type à la compilation (section « Déduire les types depuis un schéma Zod »). En JavaScript, ces types n'existent pas, mais le schéma reste la documentation exacte de ce que la route accepte.

### Un middleware de validation pour `params`, `query` et `body`

Le middleware du projet complet valide **une** source à la fois. Quand une route a besoin des trois (par exemple `PATCH /tasks/:id?notify=true` avec un corps), on peut valider ensemble et renvoyer **toutes** les erreurs en une seule réponse :

```js
// fichier : src/middlewares/validate-request.js
import { AppError } from '../utils/app-error.js';

const PARTS = ['params', 'query', 'body'];

export function validateRequest(schemas) {
  return (req, res, next) => {
    const validated = {};
    const details = [];

    for (const part of PARTS) {
      if (!schemas[part]) continue;
      const result = schemas[part].safeParse(req[part]);
      if (result.success) {
        validated[part] = result.data;
      } else {
        for (const issue of result.error.issues) {
          details.push({ field: [part, ...issue.path].join('.'), message: issue.message });
        }
      }
    }

    if (details.length > 0) throw new AppError('Validation échouée', 422, details);

    // req.query est en lecture seule dans Express 5 : le résultat est rangé dans req.validated
    req.validated = validated;
    next();
  };
}
```

```js
// fragment : utilisation
router.patch(
  '/:id',
  validateRequest({ params: taskIdParamsSchema, body: updateTaskSchema }),
  async (req, res) => {
    const { id } = req.validated.params; // un nombre, déjà converti
    const changes = req.validated.body;  // uniquement les champs autorisés
    res.json({ data: await tasksService.update(req.user.id, id, changes) });
  }
);
```

Cette combinaison (schéma qui supprime ou refuse les clés inconnues, plus `req.validated` qui remplace `req.body` dans la suite du code) est la défense naturelle contre l'**affectation de masse** : un client qui ajoute `"role": "ADMIN"` dans le corps n'atteint jamais la base.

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

### Qu'est-ce qu'une variable d'environnement ?

Une **variable d'environnement** est un couple *nom = valeur* attaché à un **processus** par le système d'exploitation. Quand un programme en lance un autre, le processus enfant **hérite** d'une copie de ces variables : c'est ce qui permet de configurer une application sans toucher à son code. Node.js les expose dans l'objet `process.env`.

```bash
# Linux et macOS : la variable n'existe que pour cette commande
PORT=4000 node src/server.js

# Linux et macOS : la variable existe pour toute la session du terminal
export PORT=4000
```

```powershell
# PowerShell (Windows)
$env:PORT = "4000"
node src/server.js
```

Trois propriétés expliquent la plupart des erreurs de configuration :

- **toute valeur est une chaîne de caractères** : `process.env.PORT` vaut `"4000"`, jamais le nombre `4000` ;
- une variable **absente** vaut `undefined`, une variable **vide** (`PORT=`) vaut `""` : ce sont deux cas différents ;
- `process.env` est une copie au démarrage du processus : modifier le fichier `.env` pendant que le serveur tourne n'a aucun effet tant qu'il n'est pas relancé.

```js
// fichier complet : env-types.js
console.log(typeof process.env.PORT);  // 'string' (ou 'undefined' si la variable est absente)

process.env.DEBUG = true;              // Node convertit la valeur en chaîne
console.log(process.env.DEBUG);        // 'true' (une chaîne, pas un booléen)
console.log(typeof process.env.DEBUG); // 'string'
```

### La syntaxe d'un fichier `.env`

Un fichier `.env` est un simple fichier texte qui liste des variables. Il n'a pas de norme officielle : chaque outil (Node, `dotenv`, Docker Compose) lit un sous-ensemble commun, avec de petites différences.

```text
# Un commentaire occupe toute la ligne
NODE_ENV=development
PORT=4000
APP_NAME="Mon API"
GREETING='Bonjour $USER'
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
EMPTY_VALUE=
PRIVATE_NOTE="première ligne
seconde ligne"
```

| Règle | Détail |
|-------|--------|
| Forme de base | `NOM=valeur`, une variable par ligne ; privilégiez des noms en `MAJUSCULES_AVEC_TIRETS_BAS` |
| Commentaires | Une ligne qui commence par `#` ; un commentaire de fin de ligne (` # ...`) est accepté après une valeur non quotée |
| Guillemets | `"..."` et `'...'` délimitent la valeur ; utilisez-les dès que la valeur contient des espaces ou un `#` |
| Valeur sur plusieurs lignes | Autorisée entre guillemets doubles (utile pour une clé PEM, voir plus loin) |
| Préfixe `export` | Accepté (`export PORT=4000`), pour que le même fichier puisse être chargé par un shell |
| Substitution `$AUTRE` | **Non interprétée** par Node ni par `dotenv` : `$USER` reste le texte `$USER` (le paquet `dotenv-expand` ajoute cette fonction) |

> **Attention.** Il n'existe pas de types dans un fichier `.env` : `DEBUG=false` produit la chaîne `"false"`, qui est **vraie** quand on la teste avec `if (process.env.DEBUG)`. La section « Typage et conversion des valeurs » ci-dessous règle ce piège.

### Charger un fichier `.env` : les méthodes disponibles

Node.js ne lit aucun fichier `.env` tout seul. Il faut demander explicitement son chargement, avant que le code ne lise `process.env`.

| Méthode | Syntaxe | Remarques |
|---------|---------|-----------|
| Option de la ligne de commande | `node --env-file=.env src/server.js` | Aucune dépendance. Une erreur est signalée si le fichier n'existe pas |
| Fichier facultatif | `node --env-file-if-exists=.env.local src/server.js` | Ignore silencieusement un fichier absent (disponible à partir de Node 20.18 et 22.9) |
| Plusieurs fichiers | `node --env-file=.env --env-file=.env.local src/server.js` | Les fichiers sont lus dans l'ordre : **le dernier l'emporte** en cas de doublon |
| Depuis le code | `process.loadEnvFile('.env')` | Charge le fichier dans `process.env` (Node 20.12 et plus) ; sans argument, lit `./.env` ; lève une erreur `ENOENT` si le fichier est absent |
| Lecture sans effet de bord | `util.parseEnv(texte)` | Transforme le contenu d'un fichier en objet **sans** modifier `process.env` (utile pour les tests) |
| Bibliothèque `dotenv` | `import 'dotenv/config'` | Compatible avec toutes les versions de Node ; options `path`, `override`, `quiet` |

```js
// fichier complet : charger-env.js
import { readFileSync } from 'node:fs';
import { parseEnv } from 'node:util';

// 1. Lecture seule : aucune variable n'est ajoutée à process.env
const lues = parseEnv(readFileSync('.env', 'utf8'));
console.log(lues.PORT); // '4000'

// 2. Chargement réel dans process.env
try {
  process.loadEnvFile('.env.local');
} catch (error) {
  if (error.code !== 'ENOENT') throw error; // un fichier absent n'est pas une erreur ici
}
```

```js
// fragment : dotenv avec options
import dotenv from 'dotenv';

dotenv.config({
  path: ['.env.local', '.env'], // plusieurs fichiers possibles
  override: false,              // false (défaut) : une variable déjà définie n'est pas écrasée
  quiet: true,                  // supprime les messages d'information de dotenv
});
```

**Priorité entre les sources.** Quand une même variable est définie à plusieurs endroits, la valeur **déjà présente dans l'environnement du processus** (définie par le shell, Docker ou l'hébergeur) gagne sur celle d'un fichier `.env` : `PORT=9999 node --env-file=.env src/server.js` démarre sur le port 9999 même si le fichier contient `PORT=4000`. Avec `dotenv`, l'option `override: true` inverse ce comportement. Cette règle est précieuse : en production, la plateforme impose ses valeurs sans qu'un éventuel fichier oublié ne les remplace.

> **Important.** Avec les modules ES, les `import` sont exécutés **avant** le reste du fichier. Si un module importé lit `process.env` en haut de son code (par exemple `config.js`), le fichier `.env` doit déjà être chargé : utilisez `--env-file` (chargement avant tout code) ou placez `import 'dotenv/config'` en **première** ligne d'import. Charger `.env` après coup dans le fichier principal arrive trop tard.

### Typage et conversion des valeurs

Comme toute valeur est une chaîne, la conversion se fait **explicitement**, en un seul endroit, au démarrage. Les pièges classiques :

| Écriture | Résultat | Problème |
|----------|----------|----------|
| `Number(process.env.PORT)` avec `PORT` absent | `NaN` | `NaN` est silencieux : le serveur écoute sur un port invalide |
| `Number('')` | `0` | Une variable vide devient `0` |
| `Boolean('false')` ou `if ('false')` | `true` | Toute chaîne non vide est « vraie » |
| `process.env.ORIGINS.split(',')` avec la variable absente | `TypeError` | Erreur tardive, à la première requête |

Zod (déjà utilisé plus haut) sait décrire ces conversions. Voici une configuration plus complète que la variante précédente : booléens, listes, durées, URL, et règles qui dépendent de l'environnement.

```js
// fichier : src/config/env.js
import { z } from 'zod';

// "a, b ,c" -> ['a', 'b', 'c'] ; chaîne vide -> []
const csv = z
  .string()
  .default('')
  .transform((value) => value.split(',').map((item) => item.trim()).filter(Boolean));

const envSchema = z
  .object({
    NODE_ENV: z.enum(['development', 'test', 'production']).default('development'),
    PORT: z.coerce.number().int().min(1).max(65535).default(3000),
    PUBLIC_URL: z.url().default('http://localhost:3000'), // adresse publique, utilisée dans les liens des e-mails

    DATABASE_URL: z.url(),
    CORS_ORIGINS: csv,
    TRUST_PROXY: z.coerce.number().int().min(0).default(0),
    LOG_QUERIES: z.stringbool().default(false), // 'true', 'false', '1', '0', 'yes', 'no', 'on', 'off'

    JWT_ACCESS_SECRET: z.string().min(32, 'Au moins 32 caractères'),
    JWT_ACCESS_TTL: z.string().regex(/^\d+[smhd]$/, 'Format attendu : 15m, 1h, 7d'),
    REFRESH_TTL_DAYS: z.coerce.number().int().min(1).max(90).default(7),
    BCRYPT_COST: z.coerce.number().int().min(10).max(15).default(12),
  })
  .superRefine((env, ctx) => {
    // règles propres à la production
    if (env.NODE_ENV === 'production' && env.CORS_ORIGINS.length === 0) {
      ctx.addIssue({ code: 'custom', path: ['CORS_ORIGINS'], message: 'Obligatoire en production' });
    }
  });

const parsed = envSchema.safeParse(process.env);

if (!parsed.success) {
  console.error('Configuration invalide :');
  for (const issue of parsed.error.issues) {
    console.error(`  - ${issue.path.join('.')} : ${issue.message}`);
  }
  process.exit(1); // on n'affiche jamais les valeurs, seulement les noms des variables en cause
}

export const env = parsed.data;
```

```js
// fichier : src/config/index.js
import { env } from './env.js';

// la configuration de l'application : regroupée, nommée, en camelCase
export const config = Object.freeze({
  env: env.NODE_ENV,
  isProduction: env.NODE_ENV === 'production',
  port: env.PORT,
  publicUrl: env.PUBLIC_URL,
  databaseUrl: env.DATABASE_URL,
  corsOrigins: env.CORS_ORIGINS,
  trustProxy: env.TRUST_PROXY,
  bcryptCost: env.BCRYPT_COST,
  jwt: Object.freeze({
    accessSecret: env.JWT_ACCESS_SECRET,
    accessTtl: env.JWT_ACCESS_TTL,
    refreshTtlMs: env.REFRESH_TTL_DAYS * 24 * 3600 * 1000,
  }),
});
```

> **Remarque.** `z.coerce.boolean()` n'est **pas** adapté aux variables d'environnement : il applique `Boolean(valeur)`, donc `"false"` donne `true`. Utilisez `z.stringbool()` (Zod 4), qui comprend `"true"`, `"false"`, `"1"`, `"0"`, `"yes"`, `"no"`, `"on"` et `"off"`.

Deux règles d'architecture rendent cette approche efficace :

- **un seul module lit `process.env`** (ici `env.js`). Le reste du code importe `config`. On peut le faire respecter avec la règle ESLint `n/no-process-env` ;
- l'application **refuse de démarrer** avec une configuration invalide (échec rapide, ou *fail fast*), plutôt que de planter à la première requête qui utilise la variable manquante. Le message d'erreur cite le **nom** de la variable, jamais sa valeur.

### Classer ses réglages : secret, configuration, constante

Toutes les valeurs d'une application n'ont pas le même statut. Les classer évite de mettre dans `.env` ce qui n'a rien à y faire, ou de laisser dans le code ce qui doit en sortir.

| Catégorie | Exemples | Où la placer |
|-----------|----------|--------------|
| **Secret** (donne un accès ou permet de forger) | `JWT_ACCESS_SECRET`, mot de passe de la base, clé d'API | Variables d'environnement fournies par le gestionnaire de secrets ; jamais dans Git |
| **Configuration** (varie selon l'environnement, sans danger) | `PORT`, `CORS_ORIGINS`, `LOG_LEVEL`, `NODE_ENV` | Variables d'environnement |
| **Constante** (identique partout) | Nom du cookie de rafraîchissement, taille maximale d'une page, `issuer` du JWT | Dans le code, sous forme de constante nommée |

> **Version.** `NODE_ENV` ne doit prendre que les valeurs `development`, `test` ou `production`. Express et de nombreuses bibliothèques testent seulement `production` : une valeur comme `staging` est traitée comme du développement (messages d'erreur détaillés, absence de cache des vues). Pour distinguer une préproduction, ajoutez une variable dédiée (`APP_ENV=staging`) et laissez `NODE_ENV=production`.

### Protéger les secrets

- **Générez des secrets aléatoires**, pas des phrases : `node -p "require('node:crypto').randomBytes(48).toString('base64url')"` produit une valeur de 64 caractères.
- **Un secret par usage et par environnement** : la clé qui signe les jetons d'accès, celle qui signe les cookies et le mot de passe de la base sont trois secrets distincts, différents en développement, en préproduction et en production.
- **`.env` hors de Git** : ajoutez-le à `.gitignore` *avant* le premier commit. Vérifiez avec `git ls-files .env` (aucune ligne ne doit apparaître).
- **Un secret publié est un secret compromis** : le supprimer du dépôt ne suffit pas, il reste dans l'historique. Il faut le **révoquer et le remplacer**. Des outils comme `gitleaks` détectent les secrets avant le commit.
- **Ne journalisez jamais** `process.env` ni l'objet `config` complet, et ne les renvoyez dans aucune route de diagnostic (section « Masquer les données sensibles »).
- **Docker** : n'incluez pas `.env` dans l'image (`.dockerignore`) et ne passez pas un secret en `ARG` de construction, car il reste lisible dans l'historique de l'image. Fournissez-le à l'exécution (`docker run --env-file`, secrets de la plateforme).
- **Rotation sans coupure** : pour changer la clé de signature des jetons sans déconnecter tout le monde, acceptez temporairement **deux** clés à la vérification (l'ancienne et la nouvelle) tout en signant avec la nouvelle. Les clés asymétriques avec identifiant `kid` (section « Choisir l'algorithme de signature ») rendent cette rotation naturelle.

### Un fichier par situation

En plus de `.env` et `.env.example` (section précédente), une organisation courante :

| Fichier | Rôle | Dans Git ? |
|---------|------|-----------|
| `.env.example` | Liste de toutes les variables avec des valeurs factices | Oui |
| `.env` | Valeurs de développement de la machine | Non |
| `.env.local` | Surcharges personnelles qui ne concernent qu'un poste | Non |
| `.env.test` | Valeurs des tests (base dédiée, secrets factices) | Oui s'il ne contient aucun secret réel |

```json
{
  "scripts": {
    "dev": "node --watch --env-file=.env --env-file-if-exists=.env.local src/server.js",
    "test": "node --env-file=.env.test --test"
  }
}
```

Le fichier `.env.local`, cité en dernier, **surcharge** `.env`. Ce nom est une convention de la communauté, pas une règle de Node : c'est l'ordre des options `--env-file` qui compte.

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

### Anatomie détaillée d'un JWT

Un JWT (*JSON Web Token*) signé est, au sens de la norme, un **JWS** (*JSON Web Signature*) compact : trois segments encodés en **base64url** (l'alphabet de base64 adapté aux URL : `-` et `_` à la place de `+` et `/`, sans `=` final) et séparés par des points.

```mermaid
flowchart LR
    H["En-tête (JSON)<br/>alg, typ, kid"] --> E1["base64url"]
    P["Contenu (JSON)<br/>sub, exp, role..."] --> E2["base64url"]
    E1 --> S["Signature = HMAC ou signature de<br/>en-tête.contenu avec la clé"]
    E2 --> S
    E1 --> T["en-tête.contenu.signature"]
    E2 --> T
    S --> T
```

Puisque l'en-tête et le contenu sont seulement **encodés**, n'importe qui peut les lire. Le code suivant le démontre :

```js
// fichier complet : jwt-anatomie.js
import jwt from 'jsonwebtoken';

const secret = 'un-secret-de-demonstration-assez-long-0123456789';

const token = jwt.sign({ role: 'user' }, secret, {
  subject: '42',
  issuer: 'tasks-api',
  audience: 'tasks-web',
  expiresIn: '15m',
  jwtid: 'a1b2c3',
});

const [header, payload, signature] = token.split('.');

console.log(JSON.parse(Buffer.from(header, 'base64url').toString()));
// { alg: 'HS256', typ: 'JWT' }
console.log(JSON.parse(Buffer.from(payload, 'base64url').toString()));
// { role: 'user', iat: 1796900609, exp: 1796901509, aud: 'tasks-web', iss: 'tasks-api', sub: '42', jti: 'a1b2c3' }
console.log(signature.length); // la signature n'est pas du JSON : c'est du binaire encodé
```

**L'en-tête** décrit comment le jeton est signé : `alg` (algorithme), `typ` (toujours `JWT`) et, facultatif, `kid` (identifiant de la clé utilisée).

**Le contenu** (*payload*) porte des **revendications** (*claims*). Sept noms sont normalisés et abrégés pour garder le jeton court :

| Claim | Nom | Signification | Remarque |
|-------|-----|---------------|----------|
| `iss` | *issuer* | Qui a émis le jeton | À vérifier si plusieurs services émettent des jetons |
| `sub` | *subject* | Pour qui : l'identifiant de l'utilisateur | Doit être une **chaîne** (`'42'`, pas `42`) ; convertir à la lecture |
| `aud` | *audience* | Qui doit accepter le jeton | Empêche d'utiliser le jeton d'une API sur une autre |
| `exp` | *expiration* | Date limite de validité | Contrôlée automatiquement par `jwt.verify` |
| `nbf` | *not before* | Date avant laquelle le jeton est refusé | Rarement utile |
| `iat` | *issued at* | Date d'émission | Ajoutée par `jwt.sign` |
| `jti` | *JWT ID* | Identifiant unique du jeton | Permet de révoquer un jeton précis (voir plus bas) |

Les dates sont des **secondes** depuis le 1er janvier 1970 (et non des millisecondes comme `Date.now()`). Tout autre nom (`role`, `plan`...) est une revendication **privée** : gardez-les peu nombreuses, car le jeton accompagne **chaque** requête.

> **Attention.** `jwt.decode(token)` lit le contenu **sans vérifier la signature** : n'importe qui peut fabriquer un jeton dont `decode` renverra ce qu'il veut. Réservez `decode` à l'affichage ou au débogage, et n'autorisez jamais une action sur sa base. Seul `jwt.verify` prouve que le jeton a été émis par votre serveur et qu'il n'a pas expiré.

Un JWT signé n'est **pas chiffré**. Il existe un format chiffré, le **JWE**, mais il est rare : le choix habituel est de ne rien mettre de confidentiel dans le jeton.

### Choisir l'algorithme de signature

| Algorithme | Famille | Clé | Usage typique |
|------------|---------|-----|---------------|
| `HS256` | Symétrique (HMAC-SHA-256) | **Un seul secret** partagé : il signe *et* il vérifie | Une application, un seul service qui émet et vérifie |
| `RS256` | Asymétrique (RSA) | **Clé privée** pour signer, **clé publique** pour vérifier | Plusieurs services qui vérifient sans pouvoir émettre |
| `ES256` | Asymétrique (ECDSA, courbe P-256) | Idem, avec des clés et des signatures plus courtes | Même usage que RS256, jetons plus compacts |

Avec `HS256`, toute application qui peut **vérifier** un jeton peut aussi en **fabriquer** : le secret doit donc rester dans un seul service. Avec un algorithme asymétrique, on distribue seulement la clé publique ; une fuite chez un service qui vérifie ne permet pas de forger des jetons.

```js
// fichier complet : generer-cles.js
import { generateKeyPairSync } from 'node:crypto';
import { writeFileSync } from 'node:fs';

const { privateKey, publicKey } = generateKeyPairSync('ec', { namedCurve: 'P-256' });

writeFileSync('jwt-private.pem', privateKey.export({ type: 'pkcs8', format: 'pem' }), { mode: 0o600 });
writeFileSync('jwt-public.pem', publicKey.export({ type: 'spki', format: 'pem' }));
console.log('Clés générées');
```

```js
// fichier : src/auth/tokens.js (variante ES256)
import { readFileSync } from 'node:fs';
import jwt from 'jsonwebtoken';

// une clé PEM tient sur plusieurs lignes : on la lit depuis un fichier dont le chemin est configuré
const privateKey = readFileSync(process.env.JWT_PRIVATE_KEY_PATH);
const publicKey = readFileSync(process.env.JWT_PUBLIC_KEY_PATH);

export function signAccessToken(user) {
  return jwt.sign({ role: user.role }, privateKey, {
    algorithm: 'ES256',
    keyid: 'k-2026-01',          // identifiant de la clé, placé dans l'en-tête (kid)
    subject: String(user.id),
    expiresIn: '15m',
  });
}

export function verifyAccessToken(token) {
  return jwt.verify(token, publicKey, { algorithms: ['ES256'] });
}
```

**Rotation de clés.** On publie les clés publiques sous forme d'un **JWKS** (*JSON Web Key Set*, un document JSON listant les clés avec leur `kid`). Le vérificateur lit le `kid` de l'en-tête, choisit la clé correspondante, et peut donc accepter deux clés pendant la transition. Pour implémenter cela proprement (récupération, mise en cache, rotation), la bibliothèque `jose` est une alternative moderne à `jsonwebtoken`.

> **Sécurité.** Toujours fixer la liste `algorithms` à la vérification. Sans elle, un attaquant peut modifier l'en-tête du jeton pour choisir l'algorithme qui l'arrange (`none`, ou `HS256` en utilisant votre **clé publique** comme secret HMAC : c'est l'attaque par confusion d'algorithme). Pour `RS256` et `ES256`, vérifiez avec `algorithms: ['RS256']` ou `['ES256']` seulement.

### Les options de `jwt.sign()` et `jwt.verify()`

Options de `jwt.sign(contenu, clé, options)` :

| Option | Rôle | Remarque |
|--------|------|----------|
| `algorithm` | Algorithme de signature | `HS256` par défaut avec un secret |
| `expiresIn` | Durée de validité | Un **nombre** est en **secondes** ; une chaîne doit porter une unité (`'15m'`, `'2h'`, `'7d'`). La chaîne `'120'` signifie 120 **millisecondes** |
| `notBefore` | Délai avant que le jeton ne devienne valide | Même format que `expiresIn` |
| `subject`, `issuer`, `audience` | Écrivent `sub`, `iss`, `aud` | Plus lisible que de les mettre dans le contenu |
| `jwtid` | Écrit `jti` | Identifiant unique, utile pour la révocation |
| `keyid` | Écrit `kid` dans l'en-tête | Pour la rotation des clés |
| `noTimestamp` | Ne pas écrire `iat` | Rarement souhaitable |

Options de `jwt.verify(jeton, clé, options)` :

| Option | Rôle | Remarque |
|--------|------|----------|
| `algorithms` | Liste blanche des algorithmes acceptés | **Toujours la renseigner** |
| `issuer`, `audience`, `subject` | Valeurs attendues | Le jeton est refusé si elles diffèrent |
| `clockTolerance` | Marge d'erreur d'horloge, en secondes | Utile si plusieurs serveurs ont des horloges légèrement décalées |
| `maxAge` | Âge maximal depuis `iat` | Plus strict que `exp` |
| `complete` | Renvoie `{ header, payload, signature }` | Pour lire le `kid` avant de choisir la clé |
| `ignoreExpiration` | Ignore `exp` | **Ne jamais l'activer** hors d'un outil de diagnostic |

Les erreurs levées par `jwt.verify` sont des instances de classes que l'on peut distinguer :

| Classe | Cause | Message typique |
|--------|-------|-----------------|
| `TokenExpiredError` | `exp` dépassé (propriété `expiredAt`) | `jwt expired` |
| `NotBeforeError` | `nbf` pas encore atteint | `jwt not active` |
| `JsonWebTokenError` | Tous les autres cas : signature fausse, jeton mal formé, algorithme ou `aud` refusé | `invalid signature`, `jwt malformed`, `invalid algorithm`... |

`TokenExpiredError` et `NotBeforeError` héritent de `JsonWebTokenError` : il faut donc tester la classe **la plus précise en premier**.

### Isoler la logique JWT dans un module

L'exemple d'authentification vu plus haut écrit `jwt.sign` et `jwt.verify` directement dans les routes. Dès que le projet grandit, on regroupe la signature et la vérification dans **un seul module** : changer d'algorithme, de durée ou de clé ne touche alors qu'un fichier, et les erreurs sont traduites une seule fois.

```js
// fichier : src/auth/tokens.js
import jwt from 'jsonwebtoken';
import { config } from '../config/index.js';
import { AppError } from '../utils/app-error.js';

const ISSUER = 'tasks-api';
const AUDIENCE = 'tasks-web';

export function signAccessToken(user) {
  return jwt.sign({ role: user.role }, config.jwt.accessSecret, {
    algorithm: 'HS256',
    subject: String(user.id),
    issuer: ISSUER,
    audience: AUDIENCE,
    expiresIn: config.jwt.accessTtl,
  });
}

export function verifyAccessToken(token) {
  try {
    const payload = jwt.verify(token, config.jwt.accessSecret, {
      algorithms: ['HS256'],
      issuer: ISSUER,
      audience: AUDIENCE,
    });
    return { id: Number(payload.sub), role: payload.role };
  } catch (error) {
    if (error instanceof jwt.TokenExpiredError) {
      throw new AppError('Jeton expiré', 401, { code: 'TOKEN_EXPIRED' });
    }
    throw new AppError('Jeton invalide', 401, { code: 'TOKEN_INVALID' });
  }
}
```

```js
// fichier : src/middlewares/authenticate.js
import { verifyAccessToken } from '../auth/tokens.js';
import { AppError } from '../utils/app-error.js';

export function authenticate(req, res, next) {
  const [scheme, token] = (req.get('Authorization') ?? '').split(' ');
  if (scheme !== 'Bearer' || !token) {
    throw new AppError('Jeton manquant', 401, { code: 'TOKEN_MISSING' });
  }
  req.user = verifyAccessToken(token); // { id, role }
  next();
}
```

Le middleware peut lever l'erreur directement avec `throw` : Express la transmet au gestionnaire d'erreurs. Le champ `details.code` de la réponse distingue `TOKEN_EXPIRED` (le client doit demander un nouveau jeton avec le jeton de rafraîchissement) de `TOKEN_INVALID` (il doit se reconnecter). Un message générique évite de révéler pourquoi un jeton est refusé.

### Ce que le jeton affirme et ce que la base sait

Le rôle placé dans un jeton d'accès reste vrai **jusqu'à son expiration**, même si l'administrateur retire ce rôle, désactive le compte ou supprime l'utilisateur entre-temps. Deux stratégies :

| Stratégie | Principe | Compromis |
|-----------|----------|-----------|
| Faire confiance au jeton | Aucune requête à la base par appel | Une révocation met jusqu'à `expiresIn` minutes à s'appliquer |
| Revérifier dans la base | Charger l'utilisateur à chaque requête, ou pour les actions sensibles (suppression, paiement, changement de mot de passe) | Plus coûteux, mais exact |

Le choix courant : jeton d'accès court (5 à 15 minutes), confiance au jeton pour les lectures, et revérification en base pour les opérations sensibles.

### Lire le jeton d'accès dans un cookie

Une application web qui n'a pas besoin de jeton lisible par JavaScript peut placer **aussi** le jeton d'accès dans un cookie `httpOnly`. Le middleware accepte alors les deux sources :

```js
// fragment : extraction du jeton (en-tête Authorization ou cookie, cookie-parser requis)
function extractToken(req) {
  const [scheme, token] = (req.get('Authorization') ?? '').split(' ');
  if (scheme === 'Bearer' && token) return token;
  return req.cookies?.access_token ?? null;
}
```

Dès que l'authentification passe par un cookie, le navigateur l'envoie automatiquement : les protections contre le CSRF de la section « CSRF : comprendre et se protéger » deviennent **obligatoires**, alors qu'elles ne le sont pas pour un jeton transmis dans l'en-tête `Authorization`.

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

### Le cycle de vie complet des deux jetons

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API Express
    participant D as Base de données
    C->>A: POST /api/auth/login (email, mot de passe)
    A->>D: Enregistre le jeton de rafraîchissement (haché)
    A-->>C: Jeton d'accès (corps JSON) + cookie refresh_token (httpOnly)
    C->>A: GET /api/tasks avec Authorization: Bearer
    A-->>C: 200
    Note over C,A: 15 minutes plus tard, le jeton d'accès expire
    C->>A: GET /api/tasks (jeton expiré)
    A-->>C: 401 TOKEN_EXPIRED
    C->>A: POST /api/auth/refresh (cookie envoyé automatiquement)
    A->>D: Marque l'ancien jeton comme utilisé, crée le suivant
    A-->>C: Nouveau jeton d'accès + nouveau cookie refresh_token
    C->>A: GET /api/tasks avec le nouveau jeton
    A-->>C: 200
    C->>A: POST /api/auth/logout
    A->>D: Révoque la famille de jetons
    A-->>C: 204 + cookie supprimé
```

Les deux jetons ont des rôles complémentaires :

| | Jeton d'accès | Jeton de rafraîchissement |
|--|---------------|---------------------------|
| Format | JWT signé, lisible par le client | Chaîne aléatoire **opaque** (aucun contenu) |
| Durée de vie | Courte (5 à 15 minutes) | Longue (jours ou semaines) |
| Vérification | Calcul de la signature, **sans base de données** | Recherche en **base de données** (empreinte) |
| Envoyé à | Toutes les routes de l'API | Seulement `/auth/refresh` et `/auth/logout` |
| Stockage côté client | Mémoire de l'application | Cookie `httpOnly` |
| Révocable | Non (il expire seul) | Oui (on le supprime ou le marque révoqué en base) |

Le jeton de rafraîchissement n'a pas besoin d'être un JWT : une valeur aléatoire de 48 octets, stockée **hachée** en base, suffit et ne contient aucune information exploitable si elle fuit.

### Où transporter chaque jeton

| Choix | Avantages | Limites |
|-------|-----------|---------|
| Jeton d'accès dans la mémoire de l'application, rafraîchissement en cookie `httpOnly` | Aucun jeton lisible par un script volé (XSS) à long terme ; le cookie ne part que vers `/auth` | Le jeton d'accès est perdu au rechargement de la page : on en redemande un par `/auth/refresh` au démarrage de l'application |
| Les deux dans des cookies `httpOnly` | Aucun code de gestion côté client | Les protections CSRF deviennent nécessaires pour toutes les routes |
| Les deux dans le corps de la réponse (application mobile) | Simple pour un client non navigateur | Le client doit les ranger dans un stockage sécurisé du système (trousseau, Keystore) |

Quand le front-end et l'API sont sur des **origines différentes**, le cookie de rafraîchissement n'est envoyé que si le client demande les informations d'identification et que le serveur les autorise :

```js
// fragment : API (le paquet cors est décrit dans la chapitre « CORS : autoriser d'autres origines »)
app.use(cors({ origin: ['https://app.example.com'], credentials: true }));
```

```js
// fragment : navigateur
await fetch('https://api.example.com/api/auth/refresh', {
  method: 'POST',
  credentials: 'include', // envoie et accepte les cookies d'un autre site
});
```

Avec des origines sur des **sites** différents (domaines distincts), le cookie doit être déclaré `sameSite: 'none'` et `secure: true`, et les navigateurs bloquent de plus en plus les cookies tiers. La solution robuste est de servir le front-end et l'API sous le même site (par exemple `app.example.com` et `api.example.com`) ou derrière un même reverse proxy.

### Les familles de jetons et la détection de réutilisation

Avec la rotation, chaque jeton de rafraîchissement ne sert **qu'une fois**. Si un jeton déjà utilisé est présenté de nouveau, soit le client a un défaut, soit **quelqu'un a copié le jeton**. Pour réagir, on regroupe tous les jetons issus d'une même connexion dans une **famille** (un identifiant commun) et on enregistre l'état de chacun.

```mermaid
flowchart TD
    A["Jeton présenté"] --> B{"Existe en base<br/>et non expiré ?"}
    B -- non --> X1["401 : jeton invalide"]
    B -- oui --> C{"Déjà utilisé<br/>ou révoqué ?"}
    C -- non --> D["Marquer comme utilisé<br/>créer le jeton suivant<br/>de la même famille"]
    C -- oui --> E{"Utilisé il y a moins<br/>de quelques secondes ?"}
    E -- oui --> X2["401, sans autre action<br/>(appels simultanés légitimes)"]
    E -- non --> F["Réutilisation suspecte :<br/>révoquer toute la famille"]
    F --> X3["401 : reconnexion obligatoire"]
```

| État du jeton présenté | Décision |
|------------------------|----------|
| Inconnu ou expiré | Refuser (401) |
| Valide et jamais utilisé | Accepter, le marquer « utilisé », émettre le suivant dans la même famille |
| Utilisé il y a longtemps | **Réutilisation** : révoquer toute la famille, refuser |
| Utilisé il y a quelques secondes | Refuser sans révoquer (probable double requête légitime) |
| Déjà révoqué | Refuser |

L'implémentation complète avec une base de données (modèle Prisma, transaction, test de concurrence) est présentée dans la section « Authentification persistée avec Prisma ».

### Plusieurs onglets et appels simultanés

Deux requêtes peuvent expirer en même temps, ou deux onglets du navigateur peuvent demander un rafraîchissement au même instant avec le même cookie. Sans précaution, la deuxième requête présente un jeton que la première vient de « consommer » et déclenche la détection de réutilisation : l'utilisateur est déconnecté sans raison. Deux protections complémentaires :

- **côté serveur** : réclamer le jeton de façon **atomique** (une seule requête `UPDATE ... WHERE used_at IS NULL` réussit) et tolérer une courte **période de grâce** pendant laquelle un jeton tout juste utilisé est simplement refusé ;
- **côté client** : ne lancer qu'**un seul** rafraîchissement à la fois et faire attendre les autres requêtes sur le même résultat.

```js
// fichier : client/api.js (code exécuté dans le navigateur)
let accessToken = null;
let refreshing = null; // promesse partagée par toutes les requêtes en attente

async function refreshAccessToken() {
  refreshing ??= fetch('/api/auth/refresh', { method: 'POST', credentials: 'include' })
    .then(async (response) => {
      if (!response.ok) throw new Error('Session expirée');
      accessToken = (await response.json()).accessToken;
    })
    .finally(() => {
      refreshing = null;
    });
  return refreshing;
}

export async function api(path, options = {}) {
  const send = () =>
    fetch(`/api${path}`, {
      ...options,
      credentials: 'include',
      headers: { ...options.headers, ...(accessToken && { Authorization: `Bearer ${accessToken}` }) },
    });

  let response = await send();
  if (response.status === 401) {
    try {
      await refreshAccessToken(); // une seule requête de rafraîchissement, même si dix appels ont échoué
    } catch {
      return response;           // le rafraîchissement a échoué : l'application redirige vers la connexion
    }
    response = await send();     // on rejoue la requête une seule fois
  }
  return response;
}
```

### Déconnexion et révocation

Se déconnecter ne consiste pas à « supprimer le jeton côté client » : un jeton copié resterait utilisable. La déconnexion doit **détruire l'état côté serveur**.

| Action | Ce qu'il faut faire |
|--------|---------------------|
| Déconnexion d'un appareil | Révoquer la **famille** du jeton de rafraîchissement présenté, puis effacer le cookie |
| Déconnexion de tous les appareils | Révoquer tous les jetons de rafraîchissement de l'utilisateur |
| Changement ou réinitialisation du mot de passe | Révoquer tous les jetons de rafraîchissement : un attaquant qui avait volé une session perd son accès |
| Suspension d'un compte | Révoquer les jetons de rafraîchissement ; le jeton d'accès en cours expirera seul (≤ 15 minutes) |

Pour effacer un cookie, `res.clearCookie` doit recevoir les **mêmes attributs** (`path`, `domain`, `sameSite`...) que `res.cookie` : sinon le navigateur considère qu'il s'agit d'un autre cookie et ne supprime rien. Dans Express 5, `clearCookie` ignore les options `maxAge` et `expires` : il suffit de réutiliser les autres options.

Un jeton d'accès déjà émis reste valide jusqu'à son expiration. Si cette durée est inacceptable (par exemple pour un compte compromis), trois méthodes existent, de la plus simple à la plus coûteuse :

| Méthode | Principe | Coût |
|---------|----------|------|
| Durée très courte | Diminuer `expiresIn` (5 minutes) | Plus de rafraîchissements |
| Liste de refus (*denylist*) | Enregistrer le `jti` des jetons révoqués dans Redis, avec une expiration égale à la durée de vie restante du jeton ; `authenticate` la consulte | Une lecture Redis par requête |
| Numéro de version | Colonne `tokenVersion` sur l'utilisateur, copiée dans le jeton ; on la compare à la base | Une lecture en base par requête |

Les deux dernières méthodes réintroduisent un accès au stockage à chaque requête : elles retirent une partie de l'intérêt « sans état » du JWT. À réserver aux applications qui exigent une révocation immédiate.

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

La structure de la base évolue avec l'application. Une **migration** est un fichier versionné qui décrit une modification (créer une table, ajouter une colonne) et que l'on applique de façon ordonnée sur chaque environnement. Utilisez l'outil de votre bibliothèque (`node-pg-migrate`, migrations de Knex, Prisma Migrate, détaillé dans le chapitre « Prisma ORM »), commitez les fichiers et ne modifiez jamais à la main la base de production. Évitez les options de synchronisation automatique du schéma (`synchronize` dans certains ORM) hors développement : elles peuvent supprimer des données.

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

# Concevoir une base de données relationnelle

Avant d'utiliser un ORM, il faut comprendre ce qu'il manipule : une base de données **relationnelle**. Les notions de ce chapitre (tables, clés, relations, index, transactions) sont indépendantes d'Express et de Prisma ; elles expliquent chaque ligne du schéma Prisma présenté ensuite.

## Le modèle relationnel

Une base relationnelle (PostgreSQL, MySQL, SQLite, SQL Server) range les données dans des **tables**. Une table décrit **un type de chose** (utilisateurs, tâches) :

- une **colonne** est un attribut (`email`), avec un **type** fixe (texte, entier, date...) ;
- une **ligne** (ou enregistrement) est une occurrence (un utilisateur précis) ;
- le **schéma** est l'ensemble des tables et de leurs colonnes. Il est **fixé à l'avance** et la base le fait respecter, ce qui la distingue d'une base de documents comme MongoDB où chaque document peut avoir sa propre forme.

| id | email | role | created_at |
|----|-------|------|------------|
| 1 | awa@example.com | USER | 2026-12-01 09:00 |
| 2 | koffi@example.com | ADMIN | 2026-12-02 14:30 |

Le langage **SQL** interroge et modifie ces tables. Prisma le génère à votre place, mais le lire reste indispensable pour comprendre les performances et les erreurs :

```sql
-- créer une table
CREATE TABLE users (
  id         SERIAL PRIMARY KEY,
  email      TEXT NOT NULL UNIQUE,
  role       TEXT NOT NULL DEFAULT 'USER',
  created_at TIMESTAMP NOT NULL DEFAULT now()
);

INSERT INTO users (email) VALUES ('awa@example.com');          -- ajouter
SELECT id, email FROM users WHERE role = 'USER' ORDER BY id;   -- lire
UPDATE users SET role = 'ADMIN' WHERE id = 1;                  -- modifier
DELETE FROM users WHERE id = 2;                                -- supprimer
```

## Les types de colonnes

| Besoin | Type SQL (PostgreSQL) | Type Prisma | Remarques |
|--------|-----------------------|-------------|-----------|
| Texte court ou long | `TEXT`, `VARCHAR(n)` | `String` | `TEXT` suffit en PostgreSQL |
| Nombre entier | `INTEGER`, `BIGINT` | `Int`, `BigInt` | `BigInt` devient un `BigInt` JavaScript, que `JSON.stringify` refuse |
| Nombre décimal | `DOUBLE PRECISION` | `Float` | Approximatif : à éviter pour l'argent |
| Montant exact | `NUMERIC(10,2)` | `Decimal` | Ou un entier de centimes |
| Vrai ou faux | `BOOLEAN` | `Boolean` | |
| Date et heure | `TIMESTAMP`, `TIMESTAMPTZ` | `DateTime` | Stocker en UTC |
| Données JSON | `JSONB` | `Json` | Pour des structures libres ; interrogeable mais moins contraint |
| Valeur parmi une liste | `ENUM` | `enum` | Exemple : `USER`, `ADMIN` |

> **Important.** N'utilisez jamais un nombre à virgule flottante pour de l'argent : `0.1 + 0.2` vaut `0.30000000000000004`. Stockez soit des **centimes** dans un entier, soit un type décimal exact (`NUMERIC`, `Decimal` dans Prisma, qui renvoie un objet `Decimal` et non un nombre JavaScript).

## Les clés primaires

Une **clé primaire** identifie une ligne de façon unique et stable. Elle est obligatoire et ne change jamais.

| Choix | Exemple | Avantages | Inconvénients |
|-------|---------|-----------|---------------|
| Entier auto-incrémenté | `1, 2, 3...` | Compact, rapide, lisible | Prévisible : `/users/1`, `/users/2` laissent deviner le nombre de lignes et permettent l'énumération |
| UUID | `3f2c...-4a1b-...` | Imprévisible, générable côté application | 16 octets, moins lisible |
| CUID, ULID | `cm1x...` | Imprévisible, triable par date de création | Format propre à une bibliothèque |

Une clé exposée dans une URL doit **toujours** être accompagnée d'un contrôle d'accès (section « Le contrôle d'accès à une ressource ») : un identifiant imprévisible ne remplace pas une autorisation.

## Les contraintes d'intégrité

Une **contrainte** est une règle que la base fait respecter, quelle que soit l'application qui écrit. C'est le dernier filet de sécurité, après la validation de l'API.

| Contrainte | Rôle | Exemple |
|------------|------|---------|
| `NOT NULL` | La colonne doit avoir une valeur | `email` |
| `UNIQUE` | Aucune valeur en double dans la colonne | `email` |
| `DEFAULT` | Valeur utilisée quand aucune n'est fournie | `role = 'USER'` |
| `CHECK` | Condition arbitraire sur la valeur | `price >= 0` |
| `PRIMARY KEY` | `NOT NULL` + `UNIQUE`, identifie la ligne | `id` |
| `FOREIGN KEY` | La valeur doit exister dans une autre table | `tasks.user_id` |

Une violation de contrainte produit une erreur **attendue** (e-mail déjà pris) que l'API traduit en 409 ou 422, pas en 500 (section « Les erreurs de Prisma »).

## Les relations entre tables

Les données liées sont rangées dans des tables **séparées**, reliées par une **clé étrangère** : une colonne qui contient la clé primaire d'une autre table. Stocker plutôt les tâches « dans » l'utilisateur dupliquerait les informations et rendrait chaque modification risquée.

### Un à plusieurs (1-N)

Cas le plus fréquent : un utilisateur a **plusieurs** tâches, une tâche appartient à **un seul** utilisateur. La clé étrangère se place du côté « plusieurs ».

```mermaid
erDiagram
    USER ||--o{ TASK : possede
    USER {
        int id PK
        string email
    }
    TASK {
        int id PK
        string title
        int user_id FK
    }
```

```sql
CREATE TABLE tasks (
  id      SERIAL PRIMARY KEY,
  title   TEXT NOT NULL,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE
);

-- les tâches d'un utilisateur, avec son e-mail : une jointure
SELECT u.email, t.title
FROM users u
JOIN tasks t ON t.user_id = u.id
WHERE u.id = 1;
```

Une **jointure** (`JOIN`) recompose, au moment de la lecture, les informations réparties dans plusieurs tables.

### Un à un (1-1)

Une ligne de A correspond à **au plus une** ligne de B (utilisateur et profil). La clé étrangère porte une contrainte `UNIQUE` pour interdire un second profil.

### Plusieurs à plusieurs (N-N)

Un article a plusieurs étiquettes, une étiquette concerne plusieurs articles. Une clé étrangère ne suffit pas : on crée une **table de jointure** qui contient une ligne par association.

```mermaid
erDiagram
    POST ||--o{ POST_TAG : a
    TAG ||--o{ POST_TAG : classe
    POST {
        int id PK
        string title
    }
    TAG {
        int id PK
        string name
    }
    POST_TAG {
        int post_id FK
        int tag_id FK
    }
```

```sql
CREATE TABLE post_tags (
  post_id INTEGER NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
  tag_id  INTEGER NOT NULL REFERENCES tags(id)  ON DELETE CASCADE,
  PRIMARY KEY (post_id, tag_id)   -- une même association ne peut exister qu'une fois
);
```

Quand l'association porte elle-même une information (date d'ajout, rôle dans un projet), la table de jointure devient une vraie entité.

### Que devient une ligne liée quand on supprime l'autre ?

L'**action référentielle** d'une clé étrangère (`ON DELETE`) décide du comportement :

| Action | Effet à la suppression de la ligne parente | Cas d'usage |
|--------|--------------------------------------------|-------------|
| `CASCADE` | Les lignes liées sont supprimées aussi | Les tâches disparaissent avec leur utilisateur |
| `RESTRICT` | La suppression est refusée s'il reste des lignes liées | Une catégorie encore utilisée |
| `SET NULL` | La clé étrangère devient `NULL` (colonne facultative) | Un article dont l'auteur est supprimé |
| `NO ACTION` | Comme `RESTRICT`, mais vérifié en fin de transaction | |

Choisissez ce comportement **pour chaque relation** : un `CASCADE` mal placé supprime en silence des données précieuses.

## La normalisation

**Normaliser**, c'est répartir les données de façon à ne pas répéter la même information à plusieurs endroits. Trois règles suffisent pour la plupart des cas :

1. **une valeur par cellule** : pas de liste d'étiquettes dans une colonne texte (`"a,b,c"`), mais une table liée ;
2. **tout dépend de la clé** : une colonne décrit la ligne entière, pas une partie de sa clé ;
3. **rien ne dépend d'une colonne non clé** : le nom de la ville ne se répète pas dans chaque commande, on stocke une référence vers une table `cities`.

Un défaut de normalisation produit des **anomalies** : si le nom d'un client est copié dans mille commandes, le corriger demande mille modifications, et l'oubli d'une seule rend les données contradictoires. On accepte parfois de dupliquer volontairement une donnée (dénormalisation) pour accélérer une lecture, mais c'est une décision de performance mesurée, jamais un point de départ.

## Les index

Sans index, chercher `WHERE email = '...'` oblige la base à lire **toutes** les lignes (balayage séquentiel). Un **index** est une structure auxiliaire triée (le plus souvent un arbre B) qui permet de retrouver une ligne en quelques lectures, comme l'index d'un livre.

| Quand créer un index | Exemple |
|----------------------|---------|
| Colonnes de filtrage fréquent | `WHERE user_id = ...` |
| Colonnes de tri fréquent | `ORDER BY created_at DESC` |
| Clés étrangères | `tasks.user_id` (PostgreSQL ne l'indexe pas automatiquement) |
| Unicité | `UNIQUE` crée un index automatiquement |

```sql
CREATE INDEX tasks_user_id_idx ON tasks (user_id);
CREATE INDEX tasks_user_done_idx ON tasks (user_id, done);  -- index composé : l'ordre des colonnes compte
```

Un index composé `(user_id, done)` sert les recherches sur `user_id` seul ou sur `user_id` et `done`, mais pas sur `done` seul. Chaque index **ralentit les écritures** et occupe de la place : indexez ce que vos requêtes utilisent réellement, pas toutes les colonnes. La commande `EXPLAIN ANALYZE` montre le plan d'exécution d'une requête et indique si un index est utilisé.

## Les transactions et les propriétés ACID

Une **transaction** regroupe plusieurs opérations en une seule unité. Les bases relationnelles garantissent les propriétés **ACID** :

| Propriété | Garantie |
|-----------|----------|
| **A**tomicité | Tout réussit, ou rien n'est appliqué |
| **C**ohérence | Les contraintes sont respectées avant et après la transaction |
| **I**solation | Des transactions simultanées ne voient pas leurs états intermédiaires respectifs |
| **D**urabilité | Une transaction validée survit à une panne |

Le cas typique est le virement : débiter un compte et en créditer un autre doivent réussir ensemble. L'**isolation** a des niveaux (`READ COMMITTED` par défaut en PostgreSQL, `REPEATABLE READ`, `SERIALIZABLE`) : plus le niveau est strict, plus les anomalies de lecture concurrente sont évitées, au prix de transactions parfois refusées qu'il faut rejouer.

## Relationnel ou document ?

| Critère | Relationnel (PostgreSQL, MySQL) | Document (MongoDB) |
|---------|---------------------------------|--------------------|
| Structure | Schéma fixe, imposé par la base | Souple, par document |
| Relations | Clés étrangères, jointures | Imbrication ou références manuelles |
| Cohérence | Contraintes, transactions ACID au cœur du modèle | Possible, mais à la charge de l'application |
| Cas typique | Données liées et contraintes fortes (commandes, comptes) | Données hétérogènes, structure évolutive |

Le reste du cours utilise **PostgreSQL**, un choix par défaut solide pour une API ; les concepts de Prisma présentés ensuite s'appliquent aussi à MySQL, SQLite et SQL Server.

## Conserver l'historique : suppression logique et horodatage

Deux habitudes courantes dans les schémas d'application :

- **horodater chaque ligne** : `createdAt` (rempli à la création) et `updatedAt` (mis à jour à chaque modification) aident au débogage et à l'audit ;
- **suppression logique** (*soft delete*) : au lieu de supprimer la ligne, on renseigne une colonne `deletedAt`. On peut restaurer la donnée, mais **toutes** les requêtes doivent penser à ignorer les lignes supprimées, et une contrainte `UNIQUE` continue de compter les lignes « supprimées ». À utiliser quand l'historique a une valeur métier ou légale, pas par réflexe.

---

# Prisma ORM

## Qu'est-ce que Prisma ?

Un **ORM** (*Object-Relational Mapping*) fait le lien entre les tables d'une base relationnelle et les objets du langage : au lieu d'écrire du SQL en chaînes de caractères, on appelle des fonctions (`prisma.user.findMany(...)`) qui génèrent et exécutent le SQL correspondant. **Prisma ORM** se compose de quatre éléments :

| Élément | Rôle |
|---------|------|
| **Prisma Schema** (`schema.prisma`) | Un fichier qui décrit les modèles (tables), leurs champs et leurs relations : la **source de vérité** |
| **Prisma Client** | Une bibliothèque de requêtes **générée** à partir du schéma, avec autocomplétion et typage |
| **Prisma Migrate** | Un outil qui traduit les changements du schéma en **migrations SQL** versionnées |
| **Prisma Studio** | Une interface web pour consulter et modifier les données en développement |

```mermaid
flowchart LR
    S["schema.prisma<br/>(modèles)"] -- "prisma migrate dev" --> M["migrations SQL<br/>+ base de données"]
    S -- "prisma generate" --> C["Client généré<br/>(src/generated/prisma)"]
    C -- "requêtes" --> A["Application Express"]
    A -- "SQL via le pilote pg" --> M
```

> **Version.** Ce chapitre utilise **Prisma ORM 7** (PostgreSQL, Node.js 20.19 ou plus). Prisma 7 a changé la configuration par rapport aux versions 5 et 6 : fichier `prisma.config.ts`, **adaptateur de pilote** obligatoire, client généré dans votre projet, `.env` non chargé automatiquement. Une version 8 existe avec un flux de travail différent ; pour suivre ce cours, installez explicitement `prisma@7` et `@prisma/client@7`. Quand un article ou une réponse en ligne ne correspond pas à votre version, c'est presque toujours la cause du décalage.

## Installation et initialisation

On suppose une base PostgreSQL accessible (voir la section « Docker Compose pour le développement » pour en lancer une en une commande).

```bash
# outils de développement : CLI Prisma, runner pour exécuter le client généré, lecteur de .env pour la CLI
npm install --save-dev prisma@7 tsx
# bibliothèques utilisées par l'application
npm install @prisma/client@7 @prisma/adapter-pg@7 pg dotenv

npx prisma init --datasource-provider postgresql
```

`prisma init` crée :

| Fichier | Contenu |
|---------|---------|
| `prisma/schema.prisma` | Le schéma, avec un bloc `datasource` et un bloc `generator` |
| `prisma.config.ts` | La configuration de la CLI Prisma (chemin du schéma, des migrations, URL de la base) |
| `.env` | La variable `DATABASE_URL` (le fichier est ajouté à `.gitignore`) |

> **Remarque.** Selon la version 7.x installée, le fichier de configuration créé peut porter un autre nom (par exemple `prisma7.config.ts`). La CLI reconnaît les deux noms : choisissez-en un seul et supprimez l'autre.

### L'URL de connexion

`DATABASE_URL` regroupe tout ce qu'il faut pour joindre la base :

```text
postgresql://awa:motdepasse@localhost:5432/tasks_dev
└─ pilote ─┘ └utilisateur┘ └─ mot de passe ─┘ └ hôte ┘ └port┘ └─ base ─┘
```

Si le mot de passe contient des caractères spéciaux (`@`, `/`, `:`, `#`, `%`), ils doivent être **encodés** (`encodeURIComponent('p@ss/word')` donne `p%40ss%2Fword`), sinon l'URL est mal lue. Cette variable est un secret : elle suit les règles de la section « Protéger les secrets ».

### Le fichier `prisma.config.ts`

Dans Prisma 7, la **CLI** (`prisma migrate`, `prisma generate`...) ne lit plus le fichier `.env` d'elle-même : c'est à `prisma.config.ts` de le charger, d'où l'import de `dotenv`. Ce fichier ne concerne que la CLI ; l'application, elle, lit sa configuration comme le reste du cours (`--env-file` et module `config`).

```ts
// fichier complet : prisma.config.ts
import 'dotenv/config';
import { defineConfig, env } from 'prisma/config';

export default defineConfig({
  schema: 'prisma/schema.prisma',          // emplacement du schéma
  migrations: {
    path: 'prisma/migrations',             // dossier des migrations
    seed: 'tsx prisma/seed.js',            // commande lancée par « prisma db seed »
  },
  datasource: {
    url: env('DATABASE_URL'),              // lit la variable et échoue si elle est absente
  },
});
```

| Clé | Rôle |
|-----|------|
| `schema` | Fichier (ou dossier) du schéma |
| `migrations.path` | Où écrire et lire les migrations |
| `migrations.seed` | Commande de remplissage initial |
| `datasource.url` | URL utilisée par la CLI pour migrer la base |
| `datasource.shadowDatabaseUrl` | Base temporaire pour `migrate dev` (voir plus loin) |

## Le schéma Prisma

Le schéma comporte trois sortes de blocs : `datasource`, `generator` et les **modèles** (avec leurs `enum`).

```prisma
// fichier : prisma/schema.prisma
generator client {
  provider            = "prisma-client"
  output              = "../src/generated/prisma"
  importFileExtension = "ts"
}

datasource db {
  provider = "postgresql"
}

enum Role {
  USER
  ADMIN
}

model User {
  id           Int      @id @default(autoincrement())
  email        String   @unique
  passwordHash String
  role         Role     @default(USER)
  createdAt    DateTime @default(now())
  updatedAt    DateTime @updatedAt

  tasks Task[]
}

model Task {
  id          Int       @id @default(autoincrement())
  title       String
  description String?
  done        Boolean   @default(false)
  dueDate     DateTime?
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt

  user   User @relation(fields: [userId], references: [id], onDelete: Cascade)
  userId Int

  @@index([userId, done])
}
```

### Le bloc `generator`

| Option | Rôle |
|--------|------|
| `provider = "prisma-client"` | Le générateur actuel : il écrit le client dans **votre** projet, en fichiers TypeScript |
| `output` | Dossier de sortie, **obligatoire** (ici `src/generated/prisma`, à ajouter à `.gitignore`) |
| `importFileExtension` | Extension écrite dans les `import` du code généré (`"ts"` avec `tsx`, `"js"` pour une compilation par `tsc`) |

Le client généré est du **TypeScript**, même dans un projet JavaScript. Pour que Node l'exécute, le plus simple est de lancer l'application avec **`tsx`** (qui exécute aussi bien le JavaScript que le TypeScript) : `tsx watch --env-file=.env src/server.js`. Les versions récentes de Node savent exécuter du TypeScript simple sans outil, mais `tsx` est la voie la plus fiable pour ce client.

Le client se **régénère** à chaque modification du schéma : `npx prisma generate`. Dans Prisma 7, `migrate dev` ne le fait plus automatiquement.

### Les types de champs

| Type Prisma | Type SQL (PostgreSQL) | Type JavaScript |
|-------------|-----------------------|-----------------|
| `String` | `text` | `string` |
| `Int` | `integer` | `number` |
| `BigInt` | `bigint` | `bigint` |
| `Float` | `double precision` | `number` |
| `Decimal` | `decimal(65,30)` | objet `Decimal` |
| `Boolean` | `boolean` | `boolean` |
| `DateTime` | `timestamp(3)` | `Date` |
| `Json` | `jsonb` | valeur JSON |
| `Bytes` | `bytea` | `Uint8Array` |
| `enum` | type énuméré | chaîne (`'USER'`) |

Les modificateurs : `?` rend le champ **facultatif** (`String?` accepte `null`), `[]` désigne une **liste** (`Task[]` : relation « plusieurs »).

### Les attributs de champ et de modèle

Un attribut qui commence par `@` s'applique à un **champ**, par `@@` au **modèle** entier.

| Attribut | Effet |
|----------|-------|
| `@id` | Clé primaire |
| `@default(valeur)` | Valeur par défaut ; fonctions : `autoincrement()`, `now()`, `uuid()`, `cuid()`, `dbgenerated("...")` |
| `@unique` | Contrainte d'unicité |
| `@updatedAt` | Mis à jour automatiquement à chaque modification |
| `@map("nom_colonne")` | Nom réel de la colonne en base |
| `@db.VarChar(255)`, `@db.Uuid`... | Type natif précis de la base |
| `@@id([a, b])` | Clé primaire composée |
| `@@unique([a, b])` | Unicité d'une combinaison de champs |
| `@@index([a, b])` | Index (l'ordre des champs compte) |
| `@@map("nom_table")` | Nom réel de la table |

```prisma
// fragment : conventions de nommage SQL en snake_case, noms JavaScript en camelCase
model User {
  id        Int      @id @default(autoincrement())
  createdAt DateTime @default(now()) @map("created_at")

  @@map("users")
}
```

## Les relations

Une relation se déclare avec `@relation` côté **clé étrangère**, et avec un champ de type liste ou objet de l'autre côté. Le champ de relation (`user`, `tasks`) n'est **pas** une colonne : c'est un accès pratique que Prisma remplit à la demande.

```prisma
model Task {
  user   User @relation(fields: [userId], references: [id], onDelete: Cascade)
  userId Int                                  // la vraie colonne : la clé étrangère
}
```

`fields` indique la colonne locale, `references` la colonne référencée, `onDelete` l'action référentielle (`Cascade`, `Restrict`, `SetNull`, `NoAction`).

### Un à un

```prisma
model User {
  id      Int      @id @default(autoincrement())
  profile Profile?
}

model Profile {
  id     Int    @id @default(autoincrement())
  bio    String
  user   User   @relation(fields: [userId], references: [id], onDelete: Cascade)
  userId Int    @unique              // @unique : un seul profil par utilisateur
}
```

### Plusieurs à plusieurs

**Implicite** : Prisma crée lui-même la table de jointure. C'est le plus simple quand l'association ne porte aucune donnée.

```prisma
model Post {
  id   Int   @id @default(autoincrement())
  tags Tag[]
}

model Tag {
  id    Int    @id @default(autoincrement())
  name  String @unique
  posts Post[]
}
```

**Explicite** : on écrit soi-même la table de jointure, ce qui permet d'y ajouter des champs.

```prisma
model Membership {
  project   Project  @relation(fields: [projectId], references: [id], onDelete: Cascade)
  projectId Int
  user      User     @relation(fields: [userId], references: [id], onDelete: Cascade)
  userId    Int
  role      String   @default("member")
  joinedAt  DateTime @default(now())

  @@id([projectId, userId])
}
```

### Plusieurs relations entre les deux mêmes modèles

Quand deux modèles sont liés de plusieurs façons, on **nomme** chaque relation :

```prisma
model Task {
  id         Int   @id @default(autoincrement())
  author     User  @relation("TaskAuthor", fields: [authorId], references: [id])
  authorId   Int
  assignee   User? @relation("TaskAssignee", fields: [assigneeId], references: [id])
  assigneeId Int?
}

model User {
  id            Int    @id @default(autoincrement())
  authoredTasks Task[] @relation("TaskAuthor")
  assignedTasks Task[] @relation("TaskAssignee")
}
```

## Les migrations avec Prisma Migrate

Une **migration** est un fichier SQL daté qui fait passer la base d'un état à l'état suivant. L'ensemble des migrations, rejouées dans l'ordre, reconstruit la base de zéro. Elles sont **versionnées dans Git** avec le code, de sorte que la base évolue en même temps que l'application.

```bash
npx prisma migrate dev --name init
```

Cette commande, réservée au **développement** :

1. compare le schéma à l'historique des migrations ;
2. génère le fichier SQL de la différence ;
3. l'applique à la base de développement ;
4. enregistre la migration dans la table `_prisma_migrations`.

```text
prisma/
├── schema.prisma
└── migrations/
    ├── migration_lock.toml                  # fixe le type de base (postgresql)
    └── 20261211093000_init/
        └── migration.sql
```

```sql
-- fichier : prisma/migrations/20261211093000_init/migration.sql (extrait généré)
CREATE TYPE "Role" AS ENUM ('USER', 'ADMIN');

CREATE TABLE "User" (
    "id" SERIAL NOT NULL,
    "email" TEXT NOT NULL,
    "passwordHash" TEXT NOT NULL,
    "role" "Role" NOT NULL DEFAULT 'USER',
    CONSTRAINT "User_pkey" PRIMARY KEY ("id")
);

CREATE UNIQUE INDEX "User_email_key" ON "User"("email");
```

Un changement de schéma suit toujours le même cycle : modifier `schema.prisma` → `npx prisma migrate dev --name ajout_priorite` → `npx prisma generate` → committer le schéma **et** le dossier de migration.

| Commande | Usage | Environnement |
|----------|-------|---------------|
| `prisma migrate dev` | Crée et applique les migrations ; peut **réinitialiser** la base en cas de dérive | Développement uniquement |
| `prisma migrate deploy` | Applique les migrations **en attente**, sans jamais en créer ni réinitialiser | Test, préproduction, production |
| `prisma migrate status` | Liste les migrations appliquées et en attente | Tous |
| `prisma migrate reset` | Supprime la base, rejoue toutes les migrations, lance le seed | Développement et tests |
| `prisma migrate resolve --applied <nom>` | Déclare une migration comme déjà appliquée (ou `--rolled-back`) | Réparation après incident |
| `prisma db push` | Aligne la base sur le schéma **sans** fichier de migration | Prototypage seulement |
| `prisma db pull` | Lit la base existante et écrit le schéma | Reprise d'une base existante |
| `prisma generate` | Régénère le client | Après toute modification du schéma |
| `prisma studio` | Ouvre l'interface de consultation des données | Développement |

> **Important.** Ne modifiez **jamais** une migration déjà appliquée ailleurs (collègue, préproduction, production) : Prisma enregistre une empreinte de chaque fichier et refuse de continuer en cas de différence. Pour corriger, créez une **nouvelle** migration.

### Modifier une migration avant de l'appliquer

Prisma ne devine pas toujours votre intention. Renommer une colonne dans le schéma se traduit, par défaut, par **supprimer l'ancienne colonne puis créer la nouvelle**, donc par une perte de données. Pour garder le contrôle, on crée la migration sans l'appliquer, on corrige le SQL, puis on l'applique :

```bash
npx prisma migrate dev --create-only --name rename_title
# éditer prisma/migrations/<date>_rename_title/migration.sql, puis :
npx prisma migrate dev
```

```sql
-- remplacer DROP COLUMN + ADD COLUMN par :
ALTER TABLE "Task" RENAME COLUMN "name" TO "title";
```

La même technique sert aux **migrations de données** : ajouter une colonne obligatoire à une table qui contient déjà des lignes demande une valeur initiale (étape de `UPDATE` dans le fichier SQL).

### La base fantôme

Pour calculer la différence, `migrate dev` crée une base temporaire, la **base fantôme** (*shadow database*), y rejoue les migrations, puis la supprime. L'utilisateur de la base doit donc avoir le droit de créer des bases. Si ce n'est pas possible (hébergeur géré), indiquez une base dédiée avec `datasource.shadowDatabaseUrl` dans `prisma.config.ts`.

### Reprendre une base existante

Pour démarrer Prisma sur une base qui existe déjà : `npx prisma db pull` écrit le schéma d'après la base ; on crée ensuite une migration « de référence » (*baseline*) à partir de ce schéma, qu'on déclare comme déjà appliquée avec `prisma migrate resolve --applied <nom>`, de sorte que seules les modifications futures soient jouées.

> **Attention.** `prisma db push` et `prisma migrate reset` détruisent ou écrasent des données. Ne les lancez jamais contre une base de production, et vérifiez la valeur de `DATABASE_URL` avant chaque commande destructive.

## Créer le client et le partager

Dans Prisma 7, le client reçoit un **adaptateur de pilote** : un objet qui sait parler à la base via un pilote Node (`pg` pour PostgreSQL). Le pool de connexions est donc celui de `pg`, configurable directement.

```js
// fichier complet : src/lib/prisma.js
import { PrismaPg } from '@prisma/adapter-pg';
import { PrismaClient } from '../generated/prisma/client.ts';
import { config } from '../config/index.js';

const adapter = new PrismaPg({
  connectionString: config.databaseUrl,
  max: 10,                        // connexions maximum dans le pool
  connectionTimeoutMillis: 5_000, // attente maximale pour obtenir une connexion
  idleTimeoutMillis: 30_000,      // fermeture d'une connexion inactive
});

export const prisma = new PrismaClient({
  adapter,
  log: config.isProduction ? ['warn', 'error'] : ['warn', 'error', 'query'],
});
```

Règles à respecter :

- **une seule instance** de `PrismaClient` par processus : chaque instance ouvre son propre pool, et en créer une par requête épuise rapidement les connexions de la base. Le module ES est évalué une seule fois, donc exporter l'instance suffit ;
- `max` multiplié par le nombre de processus ou de conteneurs ne doit pas dépasser la limite de connexions de la base (100 par défaut dans PostgreSQL) ;
- **définissez toujours un délai de connexion** : le pilote `pg` n'en impose aucun par défaut, et une base saturée ferait attendre indéfiniment les requêtes ;
- le paramètre `?schema=` de l'URL n'est pas lu par le pilote `pg`. Pour utiliser un schéma PostgreSQL autre que `public`, passez-le à l'adaptateur : `new PrismaPg({ connectionString }, { schema: 'app' })` ;
- le client se connecte **à la première requête** ; `await prisma.$connect()` au démarrage permet de détecter une base injoignable plus tôt.

```js
// fragment : src/server.js, démarrage et arrêt propres
import { prisma } from './lib/prisma.js';
import { app } from './app.js';
import { config } from './config/index.js';

await prisma.$connect(); // échoue immédiatement si la base est injoignable

const server = app.listen(config.port, () => console.log(`API sur le port ${config.port}`));

async function shutdown(signal) {
  console.log(`${signal} reçu, arrêt en cours`);
  server.close(async () => {
    await prisma.$disconnect(); // ferme proprement le pool
    process.exit(0);
  });
}

process.on('SIGTERM', () => shutdown('SIGTERM'));
process.on('SIGINT', () => shutdown('SIGINT'));
```

## Lire des données

Toutes les méthodes se trouvent sur `prisma.<modèle>` (le nom du modèle avec une minuscule initiale : `prisma.user`, `prisma.task`) et sont **asynchrones**.

| Méthode | Retour |
|---------|--------|
| `findUnique({ where })` | Un enregistrement ou `null` ; `where` n'accepte que des champs `@id` ou `@unique` |
| `findUniqueOrThrow({ where })` | Un enregistrement, ou lève l'erreur `P2025` |
| `findFirst({ where, orderBy })` | Le premier enregistrement qui correspond, ou `null` |
| `findMany({ where, orderBy, skip, take })` | Un tableau (éventuellement vide) |
| `count({ where })` | Un nombre |

```js
// fragment
const user = await prisma.user.findUnique({ where: { email: 'awa@example.com' } });

const tasks = await prisma.task.findMany({
  where: { userId: 1, done: false },
  orderBy: [{ dueDate: 'asc' }, { id: 'asc' }], // plusieurs critères de tri
  take: 20,                                     // limite (équivalent de LIMIT)
});
```

### Filtrer

Un filtre est un objet. Chaque champ accepte une valeur simple (égalité) ou un objet d'**opérateurs** :

| Opérateur | Exemple | Signification |
|-----------|---------|---------------|
| `equals`, `not` | `{ role: { not: 'ADMIN' } }` | Égal, différent |
| `in`, `notIn` | `{ id: { in: [1, 2, 3] } }` | Dans une liste |
| `lt`, `lte`, `gt`, `gte` | `{ dueDate: { lt: new Date() } }` | Comparaisons |
| `contains`, `startsWith`, `endsWith` | `{ title: { contains: 'api' } }` | Recherche dans du texte |
| `mode: 'insensitive'` | `{ title: { contains: 'api', mode: 'insensitive' } }` | Ignore la casse (PostgreSQL) |
| `AND`, `OR`, `NOT` | `{ OR: [{ done: true }, { dueDate: null }] }` | Combinaisons logiques |
| `some`, `every`, `none` | `{ tasks: { some: { done: false } } }` | Filtre sur une relation « plusieurs » |
| `is`, `isNot` | `{ profile: { is: null } }` | Filtre sur une relation « un » |

```js
// fragment : utilisateurs qui ont au moins une tâche en retard
const late = await prisma.user.findMany({
  where: { tasks: { some: { done: false, dueDate: { lt: new Date() } } } },
});
```

### Choisir les champs : `select`, `include` et `omit`

Par défaut, une requête renvoie **tous les champs** du modèle, sans les relations. Trois options modifient ce comportement :

| Option | Effet | Exemple |
|--------|-------|---------|
| `select` | Ne renvoie que les champs listés (relations comprises) | `select: { id: true, email: true }` |
| `include` | Renvoie tous les champs **plus** les relations listées | `include: { tasks: true }` |
| `omit` | Renvoie tous les champs **sauf** ceux listés | `omit: { passwordHash: true }` |

`select` ne peut pas être combiné avec `include` ni `omit` au même niveau.

```js
// fragment : un utilisateur avec ses cinq dernières tâches, sans exposer le hash
const user = await prisma.user.findUnique({
  where: { id: 1 },
  select: {
    id: true,
    email: true,
    tasks: { where: { done: false }, orderBy: { createdAt: 'desc' }, take: 5, select: { id: true, title: true } },
  },
});
```

> **Sécurité.** Un `findMany` sans `select` ni `omit` sur `User` renvoie `passwordHash`. Pour qu'un oubli ne fuite jamais un secret, on déclare l'exclusion **globalement** à la création du client : `new PrismaClient({ adapter, omit: { user: { passwordHash: true } } })`. Dans la seule requête qui en a besoin (la connexion), on la réactive avec `omit: { passwordHash: false }`.

### Pagination

```js
// fragment : pagination par décalage (page numérotée)
const page = 3;
const limit = 20;

const [items, total] = await Promise.all([
  prisma.task.findMany({ where: { userId }, orderBy: { id: 'desc' }, skip: (page - 1) * limit, take: limit }),
  prisma.task.count({ where: { userId } }),
]);
```

```js
// fragment : pagination par curseur (défilement infini, grandes tables)
const items = await prisma.task.findMany({
  where: { userId },
  orderBy: { id: 'desc' },
  take: 20,
  ...(cursorId && { cursor: { id: cursorId }, skip: 1 }), // skip: 1 saute le curseur lui-même
});
const nextCursor = items.length === 20 ? items.at(-1).id : null;
```

La pagination par décalage devient lente quand `skip` est grand (la base lit puis ignore les lignes) et peut sauter ou répéter des éléments si des données sont insérées entre deux pages. La pagination par curseur, qui s'appuie sur un tri stable et un index, ne souffre pas de ces défauts.

### Agréger

```js
// fragment
const stats = await prisma.task.aggregate({
  where: { userId },
  _count: true,
  _min: { dueDate: true },
});

const byStatus = await prisma.task.groupBy({
  by: ['done'],
  where: { userId },
  _count: { _all: true },
});
// [ { done: false, _count: { _all: 12 } }, { done: true, _count: { _all: 30 } } ]
```

## Écrire des données

| Méthode | Effet |
|---------|-------|
| `create({ data })` | Crée un enregistrement et le renvoie |
| `createMany({ data: [...], skipDuplicates })` | Crée plusieurs enregistrements en une requête ; renvoie `{ count }` |
| `update({ where, data })` | Modifie un enregistrement ; lève `P2025` s'il n'existe pas |
| `updateMany({ where, data })` | Modifie tous ceux qui correspondent ; renvoie `{ count }` |
| `upsert({ where, create, update })` | Met à jour s'il existe, crée sinon |
| `delete({ where })` | Supprime un enregistrement ; lève `P2025` s'il n'existe pas |
| `deleteMany({ where })` | Supprime tous ceux qui correspondent ; renvoie `{ count }` |

```js
// fragment (les champs `views` et `archived` sont des exemples hypothétiques, absents du schéma ci-dessus)
const task = await prisma.task.create({
  data: { title: 'Écrire le cours', userId: 1 },
});

await prisma.task.update({
  where: { id: task.id },
  data: { done: true, views: { increment: 1 } }, // opération atomique : pas de lecture préalable
});

await prisma.task.updateMany({ where: { userId: 1, done: true }, data: { archived: true } });
```

Dans `data`, un champ absent ou `undefined` est **ignoré** (« ne pas modifier »), alors que `null` **écrit** `NULL` (si le champ est facultatif). C'est exactement la sémantique d'un `PATCH`, ce qui rend le schéma Zod de modification de la section précédente compatible tel quel : `prisma.task.update({ where, data: req.validated.body })`.

### Les écritures imbriquées

Une écriture peut créer, relier ou modifier des enregistrements liés dans **la même opération**, qui est automatiquement **transactionnelle** (tout ou rien) :

```js
// fragment : créer un utilisateur et sa première tâche
await prisma.user.create({
  data: {
    email: 'awa@example.com',
    passwordHash,
    tasks: { create: [{ title: 'Découvrir l\'application' }] },
  },
});

// relier des enregistrements existants
await prisma.post.update({
  where: { id: 1 },
  data: { tags: { connect: [{ id: 3 }, { id: 5 }], disconnect: [{ id: 2 }] } },
});
```

`connectOrCreate` relie un enregistrement s'il existe et le crée sinon ; `set` remplace l'ensemble des liens d'une relation.

## Les transactions

Deux formes :

```js
// 1. Transaction « séquentielle » : tableau d'opérations indépendantes, exécutées ensemble
const [, deleted] = await prisma.$transaction([
  prisma.task.updateMany({ where: { userId: 1 }, data: { done: true } }),
  prisma.refreshToken.deleteMany({ where: { userId: 1 } }),
]);

// 2. Transaction « interactive » : une fonction, avec des décisions entre les requêtes
//    (modèle Account hypothétique avec un champ balance)
const transfer = await prisma.$transaction(
  async (tx) => {
    const source = await tx.account.findUniqueOrThrow({ where: { id: fromId } });
    if (source.balance < amount) throw new AppError('Solde insuffisant', 422);

    await tx.account.update({ where: { id: fromId }, data: { balance: { decrement: amount } } });
    return tx.account.update({ where: { id: toId }, data: { balance: { increment: amount } } });
  },
  { maxWait: 2_000, timeout: 5_000, isolationLevel: 'Serializable' }
);
```

- dans une transaction interactive, **toutes** les requêtes passent par `tx` (et non par `prisma`), sinon elles sortent de la transaction ;
- **lever une exception** annule tout (`ROLLBACK`) et la transmet à l'appelant ;
- les options : `maxWait` (attente d'une connexion), `timeout` (durée maximale de la transaction, 5 secondes par défaut) et `isolationLevel` (niveau d'isolation, voir le chapitre précédent) ;
- gardez les transactions **courtes** : pas d'appel réseau (e-mail, API externe) à l'intérieur, car la transaction retient une connexion du pool et des verrous.

## Les requêtes SQL brutes

Pour une requête que l'API de Prisma ne sait pas exprimer, `$queryRaw` exécute du SQL. Utilisée avec une **chaîne étiquetée** (*tagged template*), elle transmet les valeurs comme des **paramètres**, pas par concaténation : c'est protégé contre l'injection SQL.

```js
// fragment : valeur transmise comme paramètre
const rows = await prisma.$queryRaw`SELECT id, title FROM "Task" WHERE "userId" = ${userId} AND title ILIKE ${'%' + search + '%'}`;

// vérification de disponibilité de la base
await prisma.$queryRaw`SELECT 1`;
```

> **Sécurité.** `$queryRawUnsafe(texte)` et `$executeRawUnsafe(texte)` exécutent une **chaîne** : y insérer une valeur de l'utilisateur par concaténation ouvre une injection SQL. Réservez-les à du SQL entièrement écrit par vous, et préférez toujours la forme avec chaîne étiquetée. Notez aussi que `COUNT(*)` renvoie un `BigInt` dans une requête brute, que `JSON.stringify` ne sait pas convertir.

## Les erreurs de Prisma

Les erreurs de Prisma sont des classes importées de l'espace de noms `Prisma` du client généré. Les plus fréquentes :

| Classe ou code | Cause | Statut HTTP habituel |
|----------------|-------|----------------------|
| `PrismaClientKnownRequestError` `P2002` | Violation d'unicité (`@unique`) | `409` |
| `PrismaClientKnownRequestError` `P2025` | `update`, `delete` ou `...OrThrow` sans enregistrement correspondant | `404` |
| `PrismaClientKnownRequestError` `P2003` | Violation de clé étrangère (relation absente ou encore référencée) | `409` ou `422` |
| `PrismaClientKnownRequestError` `P2000` | Valeur trop longue pour la colonne | `422` |
| `PrismaClientValidationError` | Requête mal formée côté code (champ inconnu, type incorrect) | `500` (c'est un bogue du code) |
| `PrismaClientInitializationError` | Connexion impossible à la base | `503` |

```js
// fragment : traiter un doublon à l'endroit où il se produit
import { Prisma } from '../generated/prisma/client.ts';

try {
  return await prisma.user.create({ data: { email, passwordHash } });
} catch (error) {
  if (error instanceof Prisma.PrismaClientKnownRequestError && error.code === 'P2002') {
    throw new AppError('Cet e-mail est déjà utilisé', 409);
  }
  throw error; // toute autre erreur remonte au gestionnaire central
}
```

Cette écriture est préférable à « chercher si l'e-mail existe, puis créer » : entre la lecture et l'écriture, une autre requête peut insérer le même e-mail, et seule la **contrainte `UNIQUE`** de la base est fiable face à la concurrence. La traduction systématique de ces erreurs se fait dans le gestionnaire central (section « Centraliser la traduction des erreurs »).

## Intégrer Prisma dans l'architecture Express

Le dépôt de données (*repository*) de la section précédente se réécrit avec Prisma. Il reste la **seule** couche qui connaît la base ; les contrôleurs et les services n'importent jamais `prisma`.

```js
// fichier : src/modules/tasks/tasks.repository.js
import { prisma } from '../../lib/prisma.js';

const taskSelect = { id: true, title: true, description: true, done: true, dueDate: true, createdAt: true };

export const tasksRepository = {
  async list(userId, { page, limit, done, search }) {
    const where = {
      userId, // TOUJOURS filtrer par propriétaire
      ...(done !== undefined && { done }),
      ...(search && { title: { contains: search, mode: 'insensitive' } }),
    };

    const [items, total] = await Promise.all([
      prisma.task.findMany({ where, select: taskSelect, orderBy: { id: 'desc' }, skip: (page - 1) * limit, take: limit }),
      prisma.task.count({ where }),
    ]);
    return { items, total };
  },

  // la combinaison id + userId empêche de lire la tâche d'un autre utilisateur
  findOwned(userId, id) {
    return prisma.task.findFirst({ where: { id, userId }, select: taskSelect });
  },

  create(userId, data) {
    return prisma.task.create({ data: { ...data, userId }, select: taskSelect });
  },

  async updateOwned(userId, id, data) {
    const { count } = await prisma.task.updateMany({ where: { id, userId }, data });
    return count === 0 ? null : this.findOwned(userId, id);
  },

  async deleteOwned(userId, id) {
    const { count } = await prisma.task.deleteMany({ where: { id, userId } });
    return count > 0;
  },
};
```

`update` et `delete` n'acceptent dans `where` que des champs uniques : on ne peut donc pas y ajouter `userId` pour vérifier la propriété. `updateMany` et `deleteMany` acceptent n'importe quel filtre, et leur `count` indique si la ligne existait **et** appartenait bien à l'utilisateur, en une seule requête atomique.

```js
// fichier : src/modules/tasks/tasks.routes.js
import { Router } from 'express';
import { authenticate } from '../../middlewares/authenticate.js';
import { validateRequest } from '../../middlewares/validate-request.js';
import { AppError } from '../../utils/app-error.js';
import { tasksRepository } from './tasks.repository.js';
import { createTaskSchema, updateTaskSchema, taskIdParamsSchema, listTasksQuerySchema } from './tasks.schema.js';

export const tasksRouter = Router();
tasksRouter.use(authenticate);

tasksRouter.get('/', validateRequest({ query: listTasksQuerySchema }), async (req, res) => {
  const { page, limit } = req.validated.query;
  const { items, total } = await tasksRepository.list(req.user.id, req.validated.query);
  res.json({ data: items, meta: { page, limit, total, pages: Math.ceil(total / limit) } });
});

tasksRouter.post('/', validateRequest({ body: createTaskSchema }), async (req, res) => {
  const task = await tasksRepository.create(req.user.id, req.validated.body);
  res.status(201).location(`/api/tasks/${task.id}`).json({ data: task });
});

tasksRouter.get('/:id', validateRequest({ params: taskIdParamsSchema }), async (req, res) => {
  const task = await tasksRepository.findOwned(req.user.id, req.validated.params.id);
  if (!task) throw new AppError('Tâche introuvable', 404); // 404 aussi pour la tâche d'un autre : on ne révèle pas son existence
  res.json({ data: task });
});

tasksRouter.patch('/:id', validateRequest({ params: taskIdParamsSchema, body: updateTaskSchema }), async (req, res) => {
  const task = await tasksRepository.updateOwned(req.user.id, req.validated.params.id, req.validated.body);
  if (!task) throw new AppError('Tâche introuvable', 404);
  res.json({ data: task });
});

tasksRouter.delete('/:id', validateRequest({ params: taskIdParamsSchema }), async (req, res) => {
  if (!(await tasksRepository.deleteOwned(req.user.id, req.validated.params.id))) {
    throw new AppError('Tâche introuvable', 404);
  }
  res.status(204).end();
});
```

Observations :

- aucune route ne contient de `try/catch` : Express 5 transmet les promesses rejetées au gestionnaire d'erreurs ;
- `req.validated.body` est passé à `data` : le schéma `strictObject` a déjà éliminé tout champ non prévu, ce qui évite l'**affectation de masse** (un client qui enverrait `userId` ou `id` dans le corps) ;
- un `404` plutôt qu'un `403` pour la ressource d'autrui évite de confirmer qu'elle existe.

## Remplir la base : le seed

Un **seed** est un script qui insère des données initiales (administrateur, catégories, jeux de démonstration). Il se lance avec `npx prisma db seed` (commande définie dans `migrations.seed`) ou automatiquement par `migrate reset`. Dans Prisma 7, `migrate dev` ne le lance plus tout seul.

```js
// fichier complet : prisma/seed.js
import bcrypt from 'bcryptjs';
import { PrismaPg } from '@prisma/adapter-pg';
import { PrismaClient } from '../src/generated/prisma/client.ts';

const prisma = new PrismaClient({ adapter: new PrismaPg({ connectionString: process.env.DATABASE_URL }) });

try {
  await prisma.user.upsert({            // upsert : le script peut être relancé sans créer de doublon
    where: { email: 'admin@example.com' },
    update: {},
    create: {
      email: 'admin@example.com',
      passwordHash: await bcrypt.hash(process.env.SEED_ADMIN_PASSWORD ?? 'changez-moi', 12),
      role: 'ADMIN',
    },
  });
  console.log('Seed terminé');
} finally {
  await prisma.$disconnect();
}
```

Un mot de passe d'administrateur ne doit jamais être écrit en clair dans le seed d'un dépôt : lisez-le dans une variable d'environnement, et n'exécutez pas le seed de développement en production.

## Étendre le client

`$extends` ajoute des comportements communs sans modifier chaque requête. Exemple : une suppression logique, où `findMany` ignore automatiquement les lignes marquées supprimées.

```js
// fragment : src/lib/prisma.js (suppose un champ deletedAt DateTime? dans le modèle Task)
const base = new PrismaClient({ adapter });

export const prisma = base.$extends({
  query: {
    task: {
      async findMany({ args, query }) {
        args.where = { deletedAt: null, ...args.where }; // une condition explicite sur deletedAt reste prioritaire
        return query(args);
      },
    },
  },
});
```

Une extension ne couvre que les opérations qu'elle déclare : ici, ni `findFirst`, ni les lectures de tâches via une relation (`include: { tasks: true }`). Vérifiez chaque chemin d'accès, ou préférez une règle explicite dans le dépôt de données.

## Performances et pièges

- **Le problème N+1** : charger 50 utilisateurs, puis exécuter une requête par utilisateur pour ses tâches, fait 51 requêtes. On le règle avec `include` ou `select` sur la relation (une seule opération côté code), ou avec un `findMany({ where: { userId: { in: ids } } })` suivi d'un regroupement.
- **Limiter les résultats** : tout `findMany` exposé par l'API a un `take` maximal, même quand le client ne demande rien.
- **Sélectionner le nécessaire** : `select` réduit les données transférées, surtout pour les colonnes `Json` ou texte long.
- **Indexer ce qui est filtré** : chaque relation filtrée (`userId`) et chaque champ de tri fréquent mérite un `@@index`. Activez `log: ['query']` en développement pour voir le SQL réel, et utilisez `EXPLAIN ANALYZE` sur les requêtes lentes.
- **`BigInt` et `Decimal` dans le JSON** : `JSON.stringify` échoue sur un `BigInt`, et un `Decimal` est sérialisé en chaîne. Convertissez-les explicitement avant d'envoyer la réponse (section « JSON : personnaliser la sérialisation »).
- **Dates** : `DateTime` est stocké en UTC ; le format ISO 8601 produit par `res.json` conserve cette information.

## Visualiser les données avec Prisma Studio

`npx prisma studio` ouvre dans le navigateur une interface pour parcourir, filtrer et modifier les tables. Elle est pratique en développement. Ne l'exposez jamais en production et ne la pointez pas vers une base de production depuis un poste personnel sans précaution : elle permet de tout modifier, sans validation ni journal.

---

# Authentification persistée avec Prisma

Ce chapitre assemble les notions des chapitres précédents : JWT d'accès, jeton de rafraîchissement avec rotation, Prisma, validation Zod, configuration validée et gestion centralisée des erreurs. Les jetons de rafraîchissement sont stockés en base, **hachés**, ce qui permet de les révoquer, de les faire tourner et de détecter leur réutilisation.

## Les modèles

```prisma
// fragment : prisma/schema.prisma (à ajouter aux modèles User et Task)
model User {
  id            Int            @id @default(autoincrement())
  email         String         @unique
  passwordHash  String
  role          Role           @default(USER)
  createdAt     DateTime       @default(now())
  updatedAt     DateTime       @updatedAt

  tasks         Task[]
  refreshTokens RefreshToken[]
}

model RefreshToken {
  id        Int       @id @default(autoincrement())
  tokenHash String    @unique        // empreinte SHA-256 : le jeton lui-même n'est jamais stocké
  familyId  String                   // identifiant commun à tous les jetons d'une même connexion
  expiresAt DateTime
  usedAt    DateTime?                // renseigné quand le jeton a été échangé (rotation)
  revokedAt DateTime?                // renseigné quand la famille est révoquée
  userAgent String?
  createdAt DateTime  @default(now())

  user   User @relation(fields: [userId], references: [id], onDelete: Cascade)
  userId Int

  @@index([userId])
  @@index([familyId])
  @@index([expiresAt])
}
```

Pourquoi ces choix :

- `tokenHash` : si la base fuit, les empreintes ne permettent pas de reconstituer les jetons. Un hachage rapide (SHA-256) suffit ici, contrairement aux mots de passe, car le jeton est une valeur **aléatoire de 384 bits**, impossible à deviner par force brute ;
- `familyId`, `usedAt`, `revokedAt` : ils portent l'état décrit dans la section « Les familles de jetons et la détection de réutilisation » ;
- `onDelete: Cascade` : supprimer un utilisateur supprime ses jetons ;
- les index sur `userId` (déconnexion globale), `familyId` (révocation d'une famille) et `expiresAt` (nettoyage) correspondent aux requêtes du service.

## Le service des jetons de rafraîchissement

Le service est créé par une **fonction fabrique** qui reçoit ses dépendances (client Prisma, durée de vie). Cela rend le code testable avec une base de test ou un faux client, comme pour le dépôt de données vu plus tôt.

```js
// fichier complet : src/services/refresh-tokens.service.js
import { createHash, randomBytes, randomUUID } from 'node:crypto';
import { AppError } from '../utils/app-error.js';

const hashToken = (token) => createHash('sha256').update(token).digest('hex');

export function createRefreshTokenService({ prisma, ttlMs, graceMs = 10_000 }) {
  // crée un jeton ; « db » permet de l'exécuter à l'intérieur d'une transaction
  async function issue(userId, { familyId = randomUUID(), userAgent = null, db = prisma } = {}) {
    const token = randomBytes(48).toString('base64url'); // 384 bits d'aléa
    await db.refreshToken.create({
      data: {
        tokenHash: hashToken(token),
        familyId,
        userId,
        userAgent,
        expiresAt: new Date(Date.now() + ttlMs),
      },
    });
    return token; // la seule fois où la valeur en clair existe côté serveur
  }

  async function rotate(token, { userAgent = null } = {}) {
    const outcome = await prisma.$transaction(async (tx) => {
      const current = await tx.refreshToken.findUnique({
        where: { tokenHash: hashToken(token) },
        include: { user: true },
      });

      if (!current || current.expiresAt <= new Date()) return { status: 'invalid' };

      if (current.usedAt || current.revokedAt) {
        const recentlyUsed = current.usedAt && Date.now() - current.usedAt.getTime() < graceMs;
        if (!recentlyUsed && !current.revokedAt) {
          // jeton déjà échangé il y a longtemps : réutilisation suspecte, on révoque toute la famille
          await tx.refreshToken.updateMany({
            where: { familyId: current.familyId, revokedAt: null },
            data: { revokedAt: new Date() },
          });
        }
        return { status: 'invalid' };
      }

      // réclamation atomique : une seule requête concurrente peut faire passer usedAt de NULL à une date
      const claimed = await tx.refreshToken.updateMany({
        where: { id: current.id, usedAt: null, revokedAt: null },
        data: { usedAt: new Date() },
      });
      if (claimed.count === 0) return { status: 'invalid' };

      const next = await issue(current.userId, { familyId: current.familyId, userAgent, db: tx });
      return { status: 'ok', user: current.user, token: next };
    });

    // on lève l'erreur APRÈS la transaction : lever à l'intérieur annulerait la révocation de la famille
    if (outcome.status !== 'ok') {
      throw new AppError('Jeton de rafraîchissement invalide', 401, { code: 'REFRESH_INVALID' });
    }
    return outcome;
  }

  async function revokeFamily(token) {
    const current = await prisma.refreshToken.findUnique({ where: { tokenHash: hashToken(token) } });
    if (!current) return; // idempotent : se déconnecter deux fois n'est pas une erreur
    await prisma.refreshToken.updateMany({
      where: { familyId: current.familyId, revokedAt: null },
      data: { revokedAt: new Date() },
    });
  }

  async function revokeAllForUser(userId) {
    await prisma.refreshToken.updateMany({ where: { userId, revokedAt: null }, data: { revokedAt: new Date() } });
  }

  async function deleteExpired() {
    const { count } = await prisma.refreshToken.deleteMany({ where: { expiresAt: { lt: new Date() } } });
    return count;
  }

  return { issue, rotate, revokeFamily, revokeAllForUser, deleteExpired };
}
```

Trois points délicats :

1. **La réclamation atomique.** Lire le jeton, vérifier `usedAt`, puis écrire laisserait deux requêtes simultanées passer toutes les deux. `updateMany({ where: { id, usedAt: null } })` est exécuté en **une seule instruction SQL** : la base ne laisse qu'une requête modifier la ligne, et `count` indique laquelle a gagné.
2. **Lever l'erreur après la transaction.** Une exception levée dans `$transaction` provoque un `ROLLBACK`, qui annulerait aussi la révocation de la famille. Le résultat est donc renvoyé sous forme d'objet, et l'erreur est levée une fois la transaction validée.
3. **La période de grâce** (`graceMs`) : un jeton utilisé il y a quelques secondes est simplement refusé, sans révoquer la famille, pour absorber les requêtes simultanées légitimes. Un attaquant qui rejouerait le jeton dans cet intervalle ne déclencherait pas la révocation : c'est un compromis, réglable (0 le supprime).

## Le service d'authentification

```js
// fichier complet : src/services/auth.service.js
import bcrypt from 'bcryptjs';
import { Prisma } from '../generated/prisma/client.ts';
import { config } from '../config/index.js';
import { signAccessToken } from '../auth/tokens.js';
import { AppError } from '../utils/app-error.js';

const publicUser = { id: true, email: true, role: true };

export function createAuthService({ prisma, refreshTokens }) {
  // calculé une fois au démarrage : sert à comparer même quand l'e-mail n'existe pas
  const dummyHash = bcrypt.hashSync('mot-de-passe-factice', config.bcryptCost);

  async function register({ email, password }) {
    const passwordHash = await bcrypt.hash(password, config.bcryptCost);
    try {
      return await prisma.user.create({ data: { email, passwordHash }, select: publicUser });
    } catch (error) {
      if (error instanceof Prisma.PrismaClientKnownRequestError && error.code === 'P2002') {
        throw new AppError('Cet e-mail est déjà utilisé', 409);
      }
      throw error;
    }
  }

  async function login({ email, password }, meta) {
    const user = await prisma.user.findUnique({ where: { email } });

    // la comparaison a toujours lieu : le temps de réponse ne révèle pas si l'e-mail existe
    const passwordOk = await bcrypt.compare(password, user?.passwordHash ?? dummyHash);
    if (!user || !passwordOk) throw new AppError('Identifiants invalides', 401);

    return {
      accessToken: signAccessToken(user),
      refreshToken: await refreshTokens.issue(user.id, meta),
    };
  }

  async function refresh(refreshToken, meta) {
    const { user, token } = await refreshTokens.rotate(refreshToken, meta);
    return { accessToken: signAccessToken(user), refreshToken: token };
  }

  return {
    register,
    login,
    refresh,
    logout: refreshTokens.revokeFamily,
    logoutAll: refreshTokens.revokeAllForUser,
  };
}
```

> **Remarque.** Si `omit` global a été configuré sur `passwordHash` (section « Choisir les champs : `select`, `include` et `omit` »), la lecture de l'utilisateur dans `login` doit réactiver le champ : `prisma.user.findUnique({ where: { email }, omit: { passwordHash: false } })`.

## Les routes et le cookie

```js
// fichier complet : src/routes/auth.routes.js
import { Router } from 'express';
import { config } from '../config/index.js';
import { authenticate } from '../middlewares/authenticate.js';
import { validateRequest } from '../middlewares/validate-request.js';
import { AppError } from '../utils/app-error.js';
import { registerSchema, loginSchema } from '../schemas/auth.schema.js';

const COOKIE = 'refresh_token';

// les mêmes options doivent servir à poser ET à effacer le cookie
const cookieOptions = {
  httpOnly: true,                    // illisible par JavaScript
  secure: config.isProduction,       // HTTPS seulement en production
  sameSite: 'strict',                // jamais envoyé depuis un autre site
  path: '/api/auth',                 // envoyé uniquement vers les routes d'authentification
};

export function createAuthRouter(authService) {
  const router = Router();
  const meta = (req) => ({ userAgent: req.get('User-Agent') ?? null });
  const setRefreshCookie = (res, token) =>
    res.cookie(COOKIE, token, { ...cookieOptions, maxAge: config.jwt.refreshTtlMs });

  router.post('/register', validateRequest({ body: registerSchema }), async (req, res) => {
    res.status(201).json({ data: await authService.register(req.validated.body) });
  });

  router.post('/login', validateRequest({ body: loginSchema }), async (req, res) => {
    const { accessToken, refreshToken } = await authService.login(req.validated.body, meta(req));
    setRefreshCookie(res, refreshToken);
    res.json({ accessToken });
  });

  router.post('/refresh', async (req, res) => {
    const current = req.cookies[COOKIE];
    if (!current) throw new AppError('Jeton de rafraîchissement manquant', 401);

    try {
      const { accessToken, refreshToken } = await authService.refresh(current, meta(req));
      setRefreshCookie(res, refreshToken);
      res.json({ accessToken });
    } catch (error) {
      res.clearCookie(COOKIE, cookieOptions); // un cookie refusé est inutile : on le supprime
      throw error;
    }
  });

  router.post('/logout', async (req, res) => {
    const current = req.cookies[COOKIE];
    if (current) await authService.logout(current);
    res.clearCookie(COOKIE, cookieOptions);
    res.status(204).end();
  });

  router.post('/logout-all', authenticate, async (req, res) => {
    await authService.logoutAll(req.user.id);
    res.clearCookie(COOKIE, cookieOptions);
    res.status(204).end();
  });

  return router;
}
```

```js
// fichier : src/schemas/auth.schema.js
import { z } from 'zod';

const email = z.string().trim().toLowerCase().pipe(z.email());

export const registerSchema = z.strictObject({
  email,
  password: z.string().min(8, 'Au moins 8 caractères').max(72, 'Au plus 72 caractères'),
});

// à la connexion, on ne révèle pas les règles de format du mot de passe
export const loginSchema = z.strictObject({ email, password: z.string().min(1).max(72) });
```

```js
// fichier : src/app.js (assemblage, extrait)
import express from 'express';
import cookieParser from 'cookie-parser';
import { requestContext } from './utils/request-context.js';
import { createAuthRouter } from './routes/auth.routes.js';
import { tasksRouter } from './modules/tasks/tasks.routes.js';
import { notFound, errorHandler } from './middlewares/error-handler.js';

export function createApp({ authService }) {
  const app = express();

  app.use(requestContext);
  app.use(express.json({ limit: '10kb' }));
  app.use(cookieParser());

  app.use('/api/auth', createAuthRouter(authService));
  app.use('/api/tasks', tasksRouter);

  app.use(notFound);
  app.use(errorHandler);
  return app;
}
```

```js
// fichier : src/server.js (assemblage des dépendances)
import { prisma } from './lib/prisma.js';
import { config } from './config/index.js';
import { createApp } from './app.js';
import { createRefreshTokenService } from './services/refresh-tokens.service.js';
import { createAuthService } from './services/auth.service.js';

const refreshTokens = createRefreshTokenService({ prisma, ttlMs: config.jwt.refreshTtlMs });
const authService = createAuthService({ prisma, refreshTokens });
const app = createApp({ authService });

// nettoyage quotidien des jetons expirés
setInterval(() => refreshTokens.deleteExpired().catch(console.error), 24 * 3600 * 1000).unref();

app.listen(config.port);
```

`.unref()` permet au processus de s'arrêter normalement même si la minuterie est encore programmée. Quand l'application tourne en plusieurs instances, le nettoyage est plutôt confié à une tâche planifiée unique (cron de la plateforme, ou outil de planification de l’hébergeur).

## Autorisation par rôle

Le rôle est lu dans le jeton d'accès (`req.user.role`). Un middleware paramétrable protège les routes réservées :

```js
// fichier : src/middlewares/require-role.js
import { AppError } from '../utils/app-error.js';

export const requireRole = (...roles) => (req, res, next) => {
  if (!roles.includes(req.user.role)) throw new AppError('Accès interdit', 403);
  next();
};

// utilisation : router.delete('/users/:id', authenticate, requireRole('ADMIN'), handler)
```

Comme expliqué plus haut, le rôle du jeton reste valable jusqu'à l'expiration du jeton d'accès. Pour une opération sensible (changer le rôle d'un utilisateur, supprimer un compte), relisez l'utilisateur en base dans le gestionnaire avant d'agir.

## Changer le mot de passe

Changer de mot de passe est le moment où l'on **révoque tous les jetons de rafraîchissement** : si quelqu'un avait volé une session, il perd son accès.

```js
// fragment : src/services/auth.service.js (fonction supplémentaire)
async function changePassword(userId, { currentPassword, newPassword }) {
  const user = await prisma.user.findUniqueOrThrow({ where: { id: userId } });

  if (!(await bcrypt.compare(currentPassword, user.passwordHash))) {
    throw new AppError('Mot de passe actuel incorrect', 403);
  }

  const passwordHash = await bcrypt.hash(newPassword, config.bcryptCost);

  // les deux écritures réussissent ou échouent ensemble
  await prisma.$transaction([
    prisma.user.update({ where: { id: userId }, data: { passwordHash } }),
    prisma.refreshToken.updateMany({ where: { userId, revokedAt: null }, data: { revokedAt: new Date() } }),
  ]);
}
```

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

## Limiter les tentatives de connexion par compte

Le limiteur global de la section précédente compte les requêtes **par adresse IP**. Pour la connexion, deux autres attaques échappent à ce compteur :

- le **bourrage d'identifiants** (*credential stuffing*) : un attaquant essaie des paires e-mail/mot de passe issues de fuites, depuis des milliers d'adresses IP ;
- l'attaque **ciblée** sur un compte : beaucoup d'essais sur une même adresse e-mail.

On ajoute donc un limiteur dont la **clé** combine l'adresse e-mail et l'IP, très strict, uniquement sur la route de connexion.

```js
// fichier : src/middlewares/login-limiter.js
import { rateLimit, ipKeyGenerator } from 'express-rate-limit';

export const loginLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,     // fenêtre de 15 minutes
  limit: 5,                     // 5 tentatives par fenêtre et par clé
  skipSuccessfulRequests: true, // les connexions réussies ne comptent pas
  standardHeaders: 'draft-7',
  legacyHeaders: false,
  // clé : e-mail + IP ; ipKeyGenerator normalise les adresses IPv6 (sinon une même machine contournerait la limite)
  keyGenerator: (req) => `${String(req.body?.email ?? '').toLowerCase()}|${ipKeyGenerator(req.ip)}`,
  message: { error: 'Trop de tentatives, réessayez plus tard' },
});

// utilisation : router.post('/login', loginLimiter, validateRequest({ body: loginSchema }), handler)
```

Le limiteur doit venir **après** `express.json()` (il lit `req.body`) et reposer sur une adresse IP fiable : sans le bon réglage de `trust proxy`, toutes les requêtes semblent venir du proxy. Avec plusieurs instances du serveur, le compteur en mémoire est propre à chaque instance : un magasin partagé (Redis) devient nécessaire. Enfin, un verrouillage **définitif** d'un compte après N échecs permet à un attaquant de bloquer n'importe quel utilisateur : préférez un délai temporaire.

## Réinitialiser un mot de passe

La réinitialisation est la fonction la plus attaquée d'un système d'authentification, car elle contourne le mot de passe. Un schéma sûr repose sur un **jeton à usage unique, de courte durée, stocké haché**, envoyé par e-mail.

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant A as API
    participant D as Base de données
    participant M as Service d'e-mail
    U->>A: POST /auth/forgot-password (e-mail)
    A->>D: Crée un jeton (haché, valable 30 min)
    A->>M: Envoie le lien contenant le jeton
    A-->>U: 202 (même réponse que l'e-mail existe ou non)
    U->>A: POST /auth/reset-password (jeton, nouveau mot de passe)
    A->>D: Vérifie le jeton, change le mot de passe
    A->>D: Marque le jeton utilisé, révoque les sessions
    A-->>U: 204
```

```prisma
// fragment : prisma/schema.prisma
model PasswordResetToken {
  id        Int       @id @default(autoincrement())
  tokenHash String    @unique
  expiresAt DateTime
  usedAt    DateTime?
  createdAt DateTime  @default(now())

  user   User @relation(fields: [userId], references: [id], onDelete: Cascade)
  userId Int

  @@index([userId])
}
```

```js
// fichier : src/services/password-reset.service.js
import { createHash, randomBytes } from 'node:crypto';
import bcrypt from 'bcryptjs';
import { config } from '../config/index.js';
import { AppError } from '../utils/app-error.js';

const hashToken = (token) => createHash('sha256').update(token).digest('hex');
const TTL_MS = 30 * 60 * 1000;

export function createPasswordResetService({ prisma, sendEmail }) {
  async function requestReset(email) {
    const user = await prisma.user.findUnique({ where: { email } });
    if (!user) return; // aucune erreur, aucune différence visible : on ne révèle pas quels e-mails existent

    const token = randomBytes(32).toString('base64url');
    await prisma.passwordResetToken.create({
      data: { tokenHash: hashToken(token), userId: user.id, expiresAt: new Date(Date.now() + TTL_MS) },
    });
    await sendEmail(user.email, `${config.publicUrl}/reset-password?token=${token}`);
  }

  async function resetPassword(token, newPassword) {
    const passwordHash = await bcrypt.hash(newPassword, config.bcryptCost);

    const changed = await prisma.$transaction(async (tx) => {
      // réclamation atomique : le jeton ne peut servir qu'une fois, même avec deux requêtes simultanées
      const claimed = await tx.passwordResetToken.updateMany({
        where: { tokenHash: hashToken(token), usedAt: null, expiresAt: { gt: new Date() } },
        data: { usedAt: new Date() },
      });
      if (claimed.count === 0) return false;

      const record = await tx.passwordResetToken.findUniqueOrThrow({ where: { tokenHash: hashToken(token) } });
      await tx.user.update({ where: { id: record.userId }, data: { passwordHash } });
      await tx.refreshToken.updateMany({ where: { userId: record.userId, revokedAt: null }, data: { revokedAt: new Date() } });
      return true;
    });

    if (!changed) throw new AppError('Lien invalide ou expiré', 400);
  }

  return { requestReset, resetPassword };
}
```

```js
// fragment : routes
// forgotLimiter : un limiteur construit comme loginLimiter (par exemple 3 demandes par heure et par adresse)
// sendEmail : fonction d'envoi d'e-mail injectée à la création du service
router.post('/forgot-password', forgotLimiter, validateRequest({ body: forgotSchema }), async (req, res) => {
  await passwordReset.requestReset(req.validated.body.email);
  res.status(202).json({ message: 'Si cette adresse existe, un e-mail vient d\'être envoyé' });
});

router.post('/reset-password', validateRequest({ body: resetSchema }), async (req, res) => {
  await passwordReset.resetPassword(req.validated.body.token, req.validated.body.password);
  res.status(204).end();
});
```

Les principes à retenir :

| Principe | Raison |
|----------|--------|
| Même réponse que l'e-mail existe ou non | Empêche d'énumérer les comptes |
| Jeton aléatoire d'au moins 256 bits, **haché** en base | Une fuite de la base ne donne pas de liens utilisables |
| Courte durée (15 à 60 minutes) et usage unique | Limite la fenêtre d'attaque |
| Réclamation atomique (`updateMany` sur `usedAt: null`) | Deux requêtes simultanées ne peuvent pas utiliser le même jeton |
| Révocation de tous les jetons de rafraîchissement | Les sessions volées sont coupées |
| Limiteur strict sur `/forgot-password` | Évite l'envoi massif d'e-mails à une victime |
| Lien en `POST` après une page de formulaire | Un jeton dans l'URL peut apparaître dans les journaux et l'en-tête `Referer` : évitez de charger des ressources tierces sur cette page |

La **vérification de l'adresse e-mail** à l'inscription suit exactement le même schéma (jeton haché à usage unique envoyé par e-mail, colonne `emailVerifiedAt` renseignée à la validation).

## Contrôler les champs écrits : l'affectation de masse

L'**affectation de masse** (*mass assignment*) consiste à transmettre directement le corps de la requête à la base : `prisma.user.update({ where, data: req.body })`. Un client qui ajoute `"role": "ADMIN"` ou `"userId": 1` dans le corps modifie des champs qu'il ne devrait pas toucher. Trois défenses se cumulent :

1. un schéma Zod **strict** (`z.strictObject`) qui refuse les clés inconnues, ou `z.object` qui les supprime ;
2. l'usage de `req.validated.body` (jamais `req.body`) dans les services ;
3. des champs sensibles (rôle, propriétaire, solde) **renseignés par le serveur**, jamais lus depuis le corps : `data: { ...req.validated.body, userId: req.user.id }`, avec `userId` placé **après** l'étalement pour qu'il ne puisse pas être écrasé.

## Contrôler le contenu : la Content Security Policy

Helmet active par défaut une **politique de sécurité du contenu** (CSP) : un en-tête qui indique au navigateur quelles sources de scripts, de styles et d'images sont autorisées, ce qui limite fortement l'effet d'une faille XSS. Une API qui ne renvoie que du JSON n'en tire que peu de bénéfice, mais une application qui sert aussi du HTML doit la configurer.

```js
// fragment
import helmet from 'helmet';

app.use(
  helmet({
    contentSecurityPolicy: {
      useDefaults: true, // conserve les valeurs par défaut de Helmet et ajoute les suivantes
      directives: {
        'script-src': ["'self'"],                       // uniquement les scripts de votre domaine
        'img-src': ["'self'", 'data:', 'https://cdn.example.com'],
        'connect-src': ["'self'", 'https://api.example.com'],
        'frame-ancestors': ["'none'"],                  // interdit l'intégration dans une iframe
      },
    },
  })
);
```

Une règle qui bloque un script légitime se voit dans la console du navigateur. Pour tester sans casser la production, remplacez temporairement `contentSecurityPolicy` par `reportOnly: true` dans l'objet de configuration : le navigateur signale les violations sans les bloquer.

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

## Tester avec une base de données Prisma

Une route qui lit ou écrit en base ne peut pas être vraiment testée sans base. Trois approches, du plus rapide au plus fidèle :

| Approche | Principe | Limite |
|----------|----------|--------|
| Faux dépôt de données | Le service reçoit un objet qui imite le dépôt ou le client Prisma (injection de dépendances) | Ne vérifie ni le SQL, ni les contraintes, ni les transactions |
| SQLite en mémoire | Une base légère, sans installation | Types, fonctions et comportements différents de PostgreSQL : un test qui passe peut échouer en production |
| **Base PostgreSQL de test** | La même base qu'en production, dédiée aux tests | Plus lente, demande de gérer l'isolation entre tests |

Pour les tests d'intégration, la troisième approche est la plus fiable : les contraintes `UNIQUE`, les clés étrangères, les transactions et les erreurs `P2002` se comportent comme en production.

### Préparer la base de test

La base de test est une base **séparée** (`tasks_test`), décrite dans `.env.test`. Un garde-fou empêche de lancer par erreur les tests contre une autre base, car ils **vident les tables**.

```text
# fichier : .env.test
NODE_ENV=test
DATABASE_URL=postgresql://awa:motdepasse@localhost:5432/tasks_test
JWT_ACCESS_SECRET=secret-de-test-secret-de-test-secret-de-test
JWT_ACCESS_TTL=15m
BCRYPT_COST=10
```

```js
// fichier complet : test/setup-db.js (appliquer les migrations sur la base de test)
import { execFileSync } from 'node:child_process';

const url = process.env.DATABASE_URL ?? '';
if (!/_test(\?|$)/.test(url)) {
  console.error('Refus : DATABASE_URL ne désigne pas une base de test (nom finissant par _test)');
  process.exit(1);
}

// la variable DATABASE_URL, déjà chargée par --env-file, est héritée par la commande ;
// dotenv (dans prisma.config.ts) n'écrase jamais une variable déjà définie
execFileSync('npx', ['prisma', 'migrate', 'deploy'], { stdio: 'inherit', shell: true });
```

```json
{
  "scripts": {
    "pretest": "node --env-file=.env.test test/setup-db.js",
    "test": "tsx --env-file=.env.test --test --test-concurrency=1 \"test/**/*.test.js\""
  }
}
```

`--test-concurrency=1` fait exécuter les fichiers de test **l'un après l'autre** : par défaut, Node lance plusieurs fichiers en parallèle, qui se disputeraient les mêmes tables. `tsx` est utilisé comme lanceur parce que le client Prisma généré est du TypeScript.

### Remettre la base à zéro entre les tests

```js
// fichier : test/helpers/db.js
import { prisma } from '../../src/lib/prisma.js';

// noms de tables fixes : aucune donnée externe n'entre dans cette requête SQL
export async function resetDatabase() {
  await prisma.$executeRawUnsafe(
    'TRUNCATE TABLE "RefreshToken", "PasswordResetToken", "Task", "User" RESTART IDENTITY CASCADE'
  );
}

export { prisma };
```

`TRUNCATE ... RESTART IDENTITY CASCADE` vide les tables, remet les compteurs d'identifiants à 1 et suit les clés étrangères : chaque test repart d'un état connu et ses identifiants sont prévisibles. Appeler `resetDatabase()` dans `beforeEach` isole les tests les uns des autres.

### Un test d'intégration complet

```js
// fichier complet : test/tasks.test.js
import { test, describe, beforeEach, after } from 'node:test';
import assert from 'node:assert/strict';
import request from 'supertest';
import { createApp } from '../src/app.js';
import { createRefreshTokenService } from '../src/services/refresh-tokens.service.js';
import { createAuthService } from '../src/services/auth.service.js';
import { config } from '../src/config/index.js';
import { prisma, resetDatabase } from './helpers/db.js';

const refreshTokens = createRefreshTokenService({ prisma, ttlMs: config.jwt.refreshTtlMs, graceMs: 0 });
const app = createApp({ authService: createAuthService({ prisma, refreshTokens }) });

// inscrit un utilisateur, le connecte et renvoie son jeton d'accès
async function loginAs(email) {
  const credentials = { email, password: 'MotDePasse123!' };
  await request(app).post('/api/auth/register').send(credentials);
  const res = await request(app).post('/api/auth/login').send(credentials);
  return res.body.accessToken;
}

describe('tâches', () => {
  beforeEach(resetDatabase);
  after(() => prisma.$disconnect()); // sans cela, le pool garde le processus ouvert

  test('un utilisateur ne voit que ses propres tâches', async () => {
    const awa = await loginAs('awa@example.com');
    const koffi = await loginAs('koffi@example.com');

    const created = await request(app).post('/api/tasks').set('Authorization', `Bearer ${awa}`).send({ title: 'Privée' });
    assert.equal(created.status, 201);

    const list = await request(app).get('/api/tasks').set('Authorization', `Bearer ${koffi}`);
    assert.deepEqual(list.body.data, []);

    const direct = await request(app).get(`/api/tasks/${created.body.data.id}`).set('Authorization', `Bearer ${koffi}`);
    assert.equal(direct.status, 404); // 404 et non 403 : l'existence n'est pas révélée
  });

  test('un corps avec un champ inconnu est refusé', async () => {
    const token = await loginAs('awa@example.com');
    const res = await request(app).post('/api/tasks').set('Authorization', `Bearer ${token}`).send({ title: 'x', userId: 999 });
    assert.equal(res.status, 422);
  });
});
```

### Tester les jetons d'accès et de rafraîchissement

`supertest.agent` conserve les cookies entre les requêtes, comme un navigateur : il suffit pour tester le cycle complet.

```js
// fichier complet : test/auth.test.js
import { test, describe, beforeEach, after } from 'node:test';
import assert from 'node:assert/strict';
import request from 'supertest';
import jwt from 'jsonwebtoken';
import { createApp } from '../src/app.js';
import { createRefreshTokenService } from '../src/services/refresh-tokens.service.js';
import { createAuthService } from '../src/services/auth.service.js';
import { config } from '../src/config/index.js';
import { prisma, resetDatabase } from './helpers/db.js';

const refreshTokens = createRefreshTokenService({ prisma, ttlMs: config.jwt.refreshTtlMs, graceMs: 0 });
const app = createApp({ authService: createAuthService({ prisma, refreshTokens }) });
const credentials = { email: 'awa@example.com', password: 'MotDePasse123!' };

describe('authentification', () => {
  beforeEach(async () => {
    await resetDatabase();
    await request(app).post('/api/auth/register').send(credentials);
  });
  after(() => prisma.$disconnect());

  test('la connexion pose un cookie httpOnly limité à /api/auth', async () => {
    const res = await request(app).post('/api/auth/login').send(credentials);
    const cookie = res.headers['set-cookie'][0];
    assert.match(cookie, /refresh_token=/);
    assert.match(cookie, /HttpOnly/);
    assert.match(cookie, /SameSite=Strict/);
    assert.match(cookie, /Path=\/api\/auth/);
  });

  test('un jeton d\'accès expiré est refusé avec le code TOKEN_EXPIRED', async () => {
    const expired = jwt.sign({ role: 'USER' }, config.jwt.accessSecret, {
      subject: '1', issuer: 'tasks-api', audience: 'tasks-web', expiresIn: -10, // déjà expiré
    });
    const res = await request(app).get('/api/tasks').set('Authorization', `Bearer ${expired}`);
    assert.equal(res.status, 401);
    assert.equal(res.body.details.code, 'TOKEN_EXPIRED');
  });

  test('le rafraîchissement fait tourner le jeton', async () => {
    const agent = request.agent(app);
    await agent.post('/api/auth/login').send(credentials);

    assert.equal((await agent.post('/api/auth/refresh')).status, 200);
    assert.equal(await prisma.refreshToken.count(), 2); // l'ancien (utilisé) et le nouveau
    assert.equal(await prisma.refreshToken.count({ where: { usedAt: null } }), 1);
  });

  test('rejouer un ancien jeton révoque toute la famille', async () => {
    const login = await request(app).post('/api/auth/login').send(credentials);
    const first = login.headers['set-cookie'][0].split(';')[0]; // « refresh_token=valeur »

    const rotated = await request(app).post('/api/auth/refresh').set('Cookie', first);
    assert.equal(rotated.status, 200);

    const replay = await request(app).post('/api/auth/refresh').set('Cookie', first); // jeton déjà utilisé
    assert.equal(replay.status, 401);

    const newest = rotated.headers['set-cookie'][0].split(';')[0];
    const afterRevocation = await request(app).post('/api/auth/refresh').set('Cookie', newest);
    assert.equal(afterRevocation.status, 401); // même le jeton légitime est révoqué
  });

  test('deux rafraîchissements simultanés : un seul réussit', async () => {
    const login = await request(app).post('/api/auth/login').send(credentials);
    const cookie = login.headers['set-cookie'][0].split(';')[0];

    const [a, b] = await Promise.all([
      request(app).post('/api/auth/refresh').set('Cookie', cookie),
      request(app).post('/api/auth/refresh').set('Cookie', cookie),
    ]);
    assert.deepEqual([a.status, b.status].sort(), [200, 401]);
  });

  test('la déconnexion révoque le jeton et efface le cookie', async () => {
    const agent = request.agent(app);
    await agent.post('/api/auth/login').send(credentials);

    assert.equal((await agent.post('/api/auth/logout')).status, 204);
    assert.equal((await agent.post('/api/auth/refresh')).status, 401);
  });
});
```

Les tests créent des utilisateurs avec un coût de hachage bas (`BCRYPT_COST=10` dans `.env.test`) pour rester rapides : un coût élevé multiplie par plusieurs centaines de millisecondes chaque inscription.

> **Remarque.** Le test des deux rafraîchissements simultanés doit s'exécuter contre une **vraie** base : c'est la base qui arbitre l'écriture concurrente. Avec un faux client en mémoire qui exécute les requêtes de façon séquentielle, ce test ne démontrerait rien.

### Tester le gestionnaire d'erreurs

```js
// fragment : un bogue ne doit jamais fuiter son message interne
test('une erreur inattendue renvoie un 500 générique', async () => {
  const app = express();
  app.get('/boom', () => { throw new Error('mot de passe de la base : hunter2'); });
  app.use(errorHandler);

  const res = await request(app).get('/boom');
  assert.equal(res.status, 500);
  assert.equal(res.body.error, 'Erreur interne du serveur');
  assert.ok(!JSON.stringify(res.body).includes('hunter2'));
});
```

Pour garder la sortie des tests lisible, le journal d'erreur de `errorHandler` peut être désactivé pour ce cas avec `mock.method(console, 'error', () => {})` du module `node:test`.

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

## Typer les données Prisma

Prisma génère des types à partir du schéma : modèles, entrées (`data`) et résultats d'une requête précise. En TypeScript, un `select` modifie le type retourné, et le compilateur détecte un champ inexistant.

```ts
// fragment : src/modules/tasks/tasks.repository.ts
import { Prisma } from '../../generated/prisma/client.js';
import { prisma } from '../../lib/prisma.js';

// un select réutilisable, vérifié par le compilateur
const taskSelect = { id: true, title: true, done: true } satisfies Prisma.TaskSelect;

// le type EXACT de ce que renvoie une requête avec ce select
export type TaskSummary = Prisma.TaskGetPayload<{ select: typeof taskSelect }>;

export function listTasks(userId: number): Promise<TaskSummary[]> {
  return prisma.task.findMany({ where: { userId }, select: taskSelect });
}

// type d'entrée généré pour une création
export function createTask(data: Prisma.TaskUncheckedCreateInput) {
  return prisma.task.create({ data });
}
```

| Type | Contenu |
|------|---------|
| `Task` (importé du client) | Le modèle complet tel qu'il est stocké |
| `Prisma.TaskCreateInput` | Données de création avec relations imbriquées (`user: { connect: ... }`) |
| `Prisma.TaskUncheckedCreateInput` | Données de création avec les clés étrangères directes (`userId`) |
| `Prisma.TaskWhereInput` | Un filtre `where` |
| `Prisma.TaskSelect`, `Prisma.TaskInclude` | Les objets `select` et `include` |
| `Prisma.TaskGetPayload<{ ... }>` | Le type d'un résultat pour un `select` ou `include` donné |

> **Remarque.** Avec une compilation par `tsc`, le générateur doit produire des imports qui désignent les fichiers compilés : écrivez `importFileExtension = "js"` dans le bloc `generator` du schéma, comme dans le projet TypeScript ci-dessus (les imports se terminent par `.js`). Avec `tsx`, utilisez `"ts"`. Les deux réglages ne se mélangent pas : choisissez selon la façon dont l'application s'exécute.

Pour les erreurs, `error instanceof Prisma.PrismaClientKnownRequestError` rétrécit le type : `error.code` et `error.meta` sont alors accessibles et typés.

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

## Docker Compose pour le développement

**Docker Compose** décrit plusieurs conteneurs dans un seul fichier. En développement, il sert surtout à lancer la base de données sans l'installer sur la machine.

```yaml
# fichier : compose.yaml
services:
  db:
    image: postgres:17
    environment:
      POSTGRES_USER: awa
      POSTGRES_PASSWORD: motdepasse
      POSTGRES_DB: tasks_dev
    ports:
      - "5432:5432"
    volumes:
      - db-data:/var/lib/postgresql/data   # les données survivent à l'arrêt du conteneur
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U awa -d tasks_dev"]
      interval: 5s
      timeout: 3s
      retries: 10

volumes:
  db-data:
```

```bash
docker compose up -d db        # démarre la base en arrière-plan
npx prisma migrate dev         # applique les migrations
docker compose down            # arrête (les données restent) ; ajoutez -v pour tout effacer
```

La base de tests (`tasks_test`) peut être créée dans le même conteneur : `docker compose exec db createdb -U awa tasks_test`. Les identifiants de ce fichier sont réservés au développement local ; en production, ils viennent du gestionnaire de secrets.

## Prisma et les migrations en production

En production, on n'utilise **jamais** `prisma migrate dev` (qui peut réinitialiser la base) ni `prisma db push`, mais uniquement `prisma migrate deploy`, qui applique les migrations en attente, dans l'ordre, sans rien créer.

### Quand lancer les migrations ?

| Stratégie | Principe | Remarques |
|-----------|----------|-----------|
| **Étape de déploiement** (recommandé) | Une commande dédiée lance `migrate deploy` avant de démarrer la nouvelle version | Exécutée **une seule fois**, par la plateforme ou la CI ; un échec bloque le déploiement |
| Au démarrage de l'application | Le script de démarrage lance `migrate deploy` puis le serveur | Risqué avec plusieurs instances qui démarrent en même temps, et retarde le démarrage |
| À la main | Un opérateur lance la commande | À éviter : oublis et divergences |

Plusieurs instances qui exécutent `migrate deploy` en parallèle sont protégées par un verrou côté base, mais chaque conteneur a alors besoin de la CLI Prisma et d'un accès d'écriture au schéma. Une étape unique est plus simple et plus sûre.

### Le Dockerfile avec Prisma

Le client doit être **généré** pendant la construction de l'image, et la CLI Prisma n'est pas nécessaire à l'exécution du serveur (seulement à l'étape de migration).

```dockerfile
# fichier : Dockerfile
FROM node:22-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY prisma ./prisma
COPY prisma.config.ts ./
# la génération n'a pas besoin de la vraie base : une URL factice satisfait seulement la lecture de la configuration
RUN DATABASE_URL="postgresql://placeholder:placeholder@localhost:5432/placeholder" npx prisma generate
COPY src ./src

FROM node:22-slim
ENV NODE_ENV=production
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev && npm install --no-save tsx@4   # tsx exécute le client généré (TypeScript)
COPY --from=build /app/src ./src
USER node
EXPOSE 3000
CMD ["node", "--import", "tsx", "src/server.js"]
```

```dockerfile
# fichier : Dockerfile.migrate (image dédiée à l'étape de migration)
FROM node:22-slim
WORKDIR /app
COPY package*.json ./
RUN npm ci                      # inclut prisma, qui est une dépendance de développement
COPY prisma ./prisma
COPY prisma.config.ts ./
CMD ["npx", "prisma", "migrate", "deploy"]
```

Au moment de la migration, `DATABASE_URL` est fournie à l'exécution (`docker run --env DATABASE_URL=...` ou variable de la plateforme) : elle n'est jamais écrite dans l'image. L'image Debian (`slim`) évite les problèmes de bibliothèque OpenSSL qu'on rencontre avec certaines images Alpine et les moteurs de Prisma.

```yaml
# fragment : compose.yaml complet avec l'application et une étape de migration
services:
  db:
    image: postgres:17
    environment: { POSTGRES_USER: awa, POSTGRES_PASSWORD: motdepasse, POSTGRES_DB: tasks }
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U awa -d tasks"]
      interval: 5s
      retries: 10

  migrate:
    build: { context: ., dockerfile: Dockerfile.migrate }
    environment:
      DATABASE_URL: postgresql://awa:motdepasse@db:5432/tasks
    depends_on:
      db: { condition: service_healthy }   # attend que la base accepte les connexions

  api:
    build: .
    env_file: .env.production
    ports: ["3000:3000"]
    depends_on:
      migrate: { condition: service_completed_successfully }   # ne démarre que si les migrations ont réussi
```

### Des migrations sans interruption de service

Pendant un déploiement progressif, l'**ancienne** et la **nouvelle** version du code utilisent la même base en même temps. Une migration doit donc rester compatible avec les deux. Le principe « étendre, migrer, contracter » :

| Étape | Exemple : renommer `name` en `title` |
|-------|--------------------------------------|
| 1. **Étendre** | Ajouter la colonne `title` (facultative) ; déployer un code qui écrit dans les deux colonnes |
| 2. **Migrer** | Copier les données de `name` vers `title` (script ou migration SQL) |
| 3. **Basculer** | Déployer un code qui lit et écrit seulement `title` |
| 4. **Contracter** | Supprimer la colonne `name` dans une migration ultérieure |

Les opérations dangereuses : supprimer ou renommer une colonne encore lue, ajouter une colonne `NOT NULL` sans valeur par défaut à une grande table, créer un index sur une grosse table sans l'option `CONCURRENTLY` (qui évite de bloquer les écritures pendant la construction ; à écrire à la main dans le fichier SQL de la migration). **Sauvegardez** toujours la base avant une migration destructive, et testez la migration sur une copie des données réelles.

### Pool de connexions et nombre d'instances

Chaque processus ouvre jusqu'à `max` connexions (section « Créer le client et le partager »). Avec 4 conteneurs et `max: 10`, la base reçoit 40 connexions. PostgreSQL en accepte 100 par défaut, et chaque connexion consomme de la mémoire côté base. Quand le nombre d'instances augmente (ou avec des fonctions *serverless* qui démarrent à la demande), on place un **concentrateur de connexions** (PgBouncer, ou le service de pooling du fournisseur) entre l'application et la base, et l'on réduit `max`.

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

## Vérifier la base dans la route de santé

La route de **disponibilité** (*readiness*) de la section « Routes de santé » doit refléter l'état des dépendances : une API qui ne joint plus sa base ne doit plus recevoir de trafic.

```js
// fragment
app.get('/health/ready', async (req, res) => {
  try {
    await prisma.$queryRaw`SELECT 1`;
    res.json({ status: 'ready' });
  } catch (error) {
    req.log?.error?.(error);
    res.status(503).json({ status: 'unavailable' }); // aucune information interne dans la réponse
  }
});
```

La route de **vivacité** (*liveness*) ne teste, elle, **pas** la base : si la base tombe, redémarrer l'application ne la réparerait pas et provoquerait une boucle de redémarrages inutile.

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

## Intégration continue avec une base de données

Les tests d'intégration ont besoin d'une base. Les services de la CI (ici GitHub Actions) peuvent lancer un conteneur PostgreSQL pour la durée du travail.

```yaml
# fichier : .github/workflows/ci.yml
name: CI
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:17
        env:
          POSTGRES_USER: awa
          POSTGRES_PASSWORD: motdepasse
          POSTGRES_DB: tasks_test
        ports: ["5432:5432"]
        options: >-
          --health-cmd "pg_isready -U awa -d tasks_test"
          --health-interval 5s --health-timeout 3s --health-retries 10
    env:
      DATABASE_URL: postgresql://awa:motdepasse@localhost:5432/tasks_test
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 22, cache: npm }
      - run: npm ci
      - run: npx prisma generate
      - run: npx prisma migrate deploy
      - run: npm test
```

Les secrets réels (clés de signature, mot de passe de la base de production) ne s'écrivent jamais dans ce fichier : ils se déclarent dans les **secrets** du dépôt et se lisent avec `${{ secrets.NOM }}`. Les valeurs de test ci-dessus sont factices et n'ouvrent l'accès à rien.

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

- remplacer les services en mémoire par une base de données et un dépôt (chapitres « Accéder à une base de données » et « Prisma ORM ») ;
- ajouter le jeton de rafraîchissement persistant avec rotation (chapitre « Authentification persistée avec Prisma ») ;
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

Fin du cours. Pour aller plus loin, la documentation officielle (expressjs.com) détaille chaque méthode de l'API, et chaque paquet cité (Helmet, Multer, Mongoose, Prisma, Zod, Socket.IO) dispose de sa propre documentation.
