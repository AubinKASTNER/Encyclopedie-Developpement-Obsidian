---
langage: Docker
categorie: Fondamentaux
niveau: Fondamental
tags:
  - docker
  - cli
  - commandes
  - conteneurs
  - images
projets_bts:
  - SymfonyProject (my_project)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[01 - Docker - Concepts|← Concepts]] [[03 - Docker - Dockerfile|Dockerfile →]]

# ⌨️ Docker — Commandes CLI Essentielles

> [!info] Pourquoi du comment
> Que tu sois en développement local ou en train d'intervenir sur un serveur Linux, tout passe par la CLI `docker`. Savoir lancer, inspecter, ouvrir un shell dans un conteneur et nettoyer son disque te rend immédiatement autonome.

---

## 1. Lancer un conteneur (`docker run`)

La commande la plus riche de Docker. Elle combine `docker pull` (si l'image n'est pas en local) + `docker create` + `docker start`.

```bash
# Exemple complet : lancer un serveur Nginx accessible sur http://localhost:8080
docker run -d \
  --name mon-nginx \
  -p 8080:80 \
  -e TZ=Europe/Paris \
  nginx:1.27-alpine
```

Décryptage des options les plus utilisées :

| Option | Signification | Exemple |
| :--- | :--- | :--- |
| `-d` (`--detach`) | Lance le conteneur **en arrière-plan** (rend la main au terminal) | `docker run -d nginx` |
| `-p HOTE:CONTENEUR` | Publie un port du conteneur sur la machine hôte | `-p 8080:80` (ton port 8080 → port 80 du conteneur) |
| `--name NOM` | Donne un nom lisible au conteneur (sinon Docker invente un nom aléatoire) | `--name bdd-eduquiz` |
| `-e CLE=VALEUR` | Injecte une **variable d'environnement** dans le conteneur | `-e POSTGRES_PASSWORD=secret` |
| `--rm` | **Supprime automatiquement** le conteneur dès qu'il s'arrête (idéal pour les tests) | `docker run --rm -it python:3.12-slim bash` |
| `-it` | Combine `-i` (entrée standard ouverte) et `-t` (pseudo-terminal) pour un mode **interactif** | `docker run -it ubuntu:24.04 bash` |

---

## 2. Observer et inspecter (`ps`, `logs`, `exec`)

```bash
# Lister uniquement les conteneurs en cours d'exécution
docker ps

# Lister TOUS les conteneurs (y compris ceux arrêtés/crashés)
docker ps -a

# Consulter les journaux (stdout/stderr) d'un conteneur
docker logs mon-nginx

# Suivre les logs en temps réel (Ctrl+C pour quitter sans arrêter le conteneur)
docker logs -f --tail 50 mon-nginx

# Ouvrir un terminal bash (ou sh sur Alpine) DANS un conteneur qui tourne
docker exec -it mon-nginx sh
```

> [!warning] Point de vigilance : `bash` vs `sh` sur les images Alpine
> Les images basées sur **Alpine Linux** (comme `postgres:16-alpine` ou `nginx:1.27-alpine`) n'embarquent pas `bash` par défaut pour rester minuscules. Si `docker exec -it mon-conteneur bash` renvoie `executable file not found`, utilise simplement **`sh`** :
> ```bash
> docker exec -it mon-nginx sh
> ```

---

## 3. Gérer le cycle de vie (`stop`, `start`, `restart`, `rm`)

```bash
# Arrêter proprement un conteneur (envoie SIGTERM, puis SIGKILL après 10s)
docker stop mon-nginx

# Redémarrer un conteneur arrêté (conserve ses paramètres de création)
docker start mon-nginx

# Redémarrer à chaud
docker restart mon-nginx

# Supprimer un conteneur arrêté
docker rm mon-nginx

# Forcer l'arrêt ET la suppression en une commande
docker rm -f mon-nginx
```

---

## 4. Gérer les images et nettoyer le disque (`images`, `pull`, `rmi`, `system prune`)

```bash
# Télécharger une image sans la lancer
docker pull php:8.3-apache

# Lister les images présentes localement
docker images

# Supprimer une image locale (aucun conteneur ne doit l'utiliser)
docker rmi nginx:1.27-alpine

# Vérifier l'espace disque consommé par Docker (images, conteneurs, volumes, cache)
docker system df

# Nettoyer les conteneurs arrêtés, réseaux inutilisés et images orphelines (<none>)
docker system prune

# Nettoyage plus poussé (supprime aussi les images non utilisées par un conteneur actif)
docker system prune -a
```

> [!tip] Bonne pratique : garder un environnement propre
> En développement, on lance souvent des conteneurs jetables pour tester une commande ou une version de PHP/Python. Prends l'habitude d'ajouter `--rm` dès qu'un conteneur est temporaire :
> ```bash
> docker run --rm php:8.3-cli php -v
> ```
> Ton `docker ps -a` restera propre et tu n'accumuleras pas des dizaines de conteneurs morts.

---

> [!nav] Continuer la lecture
> [[01 - Docker - Concepts|← Concepts]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[03 - Docker - Dockerfile|Dockerfile →]]
