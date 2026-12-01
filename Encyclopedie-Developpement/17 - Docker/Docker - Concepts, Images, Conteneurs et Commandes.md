---
langage: Docker
categorie: Fondamentaux
niveau: Fondamental
tags:
  - docker
  - conteneurs
  - images
  - cli
  - virtualisation
projets_bts:
  - SymfonyProject (my_project)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index Docker|← Index Docker]] [[Docker - Dockerfile et Construction d'Images|Dockerfile →]]

# Docker — Concepts, Images, Conteneurs et Commandes

## Le pourquoi du comment : la fin du « ça marche sur ma machine »

> [!info] Pourquoi du comment
> Avant Docker, déployer une application web (par exemple un projet PHP/Symfony + PostgreSQL + Apache) ressemblait à un parcours du combattant : PHP 8.3 sur ton poste, PHP 8.1 sur le serveur, une extension `pdo_pgsql` manquante, un conflit de versions de bibliothèques système… D'où la phrase célèbre : **« Pourtant, ça marche sur ma machine ! »**.
>
> **Docker** résout ce problème en empaquetant **l'application ET tout son environnement d'exécution** (interpréteur, bibliothèques, binaires, variables de configuration) dans un artefact standardisé appelé **image**, exécuté de façon isolée dans un **conteneur**. Si le conteneur tourne sur ton PC, il tournera à l'identique en recette et en production.

---

## Conteneur vs Machine Virtuelle (VM)

On confond souvent les conteneurs avec des machines virtuelles (VirtualBox, VMware, Proxmox). Pourtant, leur architecture est fondamentalement différente :

- Une **Machine Virtuelle (VM)** virtualise **tout le matériel** via un hyperviseur et fait tourner un **système d'exploitation complet** (son propre noyau Linux ou Windows, ses pilotes, ses services). C'est très isolé, mais lourd (plusieurs Go de RAM et de disque, démarrage en dizaines de secondes).
- Un **Conteneur Docker** ne virtualise pas le matériel : il **partage le noyau Linux de la machine hôte** ! L'isolation est assurée directement par deux mécanismes natifs du noyau Linux (voir [[Linux - Fonctionnement, Noyau, Shell et Arborescence FHS]]) :
  - **`namespaces`** : isolent ce que le processus *voit* (son propre arbre de processus PID, son propre réseau, son propre système de fichiers, son propre hostname).
  - **`cgroups` (Control Groups)** : limitent ce que le processus *consomme* (CPU, mémoire RAM, bande passante disque).

| Critère | Machine Virtuelle (VM) | Conteneur Docker |
| :--- | :--- | :--- |
| **Noyau OS** | Un noyau complet par VM (Guest OS) | **Partage le noyau Linux de l'hôte** |
| **Temps de démarrage** | 20 à 60 secondes | **Quelques millisecondes à 2 secondes** |
| **Poids sur le disque** | Plusieurs Go (5 à 30 Go) | **Quelques Mo à quelques centaines de Mo** |
| **Consommation RAM** | Élevée (OS complet en mémoire) | **Minimale** (uniquement le processus applicatif) |
| **Portabilité** | Lourde (images disque `.vmdk`, `.qcow2`) | **Excellente** (image OCI versionnée) |
| **Isolation sécurité** | Très forte (isolation matérielle) | Forte (isolation noyau, à durcir en prod) |

> [!tip] Et sur Windows / macOS ?
> Comme Docker repose sur le noyau Linux, **Docker Desktop** sur Windows s'appuie sur **WSL 2** (Windows Subsystem for Linux), qui exécute un véritable noyau Linux léger en arrière-plan pour héberger tes conteneurs.

---

## Architecture de Docker : CLI, Daemon et Registry

Docker fonctionne selon une architecture **client-serveur** composée de trois briques principales :

```mermaid
flowchart LR
    CLI["Docker CLI (docker run, build, pull)"] -->|API REST via socket Unix| DAEMON["Docker Daemon (dockerd)"]
    DAEMON -->|Télécharge / Pousse| REG["Registry (Docker Hub, GHCR)"]
    DAEMON -->|Stocke| IMG["Images locales"]
    DAEMON -->|Exécute| CONT["Conteneurs actifs"]
```

1. **Docker CLI (`docker`)** : l'outil en ligne de commande que tu tapes dans ton terminal. Il ne fait aucun travail lourd lui-même : il envoie des requêtes HTTP au daemon via le socket `/var/run/docker.sock`.
2. **Docker Daemon (`dockerd`)** : le service qui tourne en arrière-plan sur l'hôte. Il télécharge les images, construit les `Dockerfile`, crée/démarre/arrête les conteneurs et gère les réseaux et volumes.
3. **Docker Registry** : un entrepôt distant qui stocke et distribue des images. Le plus connu est **Docker Hub** (`hub.docker.com`), utilisé par défaut quand tu ne précises pas d'adresse de registre (ex. `postgres:16-alpine`), mais il en existe d'autres comme **GitHub Container Registry** (`ghcr.io`) ou **GitLab Registry**.

---

## Image vs Conteneur : la différence fondamentale

Si tu connais la programmation orientée objet (C#, PHP, Python), l'analogie est immédiate :

- **Une Image** = une **Classe** (le moule, le plan de construction). Elle est **immuable** (en lecture seule) et constituée d'un empilement de **couches (*layers*)** contenant l'OS minimal, les dépendances et le code.
- **Un Conteneur** = une **Instance** (un objet vivant créé à partir de la classe). Quand tu lances un conteneur, Docker ajoute une fine **couche inscriptible (*writable layer*)** au-dessus de l'image. Tu peux lancer 10 conteneurs identiques à partir d'une seule image !

### Nommage complet d'une image

Une image s'identifie sous la forme :
`[registre/][utilisateur/]nom-image[:tag]`

- `postgres:16-alpine` → registre par défaut (`docker.io`), image officielle (`library/`), nom `postgres`, tag `16-alpine`.
- `axllent/mailpit` → image communautaire de l'utilisateur `axllent`, nom `mailpit`, tag implicite `:latest`.

> [!example] Dans tes projets BTS
> Dans ton projet `/var/www/html/SymfonyProject/my_project/compose.yaml`, Symfony utilise l'image officielle `postgres:16-alpine` (PostgreSQL 16 basé sur Alpine Linux, léger et rapide) et, dans `compose.override.yaml`, l'image communautaire `axllent/mailpit` pour intercepter les e-mails de développement.

---

## Cycle de vie d'un conteneur

Un conteneur passe par plusieurs états bien précis au fil de sa vie :

```mermaid
flowchart LR
    IMG["Image"] -->|docker create| CREATED["Created"]
    CREATED -->|docker start| RUNNING["Running"]
    IMG -->|docker run| RUNNING
    RUNNING -->|docker pause| PAUSED["Paused"]
    PAUSED -->|docker unpause| RUNNING
    RUNNING -->|docker stop / kill| STOPPED["Exited (Stopped)"]
    STOPPED -->|docker start| RUNNING
    STOPPED -->|docker rm| DELETED["Supprimé"]
```

Un point capital à comprendre : **un conteneur vit tant que son processus principal (PID 1) est vivant**. Dès que le processus principal se termine (par exemple un script Python qui finit son exécution, ou Apache qui crashe), le conteneur passe immédiatement à l'état `Exited`.

---

## Les commandes indispensables au quotidien

### 1. Lancer un conteneur (`docker run`)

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

### 2. Observer et inspecter (`ps`, `logs`, `exec`)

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

### 3. Gérer le cycle de vie (`stop`, `start`, `restart`, `rm`)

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

### 4. Gérer les images et nettoyer le disque (`images`, `pull`, `rmi`, `system prune`)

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

## Liens connexes

- [[00 - Index Docker|Index Docker]] — Retour à l'index du cours Docker
- [[Docker - Dockerfile et Construction d'Images]] — Fiche suivante : créer tes propres images sur mesure
- [[Linux - Fonctionnement, Noyau, Shell et Arborescence FHS]] — Comprendre le noyau Linux sur lequel repose Docker
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] — Ports TCP, services et administration système
- [[00 - Accueil]] — Retour à l'accueil de l'encyclopédie

> [!nav] Continuer la lecture
> [[00 - Index Docker|← Index Docker]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[Docker - Dockerfile et Construction d'Images|Dockerfile →]]
