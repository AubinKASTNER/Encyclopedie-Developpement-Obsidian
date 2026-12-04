---
langage: Git
categorie: Fondamentaux
niveau: Fondamental
tags:
  - git
  - cli
  - gitignore
  - commits
  - conventional-commits
projets_bts:
  - AP-PHP (eduQuiz)
  - Encyclopedie-Developpement-Obsidian
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[01 - Git - Concepts|← Concepts]] [[03 - Git - Branches|Branches →]]

# ⌨️ Git — Commandes de Base, `.gitignore` et Commits

## 1. Créer ou récupérer un dépôt (`init` vs `clone`)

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

## 2. Le cycle quotidien pas à pas (exemple complet)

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

## 3. Exclure des fichiers avec `.gitignore`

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

## 4. Écrire de bons messages de commit (*Conventional Commits*)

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

> [!nav] Continuer la lecture
> [[01 - Git - Concepts|← Concepts]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[03 - Git - Branches|Branches →]]
