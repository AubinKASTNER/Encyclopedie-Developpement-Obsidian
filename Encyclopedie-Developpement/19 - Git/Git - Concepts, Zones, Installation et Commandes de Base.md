---
langage: Git
categorie: Fondamentaux
niveau: Fondamental
tags:
  - git
  - versioning
  - cli
  - gitignore
  - commits
projets_bts:
  - AP-PHP (eduQuiz)
  - Encyclopedie-Developpement-Obsidian
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index Git|← Index Git]] [[Git - Branches, Fusion (Merge), Rebase et Résolution de Conflits|Branches & Merge →]]

# Git — Concepts, Zones, Installation et Commandes de Base

## Le pourquoi du comment : la fin des dossiers `projet_final_v2_DEFINITIF`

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

## Comment Git pense : les instantanés (*snapshots*) et les 4 zones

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

## Installation et configuration initiale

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

## Créer ou récupérer un dépôt (`init` vs `clone`)

Il existe deux manières de démarrer avec Git :

```bash
# Cas 1 : Partir d'un projet local existant (ou d'un dossier vide)
mkdir mon-projet && cd mon-projet
git init
# Crée un sous-dossier caché .git/ contenant la structure interne du dépôt

# Cas 2 : Récupérer un projet déjà hébergé sur GitHub / GitLab
git clone https://github.com/utilisateur/mon-projet.git
# Ou en SSH (recommandé au quotidien) :
git clone git@github.com:utilisateur/mon-projet.git

# Cloner dans un dossier portant un nom personnalisé
git clone https://github.com/utilisateur/mon-projet.git dossier-local
```

---

## Le cycle quotidien pas à pas (exemple complet)

Imaginons que tu crées une petite API Python et que tu veux enregistrer proprement tes deux premiers commits.

### Étape 1 : Inspecter l'état (`git status`)

```bash
# Créer deux fichiers
echo "# Mon API" > README.md
echo 'print("Hello Git")' > app.py

# Vérifier l'état du dépôt (à exécuter SANS MODÉRATION !)
git status
```

Sortie typique :

```text
On branch main
No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md
        app.py
```

### Étape 2 : Préparer les modifications (`git add`)

```bash
# Ajouter un fichier précis dans la Staging Area
git add README.md

# Ajouter plusieurs fichiers
git add README.md app.py

# Ajouter TOUTES les modifications du répertoire courant et sous-dossiers
git add .

# Ajouter TOUTES les modifications de tout le dépôt (y compris suppressions)
git add -A

# Mode interactif (très pro) : choisir bloc par bloc (hunk) ce qui est stagé
git add -p app.py
```

> [!tip] Pourquoi `git add -p` change la vie ?
> Si tu as modifié deux choses différentes dans le même fichier (un bug corrigé + une nouvelle fonction en cours), `git add -p` te présente chaque bloc de modifications un par un (`y` = ajouter, `n` = ignorer, `s` = découper plus finement). Tu peux ainsi faire **deux commits propres et atomiques** au lieu d'un seul commit fourre-tout !

### Étape 3 : Vérifier avant de valider (`git diff`)

```bash
# Voir les changements modifiés MAIS PAS ENCORE stagés (Working Dir vs Staging)
git diff

# Voir les changements déjà stagés qui vont partir au prochain commit (Staging vs HEAD)
git diff --staged

# Résumé statistique (fichiers modifiés et nombre de lignes +/-)
git diff --stat
```

### Étape 4 : Enregistrer l'instantané (`git commit`)

```bash
# Commit classique avec message court et clair
git commit -m "feat: initialise le projet avec README et app.py"

# Commit avec titre + corps explicatif détaillé (ouvre ton éditeur par défaut)
git commit

# Raccourci : stage tous les fichiers DÉJÀ SUIVIS modifiés + commit (ignore les Untracked !)
git commit -am "fix: corrige le message de bienvenue dans app.py"
```

### Étape 5 : Explorer l'historique (`git log` et `git show`)

```bash
# Historique complet (hash, auteur, date, message)
git log

# Vue compacte et graphique (indispensable !)
git log --oneline --graph --decorate --all

# Filtrer les 5 derniers commits avec la liste des fichiers touchés
git log -n 5 --stat

# Filtrer par auteur ou par mot-clé dans le message
git log --author="Aubin" --grep="fix"

# Inspecter en détail un commit précis (métadonnées + diff complet)
git show a3f91c2
```

Exemple de sortie de `git log --oneline --graph --decorate --all` :

```text
* 7c2e9a1 (HEAD -> main) fix: corrige le message de bienvenue dans app.py
* a3f91c2 feat: initialise le projet avec README et app.py
```

---

## Exclure des fichiers avec `.gitignore`

Certains fichiers ne doivent **jamais** entrer dans l'historique Git : dépendances téléchargeables (`vendor/`, `node_modules/`), fichiers compilés (`bin/`, `obj/`, `__pycache__/`), caches d'IDE, logs et surtout **secrets** (`.env`, clés privées).

