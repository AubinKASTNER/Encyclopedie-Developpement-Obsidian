---
langage: Docker
categorie: Index
niveau: Fondamental
tags:
  - docker
  - conteneurs
  - devops
  - index
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🐳 Docker — Index du cours complet

> [!info] Pourquoi du comment
> **Docker** est la plateforme de référence pour la **conteneurisation** d'applications. Elle permet d'empaqueter ton code, ses bibliothèques, ses dépendances système et sa configuration dans une boîte isolée, légère et portable — appelée **conteneur** — qui s'exécute de manière identique sur ton PC Windows/WSL, sur le poste d'un collègue ou sur un serveur Linux en production.

---

## Plan progressif du cours (9 fiches)

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| **01** | [[01 - Docker - Concepts]] | Fondamental | Problème résolu, Conteneur vs VM, architecture CLI / Daemon / Registry, Image vs Conteneur et cycle de vie. |
| **02** | [[02 - Docker - Commandes]] | Fondamental | `docker run`, `ps`, `logs`, `exec` (`bash` vs `sh`), `stop`/`start`/`rm`, gestion des images et `system prune`. |
| **03** | [[03 - Docker - Dockerfile]] | Intermédiaire | Instructions `Dockerfile`, `CMD` vs `ENTRYPOINT` (exec form), couches et cache de build, `.dockerignore` et `docker build`. |
| **04** | [[04 - Docker - Multi-Stage]] | Intermédiaire | Builds Multi-Étapes (PHP/Symfony + Apache, Go/Rust + `scratch`) et ciblage `--target`. |
| **05** | [[05 - Docker - Volumes]] | Intermédiaire | Persistance des données : Volumes nommés vs Bind Mounts, options `:ro`/`:rw`. |
| **06** | [[06 - Docker - Réseaux]] | Intermédiaire | Réseaux `bridge` personnalisés, résolution DNS interne automatique et piège du `localhost`. |
| **07** | [[07 - Docker - Compose]] | Intermédiaire | **Docker Compose** (`compose.yaml` + `compose.override.yaml`) appliqué à **Symfony** et **eduQuiz**, `healthcheck` et commandes V2. |
| **08** | [[08 - Docker - Sécurité]] | Avancé | Images légères (`alpine`, `slim`) et tags épinglés, utilisateur non-root, secrets & `.env`, scan CVE (`scout`, `trivy`) et check-list prod. |
| **09** | [[09 - Docker - Débogage]] | Avancé | Limites CPU/RAM, politiques `restart`, rotation des logs, débogage avancé (`inspect`, `stats`, `cp`, `--entrypoint`) et codes de sortie. |

---

## Aide-mémoire : les 15 commandes Docker essentielles

| # | Commande | Rôle |
| :-: | :--- | :--- |
| 1 | `docker run -d -p 8080:80 --name web nginx` | Télécharge (si besoin) et lance un conteneur en arrière-plan avec mappage de port |
| 2 | `docker ps` / `docker ps -a` | Liste les conteneurs actifs (ou tous les conteneurs, y compris arrêtés) |
| 3 | `docker logs -f web` | Affiche et suit en temps réel les journaux (`stdout`/`stderr`) d'un conteneur |
| 4 | `docker exec -it web bash` | Ouvre un shell interactif à l'intérieur d'un conteneur en cours d'exécution |
| 5 | `docker stop web` / `docker start web` | Arrête proprement (`SIGTERM`) ou redémarre un conteneur existant |
| 6 | `docker rm -f web` | Supprime un conteneur (`-f` force l'arrêt s'il tourne encore) |
| 7 | `docker images` | Liste les images stockées localement et leur taille |
| 8 | `docker rmi nginx:1.27-alpine` | Supprime une image locale |
| 9 | `docker build -t mon-app:1.0 .` | Construit une image à partir du `Dockerfile` du répertoire courant |
| 10 | `docker volume ls` | Liste les volumes persistants gérés par Docker |
| 11 | `docker network ls` | Liste les réseaux virtuels Docker (`bridge`, `host`, réseaux Compose…) |
| 12 | `docker compose up -d --build` | Construit les images si besoin et démarre toute la stack en arrière-plan |
| 13 | `docker compose down` (`-v`) | Arrête et supprime les conteneurs/réseaux de la stack (`-v` supprime aussi les volumes !) |
| 14 | `docker inspect web` | Affiche toute la configuration JSON détaillée d'un conteneur (IP, volumes, env…) |
| 15 | `docker system prune` | Nettoie les conteneurs arrêtés, réseaux inutilisés et images orphelines |

---

## Passerelle vers tes projets BTS

> [!example] Dans tes projets BTS
> Tu as déjà croisé **Docker Compose** dans ton projet **Symfony** généré avec Symfony Flex :
> - `/var/www/html/SymfonyProject/my_project/compose.yaml` — définit le service `database` sous **`postgres:16-alpine`** avec un `healthcheck` (`pg_isready`) et un volume nommé `database_data`.
> - `/var/www/html/SymfonyProject/my_project/compose.override.yaml` — surcharge dédiée au développement local : expose le port `5432` de PostgreSQL et ajoute le service `mailer` (**`axllent/mailpit`**) pour capturer les e-mails en local sans serveur SMTP externe.
>
> Ces deux fichiers sont entièrement décryptés ligne par ligne dans [[07 - Docker - Compose]], accompagnés d'un exemple complet de conteneurisation pour ton projet PHP/MariaDB **eduQuiz**.
