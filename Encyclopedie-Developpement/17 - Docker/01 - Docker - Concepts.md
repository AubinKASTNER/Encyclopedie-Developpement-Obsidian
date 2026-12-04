---
langage: Docker
categorie: Fondamentaux
niveau: Fondamental
tags:
  - docker
  - conteneurs
  - images
  - virtualisation
  - architecture
projets_bts:
  - SymfonyProject (my_project)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index Docker|← Index Docker]] [[02 - Docker - Commandes|Commandes →]]

# 🐳 Docker — Concepts, Images et Conteneurs

> [!info] Pourquoi du comment : la fin du « ça marche sur ma machine »
> Avant Docker, déployer une application web (par exemple un projet PHP/Symfony + PostgreSQL + Apache) ressemblait à un parcours du combattant : PHP 8.3 sur ton poste, PHP 8.1 sur le serveur, une extension `pdo_pgsql` manquante, un conflit de versions de bibliothèques système… D'où la phrase célèbre : **« Pourtant, ça marche sur ma machine ! »**.
>
> **Docker** résout ce problème en empaquetant **l'application ET tout son environnement d'exécution** (interpréteur, bibliothèques, binaires, variables de configuration) dans un artefact standardisé appelé **image**, exécuté de façon isolée dans un **conteneur**. Si le conteneur tourne sur ton PC, il tournera à l'identique en recette et en production.

---

## 1. Conteneur vs Machine Virtuelle (VM)

On confond souvent les conteneurs avec des machines virtuelles (VirtualBox, VMware, Proxmox). Pourtant, leur architecture est fondamentalement différente :

- Une **Machine Virtuelle (VM)** virtualise **tout le matériel** via un hyperviseur et fait tourner un **système d'exploitation complet** (son propre noyau Linux ou Windows, ses pilotes, ses services). C'est très isolé, mais lourd (plusieurs Go de RAM et de disque, démarrage en dizaines de secondes).
- Un **Conteneur Docker** ne virtualise pas le matériel : il **partage le noyau Linux de la machine hôte** ! L'isolation est assurée directement par deux mécanismes natifs du noyau Linux (voir [[01 - Linux - Noyau et FHS]]) :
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

## 2. Architecture de Docker : CLI, Daemon et Registry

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

## 3. Image vs Conteneur : la différence fondamentale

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

## 4. Cycle de vie d'un conteneur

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

> [!nav] Continuer la lecture
> [[00 - Index Docker|← Index Docker]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[02 - Docker - Commandes|Commandes →]]
