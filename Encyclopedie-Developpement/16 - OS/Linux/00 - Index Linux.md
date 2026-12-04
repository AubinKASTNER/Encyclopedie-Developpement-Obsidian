---
langage: Linux
categorie: Index
niveau: Fondamental
tags:
  - linux
  - systeme
  - bash
  - administration
  - index
  - bts-sio
projets_bts:
  - COURS_TP_LINUX_2
  - TP-SYSTEME_LINUX
  - eduQuiz
  - AgendaCoachSportif
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🐧 Index — Linux & Administration Système

> [!info] Pourquoi du comment
> **Linux** fait tourner la quasi-totalité des serveurs Web, des conteneurs Docker, des pipelines CI/CD et du Cloud mondial. En BTS SIO comme en entreprise, savoir administrer un système Linux en ligne de commande (CLI) est indispensable pour déployer une application, lire des logs, sécuriser un serveur et automatiser les tâches récurrentes.

---

## 🗺️ Parcours du cours complet (12 fiches progressives)

1. [[01 - Linux - Noyau et FHS]] — Architecture matérielle ↔ noyau ↔ shell, distributions et `apt`, arborescence **FHS** (`/etc`, `/var/www/html`, `/mnt/c`), chemins, inodes et liens (`ln -s`).
2. [[02 - Linux - Commandes]] — Syntaxe des commandes, `man`, raccourcis terminal, navigation (`pwd`, `cd`, `ls`, `tree`, `stat`, `file`) et manipulation (`mkdir -p`, `touch`, `cp`, `mv`, `rm`).
3. [[03 - Linux - Recherche et Archives]] — Lecture et recherche (`cat`, `less`, `head`, `tail -f`, `grep`, `find`, `cut`/`sort`/`uniq`), archives (`tar`, `zip`) et éditeurs `nano` / `vim`.
4. [[04 - Linux - Utilisateurs]] — Modèle multi-utilisateurs (UID/GID), `/etc/passwd`, `/etc/shadow`, `/etc/group`, `adduser`, `usermod -aG`, `su` et `visudo`.
5. [[05 - Linux - Droits]] — Décodage `ls -l`, `r`/`w`/`x` fichier vs dossier, `chmod` (`755`, `644`, `600`), `chown`, `umask`, droits spéciaux (SUID, SGID, Sticky Bit) et ACL.
6. [[06 - Linux - Flux et Pipes]] — Descripteurs `stdin`/`stdout`/`stderr`, redirections (`>`, `>>`, `2>&1`, `/dev/null`) et chaînage (`|`, `tee`, `xargs`).
7. [[07 - Linux - Processus]] — États des processus, `ps`, `htop`, tâches arrière-plan (`jobs`, `fg`, `bg`), signaux (`kill`, `SIGTERM`/`SIGKILL`) et ressources (`df`, `du`, `free`, `uptime`).
8. [[08 - Linux - Systemd]] — Pilotage des services avec `systemctl` (`status`, `reload`, `enable`) et consultation des journaux avec `journalctl`.
9. [[09 - Linux - Réseau et SSH]] — Diagnostic réseau (`ip`, `ss`, `ping`, `dig`, `curl`), administration **SSH** par clés Ed25519, durcissement `sshd_config`, transferts `scp` et `rsync`.
10. [[10 - Linux - Pare-feu et LAMP]] — Pare-feu **`ufw`** en zéro confiance et déploiement complet d'un serveur **LAMP** pour `eduQuiz` (VirtualHost `public/`).
11. [[11 - Linux - Bash]] — Anatomie d'un script fiable (`#!/usr/bin/env bash`, `set -euo pipefail`), variables, paramètres spéciaux, conditions (`if`/`case`), boucles et fonctions.
12. [[12 - Linux - Cron]] — Script de sauvegarde automatique MariaDB `EDUQUIZ` et planification périodique avec **`crontab`**.

---

