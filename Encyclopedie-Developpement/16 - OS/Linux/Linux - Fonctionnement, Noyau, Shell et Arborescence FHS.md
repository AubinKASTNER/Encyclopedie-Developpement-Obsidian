---
langage: Linux
categorie: Système & Architecture
niveau: Fondamental
tags:
  - linux
  - noyau
  - kernel
  - shell
  - fhs
  - apt
  - inodes
  - wsl
  - bts-sio
projets_bts:
  - TP-SYSTEME_LINUX
  - COURS_TP_LINUX_2
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index Linux|← Index Linux]] [[Linux - Commandes Utiles et Manipulation de Fichiers|Commandes & Fichiers →]]

# 🧠 Linux — Fonctionnement, Noyau, Shell et Arborescence FHS

> [!info] Pourquoi du comment
> Avant de taper des commandes, il faut comprendre **comment Linux est organisé**. Contrairement à Windows et ses lecteurs `C:\`, `D:\`, Linux repose sur une architecture en couches très nette (Matériel ↔ Noyau ↔ Shell ↔ Applications) et un arbre unique qui démarre toujours à la racine `/`.

---

## 1. Architecture d'un système GNU/Linux

Un système Linux fonctionne comme un oignon composé de 4 couches qui dialoguent entre elles. Tu n'accèdes jamais directement au matériel : c'est toujours le **noyau** qui arbitre l'accès au processeur, à la mémoire, au disque et au réseau.

```mermaid
flowchart TB
    U["👤 Utilisateur / Administrateur"]
    A["📦 Applications & Services<br/>(Apache2, MariaDB, PHP, Python, Vim)"]
    S["💻 Shell (Interpréteur de commandes)<br/>(bash, zsh, sh)"]
    K["⚙️ Noyau Linux (Kernel)<br/>CPU · RAM · Système de fichiers · Réseau · Droits"]
    H["🖥️ Matériel (Hardware)<br/>Processeur · RAM · SSD/HDD · Carte réseau"]

    U --> A
    U --> S
    A --> K
    S --> K
    K --> H
```

- **Le matériel (Hardware)** : composants physiques (ou virtuels dans VirtualBox / WSL).
- **Le noyau (*Kernel*)** : cœur du système écrit principalement en C (et partiellement en Rust). Il gère l'ordonnancement CPU, la RAM, les pilotes matériels, la pile réseau et applique les droits d'accès.
- **Le Shell** : programme qui lit tes commandes clavier, les interprète et demande au noyau de les exécuter. Les plus courants sont **`bash`** (par défaut sur Debian/Ubuntu), **`zsh`** (macOS, Oh My Zsh) et **`sh` / `dash`** (léger pour les scripts système).
- **L'espace utilisateur (*Userland*)** : les outils GNU (`ls`, `cp`, `grep`), les serveurs (`apache2`, `mariadb`, `sshd`) et tes programmes.

> [!tip] Terminal vs Shell : ne pas confondre !
> Le **terminal** (GNOME Terminal, Windows Terminal, Konsole) est simplement la *fenêtre* qui affiche du texte. Le **shell** (`bash`) est le *programme* qui tourne à l'intérieur et comprend tes commandes.

---

## 2. Distributions et gestionnaires de paquets

Le noyau Linux seul ne suffit pas : une **distribution** assemble le noyau, les outils GNU, un système d'initialisation (`systemd`) et un **gestionnaire de paquets** pour installer et mettre à jour des logiciels proprement depuis des dépôts officiels sécurisés.

| Famille | Distributions phares | Format de paquet | Gestionnaire principal | Usage typique |
| :--- | :--- | :--- | :--- | :--- |
| **Debian** | Debian, Ubuntu, Lubuntu, Mint, Kali | `.deb` | `apt` (haut niveau), `dpkg` (bas niveau) | Serveurs web, BTS SIO, WSL, postes bureautiques |
| **Red Hat** | RHEL, Fedora, Rocky Linux, AlmaLinux | `.rpm` | `dnf` (ex-`yum`), `rpm` | Serveurs d'entreprise, production critique |
| **Arch** | Arch Linux, Manjaro, SteamOS | `.pkg.tar.zst` | `pacman` | Rolling release, utilisateurs avancés |
| **Alpine** | Alpine Linux | `.apk` | `apk` | Images **Docker** ultra-légères (~5 Mo) |

### Identifier sa distribution

Dans ton TP `COURS_TP_LINUX_2`, tu as lu le fichier `/etc/os-release` qui contient la carte d'identité du système :

```bash
# Afficher les informations de la distribution
cat /etc/os-release

