---
langage: Docker
categorie: Architecture & Orchestration
niveau: Intermédiaire
tags:
  - docker
  - volumes
  - reseaux
  - docker-compose
  - yaml
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[Docker - Dockerfile et Construction d'Images|← Dockerfile]] [[Docker - Sécurité, Débogage et Bonnes Pratiques Production|Sécurité & Production →]]

# Docker — Volumes, Réseaux et Docker Compose

## Le pourquoi du comment : un conteneur est éphémère !

> [!info] Pourquoi du comment
> Par défaut, tout ce qui est écrit à l'intérieur d'un conteneur (une table créée dans PostgreSQL, un fichier uploadé par un utilisateur, un log) est stocké dans sa **couche inscriptible temporaire**. Dès que tu exécutes `docker rm`, **toutes ces données disparaissent définitivement** !
>
> De plus, une vraie application web n'est jamais un seul conteneur : c'est une **stack** (serveur web PHP/Apache + base de données MariaDB/PostgreSQL + outil de mail + admin BDD) dont les conteneurs doivent **communiquer entre eux** de façon fiable.
>
> C'est précisément le rôle de trois piliers : les **Volumes**, les **Réseaux** et **Docker Compose**.

---

## 1. La persistance : Volumes nommés vs Bind Mounts

Docker propose deux mécanismes principaux pour faire sortir les données du cycle de vie éphémère du conteneur :

| Critère | Volume nommé (*Named Volume*) | Bind Mount (montage de dossier hôte) |
| :--- | :--- | :--- |
| **Géré par** | Docker lui-même (`/var/lib/docker/volumes/`) | Toi (un chemin précis de ton PC, ex. `./src`) |
| **Cas d'usage idéal** | **Bases de données** (PostgreSQL, MariaDB), fichiers persistants en production | **Développement local** (modifier le code sur ton IDE et voir le résultat instantanément dans le conteneur) |
| **Performances (Windows/WSL)** | Excellentes (stocké dans le filesystem Linux) | Bonnes si le projet est dans WSL (`/var/www/html`), plus lentes sur `/mnt/c/` |
| **Syntaxes** | `-v database_data:/var/lib/postgresql/data` | `-v ./src:/var/www/html` |

### Exemples en ligne de commande

```bash
# 1. Volume nommé : les données PostgreSQL survivent à la suppression du conteneur
docker volume create pg_data
docker run -d --name ma-bdd \
  -e POSTGRES_PASSWORD=secret \
  -v pg_data:/var/lib/postgresql/data \
  postgres:16-alpine

# 2. Bind Mount : ton dossier local ./public est synchronisé en temps réel avec Nginx
docker run -d --name site-dev \
  -p 8080:80 \
  -v "$(pwd)/public:/usr/share/nginx/html:ro" \
  nginx:1.27-alpine
```
*(L'option `:ro` signifie **read-only** : le conteneur peut lire tes fichiers mais ne peut pas les modifier ; `:rw` signifie **read-write**, c'est la valeur par défaut.)*

---

## 2. Les Réseaux Docker et le DNS interne

Quand tu lances deux conteneurs isolés sur le réseau `bridge` par défaut, ils ne peuvent pas se joindre par leur nom — et leurs adresses IP (`172.17.0.2`, `172.17.0.3`…) changent à chaque redémarrage.

La solution : créer un **réseau `bridge` personnalisé** (ce que **Docker Compose fait automatiquement** pour chaque projet !).

```mermaid
flowchart LR
    HOST["Navigateur Hôte (localhost:8080)"] -->|Port publié 8080:80| WEB["Conteneur web (Apache/PHP)"]
    subgraph NET["Réseau bridge privé (eduquiz_net)"]
        WEB -->|"DNS interne : db:3306"| DB["Conteneur db (MariaDB)"]
        PMA["Conteneur phpmyadmin"] -->|"DNS interne : db:3306"| DB
    end
```

### La magie de la résolution DNS automatique

Sur un réseau `bridge` personnalisé (ou créé par Docker Compose), Docker fournit un **serveur DNS interne** :
- Chaque conteneur est joignable **par son nom de service** !
- Ton code PHP/PDO ou Symfony n'utilise plus `127.0.0.1` ni `localhost` pour joindre la base de données, mais le **nom du service** (ex. `database:5432` ou `db:3306`).
- La base de données n'a même plus besoin d'exposer son port sur l'hôte en production : elle reste totalement isolée sur le réseau privé !

```bash
# Créer un réseau bridge privé manuellement
docker network create mon-reseau

# Connecter deux conteneurs sur ce réseau
docker run -d --name db --network mon-reseau -e MARIADB_ROOT_PASSWORD=secret mariadb:11
docker run -d --name web --network mon-reseau -p 8080:80 mon-app-php:1.0
# Depuis "web", le nom d'hôte "db" résout automatiquement vers l'IP du conteneur MariaDB !
```

> [!warning] Point de vigilance : le piège classique du `localhost` dans un conteneur
> Dans un conteneur PHP, `localhost` (ou `127.0.0.1`) désigne **le conteneur PHP lui-même**, PAS la base de données qui tourne dans un autre conteneur !
> Si tu obtiens `SQLSTATE[HY000] [2002] Connection refused` en PDO (voir [[PHP - Connexion Base de Données (PDO et mysqli)]]), vérifie que ton DSN utilise bien `host=db` (ou `host=database`) et non `host=localhost`.

---

## 3. Docker Compose : orchestrer une stack complète en YAML

Lancer 3 ou 4 conteneurs à la main avec des commandes `docker run` de 8 lignes est vite ingérable. **Docker Compose** te permet de décrire toute l'architecture de ton application dans un fichier **YAML** (`compose.yaml`, voir [[00 - Index YAML|Index YAML]] et [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)]]) et de tout piloter en une seule commande.

### Décryptage de ton vrai projet BTS : `SymfonyProject/my_project`

> [!example] Dans tes projets BTS
> Voici le contenu réel de ton fichier `/var/www/html/SymfonyProject/my_project/compose.yaml`, généré par Symfony Flex pour le bundle Doctrine :
>
> ```yaml
> services:
> ###> doctrine/doctrine-bundle ###
>   database:
>     image: postgres:${POSTGRES_VERSION:-16}-alpine
>     environment:
>       POSTGRES_DB: ${POSTGRES_DB:-app}
>       # You should definitely change the password in production
>       POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-!ChangeMe!}
>       POSTGRES_USER: ${POSTGRES_USER:-app}
>     healthcheck:
>       test: ["CMD", "pg_isready", "-d", "${POSTGRES_DB:-app}", "-U", "${POSTGRES_USER:-app}"]
>       timeout: 5s
>       retries: 5
>       start_period: 60s
>     volumes:
>       - database_data:/var/lib/postgresql/data:rw
>       # You may use a bind-mounted host directory instead, so that it is harder to accidentally remove the volume and lose all your data!
>       # - ./docker/db/data:/var/lib/postgresql/data:rw
> ###< doctrine/doctrine-bundle ###
>
> volumes:
> ###> doctrine/doctrine-bundle ###
>   database_data:
> ###< doctrine/doctrine-bundle ###
> ```
>
> Et voici ton fichier compagnon `/var/www/html/SymfonyProject/my_project/compose.override.yaml` :
>
> ```yaml
> services:
> ###> doctrine/doctrine-bundle ###
>   database:
>     ports:
>       - "5432"
> ###< doctrine/doctrine-bundle ###
>
> ###> symfony/mailer ###
>   mailer:
>     image: axllent/mailpit
>     ports:
>       - "1025"
>       - "8025"
>     environment:
>       MP_SMTP_AUTH_ACCEPT_ANY: 1
>       MP_SMTP_AUTH_ALLOW_INSECURE: 1
> ###< symfony/mailer ###
> ```

Analysons toutes les bonnes pratiques déjà présentes dans ces deux fichiers :

1. **Variables avec valeurs par défaut (`${VAR:-defaut}`)** : `${POSTGRES_VERSION:-16}` utilise la variable `POSTGRES_VERSION` du fichier `.env` si elle existe, sinon `16`.
2. **`healthcheck` (`pg_isready`)** : un conteneur peut être `Running` alors que PostgreSQL est encore en train d'initialiser ses tables. Le `healthcheck` vérifie régulièrement que la BDD accepte réellement les connexions SQL (avec 5 tentatives de 5s max, et une période de grâce `start_period: 60s` au premier démarrage).
3. **Volume nommé `database_data`** : déclaré en bas dans la section `volumes:` et monté sur `/var/lib/postgresql/data:rw` pour ne jamais perdre tes données Symfony.
4. **Séparation `compose.yaml` + `compose.override.yaml`** :
   - Docker Compose fusionne **automatiquement** `compose.override.yaml` par-dessus `compose.yaml` quand tu lances `docker compose up`.
   - `compose.yaml` contient la base commune (dev + prod).
   - `compose.override.yaml` ajoute ce qui ne concerne **que le développement local** : ouverture du port `5432` (avec un port hôte aléatoire attribué par Docker pour éviter les conflits entre projets) et ajout du service `mailer` (**Mailpit** : serveur SMTP factice sur le port `1025` + interface web sur le port `8025` pour lire les e-mails envoyés par Symfony sans rien envoyer sur Internet).

---

### Exemple complet : conteneuriser une stack PHP / Apache + MariaDB + phpMyAdmin (`eduQuiz`)

Voici un `compose.yaml` complet et prêt à l'emploi pour un projet PHP/SQL classique comme **eduQuiz** :

```yaml
services:
  # 1. Serveur Web Apache + PHP (construit depuis ton Dockerfile local)
  web:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: eduquiz_web
    ports:
      - "8080:80"
    volumes:
      # Bind mount en dev : modifie ton PHP localement, rafraîchis le navigateur !
      - ./:/var/www/html
    environment:
      DB_HOST: db
      DB_NAME: ${DB_NAME:-eduquiz}
      DB_USER: ${DB_USER:-eduquiz_user}
      DB_PASSWORD: ${DB_PASSWORD:-secret_dev}
    depends_on:
      db:
        condition: service_healthy
    networks:
      - eduquiz_net

  # 2. Base de données MariaDB
  db:
    image: mariadb:11.4
    container_name: eduquiz_db
    restart: unless-stopped
    environment:
      MARIADB_ROOT_PASSWORD: ${DB_ROOT_PASSWORD:-root_dev}
      MARIADB_DATABASE: ${DB_NAME:-eduquiz}
      MARIADB_USER: ${DB_USER:-eduquiz_user}
      MARIADB_PASSWORD: ${DB_PASSWORD:-secret_dev}
    volumes:
      # Volume nommé pour persister les données SQL
      - mariadb_data:/var/lib/mysql
      # Script SQL d'initialisation exécuté automatiquement au 1er démarrage
      - ./sql/init_eduquiz.sql:/docker-entrypoint-initdb.d/init.sql:ro
    healthcheck:
      test: ["CMD", "healthcheck.sh", "--connect", "--innodb_initialized"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - eduquiz_net

  # 3. Interface d'administration phpMyAdmin (accessible sur http://localhost:8081)
  phpmyadmin:
    image: phpmyadmin:5.2-apache
    container_name: eduquiz_pma
    ports:
      - "8081:80"
    environment:
      PMA_HOST: db
      PMA_PORT: 3306
    depends_on:
      db:
        condition: service_healthy
    networks:
      - eduquiz_net

volumes:
  mariadb_data:

networks:
  eduquiz_net:
    driver: bridge
```

> [!tip] `depends_on` + `condition: service_healthy`
> Un simple `depends_on: [db]` attend seulement que le conteneur `db` soit *démarré*, pas que MariaDB soit prêt à recevoir des requêtes SQL. Combiner `depends_on` avec `condition: service_healthy` et un `healthcheck` garantit que `web` et `phpmyadmin` ne démarrent qu'une fois la base réellement opérationnelle !

---

## Les commandes Docker Compose indispensables

Depuis le dossier contenant `compose.yaml` :

```bash
# Construire les images si nécessaire et démarrer toute la stack en arrière-plan
docker compose up -d --build

# Voir l'état des services et les ports publiés (pratique pour les ports aléatoires de compose.override.yaml !)
docker compose ps

# Suivre les logs de tous les services (ou d'un seul service)
docker compose logs -f
docker compose logs -f database

# Exécuter une commande dans un service (ex. client psql, migrations Symfony)
docker compose exec database psql -U app -d app
docker compose exec web php bin/console doctrine:migrations:migrate

# Arrêter et supprimer les conteneurs + le réseau (CONSERVE les volumes de données)
docker compose down

# Arrêter ET supprimer les volumes (⚠️ EFFACE LA BASE DE DONNÉES — utile pour repartir à zéro en dev)
docker compose down -v

# Afficher la configuration finale après fusion de compose.yaml + compose.override.yaml + .env
docker compose config
```

> [!warning] Point de vigilance : `docker compose` (V2) vs `docker-compose` (V1)
> Utilise toujours **`docker compose`** (avec un espace) : c'est le plugin officiel Compose V2 intégré à Docker CLI. L'ancien binaire `docker-compose` (avec un tiret) est obsolète et n'est plus maintenu.

---

## Liens connexes

- [[00 - Index Docker|Index Docker]] — Retour à l'index du cours Docker
- [[Docker - Dockerfile et Construction d'Images]] — Fiche précédente : construire ses propres images
- [[Docker - Sécurité, Débogage et Bonnes Pratiques Production]] — Fiche suivante : sécuriser et déboguer en production
- [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)]] — Approfondir la syntaxe YAML utilisée dans Compose
- [[PHP - Introduction à Symfony]] — Projet `SymfonyProject/my_project`
- [[PHP - Connexion Base de Données (PDO et mysqli)]] — Connexion PHP vers un conteneur MariaDB/PostgreSQL
- [[00 - Index SQL|Index SQL]] — Requêtes et administration des bases de données
- [[00 - Accueil]] — Retour à l'accueil de l'encyclopédie

> [!nav] Continuer la lecture
> [[Docker - Dockerfile et Construction d'Images|← Dockerfile]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[Docker - Sécurité, Débogage et Bonnes Pratiques Production|Sécurité & Production →]]
