---
langage: Docker
categorie: Architecture & Orchestration
niveau: Intermédiaire
tags:
  - docker
  - volumes
  - persistance
  - bind-mount
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[04 - Docker - Multi-Stage|← Multi-Stage]] [[06 - Docker - Réseaux|Réseaux →]]

# 💾 Docker — Volumes et Persistance des Données

> [!info] Pourquoi du comment : un conteneur est éphémère !
> Par défaut, tout ce qui est écrit à l'intérieur d'un conteneur (une table créée dans PostgreSQL, un fichier uploadé par un utilisateur, un log) est stocké dans sa **couche inscriptible temporaire**. Dès que tu exécutes `docker rm`, **toutes ces données disparaissent définitivement** !
>
> Les **Volumes** permettent de faire sortir les données du cycle de vie éphémère du conteneur.

---

## 1. Volumes nommés vs Bind Mounts

Docker propose deux mécanismes principaux pour persister ou partager des données :

| Critère | Volume nommé (*Named Volume*) | Bind Mount (montage de dossier hôte) |
| :--- | :--- | :--- |
| **Géré par** | Docker lui-même (`/var/lib/docker/volumes/`) | Toi (un chemin précis de ton PC, ex. `./src`) |
| **Cas d'usage idéal** | **Bases de données** (PostgreSQL, MariaDB), fichiers persistants en production | **Développement local** (modifier le code sur ton IDE et voir le résultat instantanément dans le conteneur) |
| **Performances (Windows/WSL)** | Excellentes (stocké dans le filesystem Linux) | Bonnes si le projet est dans WSL (`/var/www/html`), plus lentes sur `/mnt/c/` |
| **Syntaxes** | `-v database_data:/var/lib/postgresql/data` | `-v ./src:/var/www/html` |

---

## 2. Exemples en ligne de commande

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

> [!nav] Continuer la lecture
> [[04 - Docker - Multi-Stage|← Multi-Stage]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[06 - Docker - Réseaux|Réseaux →]]