# Voir la version exacte du noyau Linux et l'architecture CPU
uname -a
```

Sortie typique sous Ubuntu / WSL :

```text
PRETTY_NAME="Ubuntu 24.04.1 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
ID=ubuntu
ID_LIKE=debian
```

### Gérer les logiciels avec `apt` (Debian / Ubuntu)

```bash
# 1. Mettre à jour la liste locale des paquets disponibles (ne modifie rien)
sudo apt update

# 2. Mettre à jour tous les paquets déjà installés
sudo apt upgrade -y

# 3. Installer un ou plusieurs logiciels
sudo apt install apache2 mariadb-server php git -y

# 4. Rechercher un paquet dans les dépôts
apt search php-mysql

# 5. Supprimer un paquet (remove garde la config ; purge supprime aussi la config)
sudo apt remove nom_paquet
sudo apt purge nom_paquet

# 6. Nettoyer les dépendances devenues inutiles
sudo apt autoremove -y
```

> [!warning] Toujours faire `apt update` avant `apt install` !
> `apt update` télécharge l'index des dernières versions disponibles. Sans lui, `apt install` risque d'échouer sur des erreurs `404 Not Found` parce qu'il pointe vers d'anciennes URLs de paquets.

---

## 3. L'arborescence standard (FHS)

Sous Linux, il n'existe pas de `C:\` ou `D:\`. Tous les disques, clés USB, partages réseau et même les disques Windows sous WSL sont **montés** dans une seule et même arborescence qui part de la racine **`/`**. Cette organisation est normalisée par le **FHS** (*Filesystem Hierarchy Standard*).

| Répertoire | Rôle précis | Exemples concrets |
| :--- | :--- | :--- |
| **`/`** | Racine unique du système de fichiers | Point de départ de tout chemin absolu |
| **`/home`** | Dossiers personnels des utilisateurs normaux | `/home/eleve/Documents/VILLES`, `/home/ob1` |
| **`/root`** | Dossier personnel du superutilisateur `root` | Séparé de `/home` par sécurité |
| **`/etc`** | Fichiers de configuration globaux du système | `/etc/passwd`, `/etc/os-release`, `/etc/apache2/`, `/etc/hosts` |
| **`/var`** | Données variables (logs, sites web, BDD, caches) | `/var/www/html` (Apache), `/var/log` (journaux), `/var/lib/mysql` |
| **`/usr`** | Programmes, bibliothèques et documentations utilisateur | `/usr/bin`, `/usr/lib`, `/usr/share` |
| **`/bin`** | Commandes de base indispensables (`ls`, `cp`, `bash`) | Souvent lien symbolique vers `/usr/bin` aujourd'hui |
| **`/sbin`** | Commandes d'administration système (`ip`, `fdisk`) | Souvent lien symbolique vers `/usr/sbin` |
| **`/opt`** | Logiciels tiers installés manuellement hors dépôts | `/opt/lampp`, `/opt/postman` |
| **`/tmp`** | Fichiers temporaires (vidé au redémarrage) | Caches temporaires, sockets de session |
| **`/dev`** | Périphériques vus comme des fichiers (*devices*) | `/dev/sda` (disque), `/dev/null` (trou noir) |
| **`/proc`** | Système de fichiers virtuel en RAM sur les processus | `/proc/cpuinfo`, `/proc/meminfo`, `/proc/<PID>` |
| **`/mnt`** | Points de montage temporaires ou externes | **`/mnt/c`** (ton disque Windows `C:\` sous WSL !) |
| **`/media`** | Montage automatique des clés USB / disques externes | `/media/eleve/CLE_USB` |

> [!example] Dans tes projets BTS
> - Dans **`TP-SYSTEME_LINUX`**, tu as exploré la racine avec `cd /` puis `ls` et identifié `/home`, `/etc`, `/root`, `/usr`, `/opt`, `/proc` et `/dev`.
> - Dans ton environnement **WSL** quotidien, Windows est monté dans `/mnt/c` (ex. `/mnt/c/BTS`), tandis que ton serveur Apache local sert tes projets web depuis `/var/www/html`.

---

## 4. Chemins absolus, chemins relatifs et fichiers cachés

### Chemin absolu vs chemin relatif

- **Chemin absolu** : commence **toujours** par `/`. Il désigne exactement le même endroit quel que soit ton dossier courant (ex. `/home/eleve/Documents/VILLES/EST`).
- **Chemin relatif** : ne commence **pas** par `/`. Il est calculé à partir de ton répertoire actuel (`pwd`).

### Les raccourcis indispensables

| Symbole | Signification | Exemple |
| :---: | :--- | :--- |
| `.` | Répertoire courant | `./script.sh` (exécuter un script ici) |
| `..` | Répertoire parent (un niveau au-dessus) | `cd ..` ou `cd ../..` |
| `~` | Ton dossier personnel (`$HOME`) | `cd ~/Documents` |
| `-` | Répertoire précédent visité | `cd -` (aller-retour express !) |

> [!example] Dans ton TP `TP-SYSTEME_LINUX`
> Depuis `/etc`, tu as vérifié que ces quatre commandes mènent exactement au même endroit (ton dossier personnel `/home/eleve`) : `cd ~/`, `cd`, `cd $HOME` et `cd /home/eleve/`. Et dans `/etc/network`, `cd .` reste sur place tandis que `cd ..` remonte dans `/etc`.

### Les fichiers cachés

Sous Linux, un fichier ou dossier est caché **uniquement parce que son nom commence par un point (`.`)**. Ce n'est pas une sécurité, juste une convention pour garder l'affichage propre.

- Exemples en TP : `.Nancy.mirabelle`, `.Amiens.macarons` (`COURS_TP_LINUX_2`).
- Exemples en prod : `.env` (secrets BDD), `.htaccess` (règles Apache d'`eduQuiz`), `.bashrc` (config du shell), `.gitignore`.

---

## 5. La philosophie « Tout est fichier », inodes et liens

### « Tout est fichier »

Sous Unix/Linux, un document texte, un dossier, un disque dur (`/dev/sda`), un clavier, un port réseau ou les infos du CPU (`/proc/cpuinfo`) sont tous manipulés via la même interface de fichier (ouvrir, lire, écrire, fermer).

```bash
# Lire les infos du processeur comme un simple fichier texte
head -n 8 /proc/cpuinfo