## ⚡ Aide-mémoire : les 20 commandes essentielles

| # | Commande | Utilité immédiate | Exemple courant |
| :---: | :--- | :--- | :--- |
| 1 | `pwd` | Afficher le répertoire courant | `pwd` |
| 2 | `cd` | Changer de répertoire | `cd /var/www/html` |
| 3 | `ls` | Lister les fichiers et leurs détails | `ls -lah` |
| 4 | `mkdir` | Créer un ou plusieurs dossiers | `mkdir -p projet/{src,tests}` |
| 5 | `touch` | Créer un fichier vide / maj horodatage | `touch .env` |
| 6 | `cp` | Copier des fichiers ou dossiers | `cp -r src/ backup_src/` |
| 7 | `mv` | Déplacer ou renommer | `mv ancien.txt nouveau.txt` |
| 8 | `rm` | Supprimer (irréversible !) | `rm -ri vieux_dossier/` |
| 9 | `cat` / `less` | Lire un fichier court / long | `less /var/log/apache2/error.log` |
| 10 | `tail` | Voir la fin d'un fichier en direct | `tail -f /var/log/apache2/access.log` |
| 11 | `grep` | Chercher un motif dans du texte | `grep -rnEi "fatal\|error" logs/` |
| 12 | `find` | Chercher des fichiers par critère | `find /var/www -name "*.php"` |
| 13 | `chmod` | Modifier les permissions | `chmod 600 .env` |
| 14 | `chown` | Changer le propriétaire et le groupe | `sudo chown -R www-data:www-data .` |
| 15 | `sudo` | Exécuter une commande en administrateur | `sudo apt update && sudo apt upgrade` |
| 16 | `ps` / `htop` | Inspecter les processus actifs | `ps aux \| grep apache2` |
| 17 | `systemctl` | Piloter les services (`systemd`) | `sudo systemctl reload apache2` |
| 18 | `journalctl` | Consulter les journaux système | `sudo journalctl -u mariadb -n 50` |
| 19 | `ip` / `ss` | Vérifier les IP et ports ouverts | `ip a` · `sudo ss -tulnp` |
| 20 | `ssh` / `rsync` | Se connecter / synchroniser à distance | `ssh admin@192.168.1.50` |

---

## 📂 Ancrage dans tes projets et TP BTS

> [!example] Dans tes projets BTS
> Tu as déjà pratiqué Linux dans plusieurs contextes concrets durant ton BTS SIO :
>
> | Projet / TP | Contexte Linux pratiqué | Fiches liées |
> | :--- | :--- | :--- |
> | **TP-SYSTEME_LINUX** | Premiers pas en CLI sous VM VirtualBox (mode pont), exploration de `/`, `/etc`, `/var`, `/home`, `cd`, `pwd`, `ls -a`, `man` | [[01 - Linux - Noyau et FHS]], [[02 - Linux - Commandes]], [[09 - Linux - Réseau et SSH]] |
> | **COURS_TP_LINUX_2** | Arborescence `VILLES`, `mkdir -p` avec accolades, `touch`, `cp`, `mv`, `rm`, `find`, `grep`, `cat`, `less`, `nano`, `head` | [[02 - Linux - Commandes]], [[03 - Linux - Recherche et Archives]] |
> | **Environnement WSL** | Pont Windows ↔ Linux via `/mnt/c/BTS` et hébergement web local dans `/var/www/html` | [[01 - Linux - Noyau et FHS]] |
> | **eduQuiz** | Déploiement sur pile **LAMP** (Linux, Apache2, MariaDB, PHP), VirtualHost `public/`, module `rewrite` et sauvegarde `cron` | [[10 - Linux - Pare-feu et LAMP]], [[12 - Linux - Cron]] |
> | **AgendaCoachSportif** | Protection RGPD des données JSON en Python via les permissions Unix `os.chmod(fichier, 0o600)` | [[05 - Linux - Droits]] |
