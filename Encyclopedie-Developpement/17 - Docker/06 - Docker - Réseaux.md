---
langage: Docker
categorie: Architecture & Orchestration
niveau: Intermédiaire
tags:
  - docker
  - reseaux
  - bridge
  - dns
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[05 - Docker - Volumes|← Volumes]] [[07 - Docker - Compose|Compose →]]

# 🌐 Docker — Réseaux et DNS Interne

> [!info] Pourquoi du comment
> Une vraie application web n'est jamais un seul conteneur : c'est une **stack** (serveur web PHP/Apache + base de données MariaDB/PostgreSQL + outil de mail + admin BDD) dont les conteneurs doivent **communiquer entre eux** de façon fiable et isolée.

---

## 1. Le réseau `bridge` personnalisé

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

---

## 2. La magie de la résolution DNS automatique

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

> [!nav] Continuer la lecture
> [[05 - Docker - Volumes|← Volumes]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[07 - Docker - Compose|Compose →]]