# Envoyer une sortie indésirable dans le « trou noir » matériel
ls /dossier_inexistant 2> /dev/null
```

### Inodes, liens symboliques et liens physiques

Un fichier sur le disque est composé de deux choses : son **nom** (stocké dans le dossier) et son **inode** (une fiche d'identité numérotée contenant les droits, le propriétaire, la taille, les dates et l'emplacement des blocs de données).

```bash
# Afficher le numéro d'inode de chaque fichier (option -i)
ls -li
```

Tu peux créer deux types de liens avec la commande `ln` :

| Type | Commande | Fonctionnement | Si on supprime la cible |
| :--- | :--- | :--- | :--- |
| **Lien symbolique** (*symlink*) | `ln -s cible lien` | Raccourci pointant vers le *chemin* de la cible (inode différent) | Le lien devient **cassé** (*broken link*) |
| **Lien physique** (*hard link*) | `ln cible lien` | Second nom pointant vers le **même inode** (uniquement fichiers, même partition) | Les données **restent accessibles** via l'autre nom |

En administration serveur, on utilise presque toujours des **liens symboliques (`ln -s`)**. Par exemple, quand tu actives un site Apache avec `a2ensite eduquiz.conf`, Debian crée simplement un lien symbolique dans `/etc/apache2/sites-enabled/` vers `/etc/apache2/sites-available/eduquiz.conf`.

```bash
# Créer un lien symbolique vers un dossier de projet
ln -s /mnt/c/BTS/eduQuiz ~/eduquiz_link

# Vérifier où pointe le lien symbolique (la flèche -> apparaît)
ls -l ~/eduquiz_link
```

---

## 🔗 Liens connexes

- [[Linux - Commandes Utiles et Manipulation de Fichiers]] — Manipuler cette arborescence au quotidien
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] — Mettre en pratique `/etc/apache2/` et `/var/www/html`
- [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)]] — Images Linux Alpine/Debian dans Docker Compose

> [!nav] Continuer la lecture
> [[00 - Index Linux|← Index Linux]] [[00 - Accueil|Accueil]] [[Linux - Commandes Utiles et Manipulation de Fichiers|Commandes & Fichiers →]]
