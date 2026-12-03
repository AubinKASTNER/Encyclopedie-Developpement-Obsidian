---
langage: Docker
categorie: Construction d'images
niveau: Intermédiaire
tags:
  - docker
  - dockerfile
  - multi-stage
  - build
  - cache
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[Docker - Concepts, Images, Conteneurs et Commandes|← Concepts & Commandes]] [[Docker - Volumes, Réseaux et Docker Compose|Volumes, Réseaux & Compose →]]

# Docker — Dockerfile et Construction d'Images

## Le pourquoi du comment

> [!info] Pourquoi du comment
> Les images officielles sur Docker Hub (`php`, `postgres`, `nginx`, `python`…) sont d'excellentes bases, mais elles ne contiennent pas **ton code source**, tes extensions PHP spécifiques (`pdo_mysql`, `intl`, `opcache`) ni ta configuration Apache.
>
> Un **`Dockerfile`** est un fichier texte sans extension qui décrit, **étape par étape**, la recette exacte pour construire automatiquement ta propre image Docker reproductible. À partir de ce fichier, n'importe qui (ou un pipeline CI/CD) peut reconstruire exactement la même image avec une seule commande : `docker build`.

---

## Anatomie d'un `Dockerfile` : les instructions essentielles

Chaque instruction d'un `Dockerfile` est écrite en MAJUSCULES par convention et crée généralement une **nouvelle couche (*layer*)** dans l'image finale.

| Instruction | Rôle | Exemple |
| :--- | :--- | :--- |
| `FROM` | Définit l'**image de base** (toujours la 1re instruction) | `FROM php:8.3-apache` |
| `WORKDIR` | Définit le **répertoire de travail** courant (le crée s'il n'existe pas) | `WORKDIR /var/www/html` |
| `COPY` | Copie des fichiers/dossiers de l'hôte vers l'image | `COPY composer.json composer.lock ./` |
| `RUN` | Exécute une commande **pendant le build** (installation de paquets, compilation) | `RUN docker-php-ext-install pdo_mysql` |
| `ENV` | Définit une **variable d'environnement persistante** (build + exécution) | `ENV APP_ENV=prod` |
| `ARG` | Définit une variable **uniquement pendant le build** (`--build-arg`) | `ARG PHP_VERSION=8.3` |
| `EXPOSE` | **Documente** le port sur lequel le conteneur écoute (ne le publie pas seul !) | `EXPOSE 80` |
| `USER` | Change l'utilisateur actif pour les instructions suivantes et le démarrage | `USER www-data` |
| `CMD` | Commande **par défaut** lancée au démarrage du conteneur (remplaçable) | `CMD ["apache2-foreground"]` |
| `ENTRYPOINT` | Exécutable **principal** du conteneur (les arguments de `docker run` s'y ajoutent) | `ENTRYPOINT ["php", "bin/console"]` |

### `CMD` vs `ENTRYPOINT` : ne plus jamais les confondre

- **`CMD`** fournit une commande par défaut que l'utilisateur peut **entièrement remplacer** lors du `docker run`.
  - Si `CMD ["apache2-foreground"]`, alors `docker run mon-app bash` lance `bash` à la place d'Apache.
- **`ENTRYPOINT`** verrouille l'exécutable principal ; tout ce que tu passes après le nom de l'image dans `docker run` devient un **argument** de cet exécutable.
  - On peut même les **combiner** : `ENTRYPOINT` définit le programme, et `CMD` fournit les arguments par défaut !

```dockerfile
# Combinaison classique : ENTRYPOINT + CMD
ENTRYPOINT ["ping"]
CMD ["-c", "3", "localhost"]
```
- `docker run mon-ping` exécute `ping -c 3 localhost`.
- `docker run mon-ping -c 1 8.8.8.8` exécute `ping -c 1 8.8.8.8` (seul `CMD` est remplacé).

> [!warning] Point de vigilance : préfère toujours la forme JSON (*exec form*)
> Écris `CMD ["apache2-foreground"]` plutôt que `CMD apache2-foreground`.
> Sans crochets (*shell form*), Docker lance `/bin/sh -c apache2-foreground`, ce qui fait que `/bin/sh` devient le PID 1 et **ne transmet pas correctement le signal `SIGTERM`** lors d'un `docker stop` (le conteneur attend alors 10 secondes avant d'être tué brutalement).

---

## Le système de couches (*layers*) et l'optimisation du cache

C'est le concept le plus important pour écrire des `Dockerfile` rapides et efficaces.

