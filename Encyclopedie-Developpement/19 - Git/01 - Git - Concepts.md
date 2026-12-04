---
langage: Git
categorie: Fondamentaux
niveau: Fondamental
tags:
  - git
  - versioning
  - concepts
  - zones
  - config
projets_bts:
  - AP-PHP (eduQuiz)
  - Encyclopedie-Developpement-Obsidian
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index Git|← Index Git]] [[02 - Git - Commandes|Commandes →]]

# 🌱 Git — Concepts, 4 Zones et Configuration

## 1. Le pourquoi du comment : la fin des dossiers `projet_final_v2_DEFINITIF`

> [!info] Pourquoi du comment
> Sans gestionnaire de versions, travailler sur un projet (seul ou en équipe) vire vite au cauchemar : copies manuelles (`site_v1`, `site_v2_ok`, `site_final_vrai`), perte de code après une modification ratée, échanges de fichiers par clé USB ou Discord qui s'écrasent mutuellement.
>
> **Git** est un **gestionnaire de versions distribué (DVCS)** créé par Linus Torvalds en 2005 (le créateur du noyau Linux). Contrairement aux anciens outils centralisés (SVN), **chaque développeur possède sur son poste l'intégralité de l'historique du projet** dans un dossier caché `.git/`. Tu peux donc commiter, créer des branches et consulter l'historique **hors ligne**, puis synchroniser quand tu veux.

### Ne confonds pas Git et GitHub !

| Critère | **Git** | **GitHub / GitLab / Bitbucket** |
| :--- | :--- | :--- |
| **Nature** | Outil en ligne de commande (logiciel installé sur ton PC) | Plateforme web hébergeant des dépôts Git distants |
| **Fonctionnement** | Local et hors ligne (dossier `.git/`) | En ligne (serveur distant `origin`) |
| **Rôle principal** | Suivre l'historique, gérer les commits et branches | Sauvegarder, collaborer, Pull Requests, Issues, CI/CD |

---

## 2. Comment Git pense : les instantanés (*snapshots*) et les 4 zones

Contrairement à une idée reçue, Git ne stocke pas uniquement une liste de « différences » entre fichiers : chaque **commit** enregistre un **instantané complet** de l'état de ton projet à un instant T (les fichiers inchangés pointent simplement vers la version précédente pour économiser l'espace). Chaque commit possède un identifiant cryptographique unique (un **hash SHA-1** de 40 caractères hexadécimaux, souvent abrégé à 7 caractères comme `a3f91c2`).

Pour maîtriser Git, il faut comprendre ses **4 zones de travail** :

```mermaid
flowchart LR
    WD["1. Working Directory<br/>(Tes fichiers sur le disque)"] -->|git add| ST["2. Staging Area / Index<br/>(Zone de préparation)"]
    ST -->|git commit| LR["3. Dépôt local<br/>(Dossier .git/)"]
    LR -->|git push| RR["4. Dépôt distant<br/>(origin / GitHub)"]

    RR -->|git fetch| LR
    LR -->|git merge / rebase| WD
    RR -.->|git pull = fetch + merge| WD
    ST -.->|git restore --staged| WD
```

1. **Working Directory (Répertoire de travail)** : le dossier normal où tu édites tes fichiers dans VS Code, IntelliJ ou Obsidian.
2. **Staging Area (Zone d'index / préparation)** : un « panier » intermédiaire qui te permet de **choisir exactement** quels fichiers ou quelles lignes entreront dans le prochain commit.
3. **Dépôt local (`.git/`)** : la base de données locale contenant tous tes commits, tes branches et tes tags.
4. **Dépôt distant (`origin`)** : la copie hébergée sur un serveur (GitHub, GitLab…) partagée avec ton équipe ou tes autres ordinateurs.

### Cycle de vie d'un fichier dans Git

Tout fichier dans ton répertoire de travail se trouve dans l'un de ces 4 états :

```mermaid
stateDiagram-v2
    [*] --> Untracked : Nouveau fichier créé
    Untracked --> Staged : git add
    Unmodified --> Modified : Édition du fichier
    Modified --> Staged : git add
    Staged --> Unmodified : git commit
    Modified --> Unmodified : git restore
    Staged --> Modified : git restore --staged
    Unmodified --> Untracked : git rm --cached
```

- **Untracked (Non suivi)** : fichier présent sur le disque que Git ne connaît pas encore.
- **Unmodified (Inchangé)** : fichier suivi identique au dernier commit.
- **Modified (Modifié)** : fichier suivi qui a changé depuis le dernier commit, mais pas encore préparé.
- **Staged (Indexé / Prêt)** : modification ajoutée à la Staging Area, prête à être enregistrée dans le prochain commit.

---

## 3. Installation et configuration initiale

### Vérifier l'installation

```bash
# Vérifier que Git est installé et connaître sa version
git --version
# Exemple : git version 2.43.0

# Installation sous Debian / Ubuntu
sudo apt update && sudo apt install git
```

### Configurer son identité (obligatoire avant le 1er commit)

Chaque commit enregistre le nom et l'e-mail de son auteur. Sans cette configuration, Git refusera de créer un commit.

```bash
# Identité globale (valable pour tous tes dépôts sur cette machine)
git config --global user.name "Aubin Kastner"
git config --global user.email "aubin@exemple.fr"

# Nommer la branche initiale "main" par défaut lors d'un git init
git config --global init.defaultBranch main

# Définir VS Code comme éditeur par défaut pour les messages longs et rebases
git config --global core.editor "code --wait"

# Activer les couleurs dans la sortie terminal
git config --global color.ui auto

# Vérifier toute la configuration active et d'où vient chaque réglage
git config --list --show-origin
```

### Les 3 niveaux de configuration Git

| Niveau | Flag | Fichier modifié | Portée |
| :--- | :--- | :--- | :--- |
| **Système** | `--system` | `/etc/gitconfig` | Tous les utilisateurs du PC |
| **Global** | `--global` | `~/.gitconfig` | Tous les dépôts de ton compte utilisateur |
| **Local** | `--local` *(par défaut)* | `.git/config` | **Uniquement** le dépôt courant (jamais poussé sur GitHub) |

> [!tip] Astuce : configuration locale pour un proxy ou un e-mail pro
> Comme `.git/config` n'est jamais synchronisé vers le dépôt distant, tu peux surcharger ton e-mail ou configurer un proxy d'école/entreprise uniquement sur un dépôt précis :
> `git config http.proxy http://10.x.x.x:3128` (et `git config --unset http.proxy` pour le retirer).

---

> [!nav] Continuer la lecture
> [[00 - Index Git|← Index Git]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[02 - Git - Commandes|Commandes →]]
