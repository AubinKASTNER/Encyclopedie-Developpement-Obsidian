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

## 🗺️ Parcours du cours complet (6 fiches progressives)

### 1. Comprendre le système sous le capot
- [[Linux - Fonctionnement, Noyau, Shell et Arborescence FHS]] — Architecture matérielle ↔ noyau ↔ shell, distributions et gestionnaires de paquets (`apt`, `dnf`, `pacman`), arborescence standard **FHS** (`/etc`, `/var/www/html`, `/mnt/c` sous WSL), chemins absolus/relatifs, inodes et liens symboliques (`ln -s`).

### 2. Maîtriser le terminal au quotidien
- [[Linux - Commandes Utiles et Manipulation de Fichiers]] — Syntaxe des commandes, manuel `man`, navigation (`pwd`, `cd`, `ls`), création et manipulation (`mkdir -p`, `touch`, `cp`, `mv`, `rm`), lecture et recherche (`cat`, `less`, `head`, `tail -f`, `grep`, `find`), archives (`tar`, `zip`) et éditeurs `nano` / `vim`.

### 3. Gérer la sécurité multi-utilisateurs
- [[Linux - Utilisateurs, Groupes et Droits (chmod, chown, sudo)]] — Comptes `root`, utilisateurs et comptes de service (`www-data`, `mysql`), fichiers `/etc/passwd`, `/etc/shadow`, `/etc/group`, décodage complet de `ls -l`, calcul octal de `chmod` (`755`, `644`, `600`), `chown`, `umask`, droits spéciaux (SUID, SGID, Sticky Bit) et ACL.

### 4. Contrôler les flux, les processus et les services
- [[Linux - Redirections, Pipes, Processus et Services (systemd)]] — Descripteurs `stdin`/`stdout`/`stderr`, redirections (`>`, `>>`, `2>&1`, `/dev/null`), chaînage avec pipes (`|`, `tee`, `xargs`), processus (`ps`, `htop`, `kill`), gestion des services avec `systemctl` et `journalctl`, surveillance disque/RAM (`df`, `du`, `free`).

### 5. Administrer un serveur en réseau
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] — Diagnostic réseau (`ip`, `ss`, `ping`, `dig`, `curl`), administration sécurisée **SSH** par clés Ed25519, transferts `scp` et `rsync`, pare-feu **`ufw`** et mise en production complète d'un serveur **LAMP** pour `eduQuiz`.

### 6. Automatiser avec Bash et Cron
- [[Linux - Scripts Bash et Automatisation (Cron)]] — Structure d'un script fiable (`#!/usr/bin/env bash`, `set -euo pipefail`), variables, paramètres, conditions, boucles et fonctions, script complet de sauvegarde MariaDB `EDUQUIZ` et planification périodique avec **`crontab`**.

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
> | Projet / TP | Contexte Linux pratiqué |
> | :--- | :--- |
> | **TP-SYSTEME_LINUX** | Premiers pas en CLI sous VM VirtualBox (mode pont), exploration de `/`, `/etc`, `/var`, `/home`, `cd`, `pwd`, `ls -a`, `man` |
> | **COURS_TP_LINUX_2** | Arborescence `VILLES`, `mkdir -p` avec accolades, `touch`, `cp`, `mv`, `rm`, `find`, `grep`, `cat`, `less`, `nano`, `head` |
> | **Environnement WSL** | Pont Windows ↔ Linux via `/mnt/c/BTS` et hébergement web local dans `/var/www/html` |
> | **eduQuiz** | Déploiement sur pile **LAMP** (Linux, Apache2, MariaDB, PHP), VirtualHost `public/` et module `rewrite` |
> | **AgendaCoachSportif** | Protection RGPD des données JSON en Python via les permissions Unix `os.chmod(fichier, 0o600)` |

---

## 🔗 Passerelles avec les autres fiches du coffre

- [[PHP - Architecture MVC et Routage]] — Comprendre le front controller `public/index.php` et `.htaccess` sur Apache
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]] — Compléter la sécurité applicative par le durcissement serveur
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] — Commandes Linux exécutées dans un runner GitHub Actions Ubuntu
- [[SQL - DML, Transactions, Administration et Sécurité]] — Administration MariaDB, utilisateurs SQL et sauvegardes
- [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)]] — Conteneurs Docker et pipelines Linux en YAML
- [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)]] — Automatisation de serveurs Linux avec Ansible et Kubernetes
- [[Python - Fichiers, JSON, Dates, SMTP et SQLite]] — Appel des droits POSIX `0o600` depuis Python (`AgendaCoachSportif`)
- [[00 - Accueil]] · [[00 - Index par Catégorie]]