Chaque instruction `FROM`, `RUN`, `COPY` crée une **couche immuable** mise en cache par Docker. Lors du prochain `docker build` :
- Si une instruction et les fichiers qu'elle copie **n'ont pas changé**, Docker réutilise le cache instantanément (`CACHED`).
- Dès qu'une couche change, **elle-même et TOUTES les couches suivantes** sont invalidées et reconstruites !

### Règle d'or : du moins changeant au plus changeant

**Mauvaise pratique** (re-télécharge toutes les dépendances Composer à chaque modification d'une ligne PHP) :
```dockerfile
FROM php:8.3-apache
WORKDIR /var/www/html
COPY . .                    # ❌ Invalide le cache dès qu'un seul fichier .php change !
RUN composer install        # ❌ Réexécuté à CHAQUE build !
```

**Bonne pratique** (copier les fichiers de dépendances **avant** le code source) :
```dockerfile
FROM php:8.3-apache
WORKDIR /var/www/html

# 1. Copier UNIQUEMENT les manifests de dépendances (changent rarement)
COPY composer.json composer.lock ./

# 2. Installer les dépendances (mis en cache tant que composer.lock ne bouge pas !)
RUN composer install --no-dev --optimize-autoloader --no-scripts

# 3. Copier le reste du code source en dernier (change souvent)
COPY . .
```

> [!tip] Bonne pratique : regrouper les `RUN apt-get` et nettoyer le cache
> Chaque `RUN` crée une couche. Si tu fais `apt-get install` dans un `RUN` et `rm -rf /var/lib/apt/lists/*` dans un **autre** `RUN`, les fichiers supprimés restent stockés dans la couche précédente ! Enchaîne-les toujours avec `&&` dans un seul `RUN` :
> ```dockerfile
> RUN apt-get update && apt-get install -y --no-install-recommends \
>         git \
>         unzip \
>         libpq-dev \
>     && docker-php-ext-install pdo pdo_pgsql opcache \
>     && rm -rf /var/lib/apt/lists/*
> ```

---

## Le fichier `.dockerignore`

Avant même de lancer le build, le client Docker envoie tout le **contexte de build** (le dossier `.`) au daemon. Sans `.dockerignore`, il envoie aussi `.git/`, `vendor/`, `node_modules/`, les fichiers `.env` locaux et les logs — ce qui ralentit énormément le build et risque de **fuiter des secrets** dans l'image !

Place toujours un `.dockerignore` à côté de ton `Dockerfile` (même syntaxe que `.gitignore`) :

```gitignore
# Contrôle de version et IDE
.git
.gitignore
.vscode
.idea

# Dépendances locales (réinstallées proprement dans l'image)
vendor/
node_modules/

# Fichiers sensibles et cache local
.env
.env.local
var/cache/
var/log/

# Fichiers Docker eux-mêmes
Dockerfile
compose.yaml
compose.override.yaml
README.md
```

---

## Builds Multi-Étapes (*Multi-Stage Builds*)

### Pourquoi ?

Pour compiler une application (Composer, Webpack/Vite, compilateur Go, Cargo pour Rust…), tu as besoin d'outils de build lourds (compilateurs, SDK, Node.js, Git). Mais une fois l'application compilée, **ces outils ne servent plus à rien en production** : ils alourdissent l'image et augmentent la surface d'attaque.

Un **Multi-Stage Build** utilise plusieurs instructions `FROM` dans un même `Dockerfile` :
1. Une étape `builder` (nommée avec `AS builder`) installe les outils et compile l'application.
2. Une étape finale repart d'une image **ultra-légère** et récupère uniquement le résultat compilé via `COPY --from=builder`.

### Exemple 1 : Application PHP / Symfony + Apache (Multi-Stage)

> [!example] Dans tes projets BTS
> Voici comment construire une image de production propre pour un projet comme **SymfonyProject (`my_project`)** ou **eduQuiz**, en récupérant Composer depuis son image officielle et en activant `mod_rewrite` (voir [[00 - Index Apache|Index Apache]]) :

```dockerfile
# ==========================================
# Étape 1 : Installation des dépendances PHP
# ==========================================
FROM composer:2 AS vendor
WORKDIR /app

COPY composer.json composer.lock ./
RUN composer install \
    --no-dev \
    --no-interaction \
    --no-scripts \
    --prefer-dist \
    --optimize-autoloader

# ==========================================
# Étape 2 : Image finale Apache + PHP 8.3
# ==========================================
FROM php:8.3-apache AS prod

# Dépendances système et extensions PHP nécessaires (PostgreSQL / MySQL)
RUN apt-get update && apt-get install -y --no-install-recommends \
        libpq-dev \
        libicu-dev \
    && docker-php-ext-install pdo pdo_pgsql pdo_mysql intl opcache \
    && a2enmod rewrite \
    && rm -rf /var/lib/apt/lists/*

# Pointer le DocumentRoot d'Apache sur /public (standard Symfony)
ENV APACHE_DOCUMENT_ROOT=/var/www/html/public
RUN sed -ri -e 's!/var/www/html!${APACHE_DOCUMENT_ROOT}!g' /etc/apache2/sites-available/*.conf \
    && sed -ri -e 's!/var/www/!${APACHE_DOCUMENT_ROOT}!g' /etc/apache2/apache2.conf /etc/apache2/conf-available/*.conf

WORKDIR /var/www/html

# Copie du code applicatif et du dossier vendor/ issu de l'étape 1
COPY --chown=www-data:www-data . .
COPY --from=vendor --chown=www-data:www-data /app/vendor ./vendor

# Exécution sous l'utilisateur non-root d'Apache
USER www-data

EXPOSE 80
CMD ["apache2-foreground"]
```

Résultat : l'image finale ne contient ni `composer`, ni `git`, ni `unzip` — uniquement Apache, PHP et le code prêt à servir.

### Exemple 2 : API Go ou Rust — de 850 Mo à moins de 15 Mo !

Avec un langage compilé comme **Go** ou **Rust**, le gain d'un multi-stage build est spectaculaire :

```dockerfile
# ==========================================
# Étape 1 : Compilation Go (~850 Mo)
# ==========================================
FROM golang:1.23-alpine AS builder
WORKDIR /src

# Cache des dépendances Go
COPY go.mod go.sum ./
RUN go mod download

# Compilation d'un binaire statique (sans dépendance C)
COPY . .
RUN CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o /out/api ./cmd/api

# ==========================================
# Étape 2 : Image finale minuscule (~10 Mo)
# ==========================================
FROM scratch
# Certificats HTTPS si l'API appelle des services externes
COPY --from=builder /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/
COPY --from=builder /out/api /api

EXPOSE 8080
ENTRYPOINT ["/api"]
```

> [!info] L'image `scratch`
> `FROM scratch` est une image littéralement **vide** (0 octet). Elle ne contient même pas de shell (`/bin/sh`) ! C'est le graal en production pour Go et Rust : taille minuscule (~10 Mo) et surface d'attaque quasi nulle. Pour Rust, le principe est identique avec `FROM rust:1.82-alpine AS builder` + `cargo build --release` puis copie du binaire dans `FROM alpine:3.20` ou `FROM debian:bookworm-slim`.

---

## Construire et tagger une image (`docker build`)

```bash
# Construire l'image à partir du Dockerfile du dossier courant (.)
docker build -t mon-app:1.0 .

# Tagger avec plusieurs versions en même temps
docker build -t mon-app:1.0 -t mon-app:latest .

# Spécifier un Dockerfile alternatif (ex. Dockerfile.prod) et passer un ARG
docker build -f Dockerfile.prod --build-arg APP_ENV=prod -t mon-app:1.0 .

# Forcer une reconstruction complète sans utiliser le cache
docker build --no-cache -t mon-app:1.0 .

# Cibler uniquement une étape précise d'un multi-stage build (ex. pour le debug)
docker build --target vendor -t mon-app:vendor-debug .
```

> [!warning] Point de vigilance : n'oublie pas le point `.` à la fin !
> Le `.` final dans `docker build -t mon-app:1.0 .` indique le **contexte de build** (le répertoire contenant les fichiers accessibles aux instructions `COPY`). L'oublier provoque immédiatement une erreur `requires exactly 1 argument`.

---

## Liens connexes

- [[00 - Index Docker|Index Docker]] — Retour à l'index du cours Docker
- [[Docker - Concepts, Images, Conteneurs et Commandes]] — Fiche précédente : images, conteneurs et CLI
- [[Docker - Volumes, Réseaux et Docker Compose]] — Fiche suivante : persistance, réseaux et multi-conteneurs
- [[00 - Index Apache|Index Apache]] — Configuration `VirtualHost`, `DocumentRoot` et `mod_rewrite`
- [[PHP - Introduction à Symfony]] — Structure d'un projet Symfony (`public/`, `vendor/`, `composer.json`)
- [[00 - Accueil]] — Retour à l'accueil de l'encyclopédie

> [!nav] Continuer la lecture
> [[Docker - Concepts, Images, Conteneurs et Commandes|← Concepts & Commandes]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[Docker - Volumes, Réseaux et Docker Compose|Volumes, Réseaux & Compose →]]
