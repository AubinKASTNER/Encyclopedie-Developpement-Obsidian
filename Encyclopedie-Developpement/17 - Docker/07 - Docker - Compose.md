---
langage: Docker
categorie: Architecture & Orchestration
niveau: Intermédiaire
tags:
  - docker
  - docker-compose
  - yaml
  - orchestration
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[06 - Docker - Réseaux|← Réseaux]] [[08 - Docker - Sécurité|Sécurité →]]

# 🎼 Docker — Docker Compose (`compose.yaml`)

> [!info] Pourquoi du comment
> Lancer 3 ou 4 conteneurs à la main avec des commandes `docker run` de 8 lignes est vite ingérable. **Docker Compose** te permet de décrire toute l'architecture de ton application dans un fichier **YAML** (`compose.yaml`, voir [[00 - Index YAML|Index YAML]]) et de tout piloter en une seule commande.

---

## 1. Décryptage de ton vrai projet BTS : `SymfonyProject/my_project`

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

## 2. Exemple complet : stack PHP / Apache + MariaDB + phpMyAdmin (`eduQuiz`)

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

## 3. Les commandes Docker Compose indispensables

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

> [!nav] Continuer la lecture
> [[06 - Docker - Réseaux|← Réseaux]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[08 - Docker - Sécurité|Sécurité →]]
