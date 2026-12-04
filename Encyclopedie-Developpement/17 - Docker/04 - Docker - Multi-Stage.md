---
langage: Docker
categorie: Construction d'images
niveau: Intermédiaire
tags:
  - docker
  - dockerfile
  - multi-stage
  - build
  - optimisation
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[03 - Docker - Dockerfile|← Dockerfile]] [[05 - Docker - Volumes|Volumes →]]

# 🏗️ Docker — Builds Multi-Étapes (*Multi-Stage Builds*)

> [!info] Pourquoi du comment
> Pour compiler une application (Composer, Webpack/Vite, compilateur Go, Cargo pour Rust…), tu as besoin d'outils de build lourds (compilateurs, SDK, Node.js, Git). Mais une fois l'application compilée, **ces outils ne servent plus à rien en production** : ils alourdissent l'image et augmentent la surface d'attaque.
>
> Un **Multi-Stage Build** utilise plusieurs instructions `FROM` dans un même `Dockerfile` :
> 1. Une étape `builder` (nommée avec `AS builder`) installe les outils et compile l'application.
> 2. Une étape finale repart d'une image **ultra-légère** et récupère uniquement le résultat compilé via `COPY --from=builder`.

---

## 1. Exemple 1 : Application PHP / Symfony + Apache (Multi-Stage)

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

---

## 2. Exemple 2 : API Go ou Rust — de 850 Mo à moins de 15 Mo !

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

## 3. Cibler une étape précise au build (`--target`)

Tu peux demander à Docker de s'arrêter à une étape précise (très pratique pour déboguer ou lancer une image de développement) :

```bash
# Cibler uniquement l'étape "vendor" d'un multi-stage build
docker build --target vendor -t mon-app:vendor-debug .
```

---

> [!nav] Continuer la lecture
> [[03 - Docker - Dockerfile|← Dockerfile]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[05 - Docker - Volumes|Volumes →]]