On crée un fichier `.gitignore` à la racine du dépôt :

```text
# Dépendances (régénérées par Composer, npm, pip, Cargo...)
vendor/
node_modules/
.venv/
__pycache__/
*.pyc

# Fichiers générés / compilation / documentation construite
build/
dist/
bin/
obj/

# Secrets et variables d'environnement locales (CRITIQUE !)
.env
.env.local
*.pem
*.key

# Fichiers OS et IDE personnels
.DS_Store
Thumbs.db
.vscode/
.idea/
*.log

# Exception : ignorer tous les .env SAUF le modèle sans mot de passe
!.env.example
```

### Règles de syntaxe de `.gitignore`

| Motif | Effet |
| :--- | :--- |
| `*.log` | Ignore tous les fichiers se terminant par `.log` dans tout le dépôt |
| `build/` | Ignore uniquement le **dossier** `build` et tout son contenu |
| `/config.local.php` | Ignore uniquement le fichier à la **racine** du dépôt |
| `**/cache/` | Ignore tout dossier `cache/` quelle que soit sa profondeur |
| `!.env.example` | **Négation** : force Git à suivre ce fichier malgré une règle précédente |

### Que faire si un fichier a déjà été commité avant d'être ajouté au `.gitignore` ?

`.gitignore` ne s'applique qu'aux fichiers **non suivis**. S'il est déjà dans l'historique, retire-le de l'index **sans le supprimer de ton disque** :

```bash
# Retire .env du suivi Git tout en gardant le fichier physique sur ton PC
git rm --cached .env

# Même opération sur tout un dossier (ex. vendor/)
git rm -r --cached vendor/

# Valide la suppression du suivi dans un commit
git commit -m "chore: retire .env et vendor du suivi Git"
```

---

## Écrire de bons messages de commit (*Conventional Commits*)

Un historique rempli de `"modif"`, `"test"`, `"fix 2"`, `"ça marche"` est inutilisable 2 semaines plus tard. La convention **Conventional Commits** structure chaque message sous la forme `<type>(<portée>): <description concise à l'impératif>`.

| Type | Signification | Exemple |
| :--- | :--- | :--- |
| `feat` | Nouvelle fonctionnalité | `feat(auth): ajoute la connexion par email et mot de passe` |
| `fix` | Correction d'un bug | `fix(quiz): corrige le calcul du score sur les questions multiples` |
| `docs` | Documentation uniquement | `docs: ajoute le schéma d'architecture dans le README` |
| `style` | Formatage (espaces, indentations, pas de logique) | `style: applique le formatage PSR-12 sur les contrôleurs` |
| `refactor` | Réécriture interne sans changer le comportement | `refactor(pdo): extrait la connexion BDD dans Database.php` |
| `test` | Ajout ou correction de tests | `test(user): ajoute les tests unitaires de validation d'email` |
| `chore` | Maintenance, dépendances, configuration, CI | `chore(ci): met à jour le workflow Doxygen GitHub Actions` |

---

> [!example] Dans tes projets BTS
> - Dans **`Encyclopedie-Developpement-Obsidian`**, le fichier `.gitignore` à la racine ignore `Encyclopedie-Developpement/.obsidian/workspace.json` et le cache local afin d'éviter des conflits Git permanents à chaque fois que tu ouvres des onglets différents entre deux PC.
> - Dans **`AP-PHP` (eduQuiz)**, les dossiers `vendor/` (dépendances Composer) et `build/` (documentation générée par Doxygen) sont exclus via `.gitignore` : Composer et la pipeline GitHub Actions les régénèrent automatiquement.

> [!warning] Point de vigilance : ne commite JAMAIS de secrets !
> Si tu commites un fichier `.env` contenant un mot de passe BDD ou une clé API et que tu le pousses sur GitHub, **le supprimer dans le commit suivant ne suffit pas** : il reste lisible à vie dans l'historique Git (et les bots scannent GitHub en quelques secondes). Si cela arrive, **révoque et change immédiatement** le mot de passe ou la clé exposée !

---

## Liens connexes

- [[00 - Index Git|Index Git]] — Retour à l'index complet du cours Git
- [[Git - Branches, Fusion (Merge), Rebase et Résolution de Conflits]] — Fiche suivante : travailler en parallèle sans casser `main`
- [[Git - Annuler, Corriger, Déboguer et Outils Avancés]] — Annuler un `add`, modifier un commit ou réparer une erreur
- [[Linux - Commandes Utiles et Manipulation de Fichiers]] — Maîtriser le terminal pour utiliser Git efficacement
- [[00 - Accueil]] — Retour à l'accueil de l'encyclopédie

> [!nav] Continuer la lecture
> [[00 - Index Git|← Index Git]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[Git - Branches, Fusion (Merge), Rebase et Résolution de Conflits|Branches & Merge →]]
