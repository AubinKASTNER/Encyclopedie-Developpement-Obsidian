---
langage: Git
categorie: Index
niveau: Fondamental
tags:
  - git
  - versioning
  - github
  - devops
  - index
projets_bts:
  - AP-PHP (eduQuiz)
  - Encyclopedie-Developpement-Obsidian
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🌿 Git — Index du cours complet

> [!info] Pourquoi du comment
> **Git** est le système de **gestion de versions distribué (DVCS)** devenu indispensable dans tout projet informatique. Il enregistre chaque évolution de ton code sous forme d'instantanés (*commits*), permet de travailler en parallèle sur plusieurs fonctionnalités grâce aux **branches**, de collaborer en équipe sans s'écraser le travail (via **GitHub** ou **GitLab**), et de revenir en arrière à tout moment en cas de régression.

---

## Vue d'ensemble des 4 zones de Git

```mermaid
flowchart LR
    WD["Répertoire de travail<br/>(Working Directory)"] -->|git add| ST["Zone d'index<br/>(Staging Area)"]
    ST -->|git commit| LR["Dépôt local<br/>(.git)"]
    LR -->|git push| RR["Dépôt distant<br/>(GitHub / origin)"]
    RR -->|git fetch| LR
    RR -->|git pull| WD
```

---

## Plan progressif du cours (9 fiches)

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| **01** | [[01 - Git - Concepts]] | Fondamental | Git vs GitHub, instantanés (*snapshots*), les 4 zones, cycle de vie des fichiers, installation et `git config` (3 niveaux). |
| **02** | [[02 - Git - Commandes]] | Fondamental | `init`/`clone`, `status`, `add` (`-p`), `diff`, `commit`, `log`/`show`, `.gitignore` (`rm --cached`) et *Conventional Commits*. |
| **03** | [[03 - Git - Branches]] | Intermédiaire | Fonctionnement de `HEAD` et des branches, `git branch`, `git switch`, organisation BTS et état *Detached HEAD*. |
| **04** | [[04 - Git - Merge et Rebase]] | Intermédiaire | **Fast-Forward** vs **3-Way Merge** (`--no-ff`), `git rebase` (`--continue`/`--abort`), comparatif et règle d'or du rebase. |
| **05** | [[05 - Git - Conflits et Stash]] | Intermédiaire | Résolution complète d'un conflit de fusion pas à pas (`<<<<<<<`) et mise en réserve temporaire (`git stash`). |
| **06** | [[06 - Git - GitHub]] | Intermédiaire | `git remote`, authentification **HTTPS vs SSH** (Ed25519), `fetch` vs `pull` vs `push` et `--force-with-lease`. |
| **07** | [[07 - Git - Workflows]] | Intermédiaire | Routine **Pull Request** & revue de code, **GitHub Flow** vs **Git Flow** vs **Trunk-Based**, tags et releases **SemVer**. |
| **08** | [[08 - Git - Annuler]] | Avancé | Arbre de décision, `git restore`, `commit --amend`, `reset` (`--soft`/`--mixed`/`--hard`) vs `revert` et sauvetage **`git reflog`**. |
| **09** | [[09 - Git - Outils Avancés]] | Avancé | `cherry-pick`, `rebase -i` (*squash*/*fixup*), `blame`, `log -S`, recherche dichotomique **`git bisect`**, hooks et alias. |

---

## Aide-mémoire : les 20 commandes Git essentielles

| # | Commande | Rôle |
| :-: | :--- | :--- |
| 1 | `git init` | Initialise un nouveau dépôt Git local dans le dossier courant |
| 2 | `git clone <url>` | Copie un dépôt distant (historique et branches inclus) sur ta machine |
| 3 | `git status` | Affiche la branche courante et l'état des fichiers (modifiés, stagés, non suivis) |
| 4 | `git add <fichier>` / `git add -p` | Ajoute un fichier (ou des morceaux précis) dans la zone d'index (*Staging Area*) |
| 5 | `git commit -m "feat: ..."` | Enregistre un instantané permanent des fichiers stagés dans l'historique local |
| 6 | `git diff` / `git diff --staged` | Compare les modifications ligne par ligne (non stagées ou stagées) |
| 7 | `git log --oneline --graph --all` | Affiche l'historique compact avec l'arbre visuel des branches |
| 8 | `git branch` / `git branch -d <nom>` | Liste les branches locales ou supprime une branche déjà fusionnée |
| 9 | `git switch -c <branche>` | Crée une nouvelle branche et bascule immédiatement dessus |
| 10 | `git merge <branche>` | Fusionne la branche indiquée dans la branche courante |
| 11 | `git rebase <branche>` | Rejoue les commits locaux par-dessus le sommet d'une autre branche |
| 12 | `git stash` / `git stash pop` | Met de côté les modifications en cours sans commiter, puis les restaure |
| 13 | `git remote -v` | Affiche les dépôts distants configurés (`origin`, `upstream`…) |
| 14 | `git fetch origin` | Télécharge les nouveautés du dépôt distant **sans** modifier tes fichiers locaux |
| 15 | `git pull` (`--rebase`) | Récupère et intègre les commits distants dans la branche courante |
| 16 | `git push -u origin <branche>` | Envoie la branche locale vers le dépôt distant et lie son suivi (*upstream*) |
| 17 | `git restore <fichier>` | Annule les modifications non stagées d'un fichier dans le répertoire de travail |
| 18 | `git reset --soft HEAD~1` | Annule le dernier commit local tout en conservant les changements stagés |
| 19 | `git revert <hash>` | Crée un nouveau commit qui annule proprement un commit déjà partagé |
| 20 | `git reflog` | Journal local de tous les déplacements de `HEAD` (sauvetage après une fausse manip) |

---

## Passerelle vers tes projets BTS

> [!example] Dans tes projets BTS
> Tu utilises déjà Git concrètement au quotidien sur deux dépôts réels :
> - **AP-PHP (`eduQuiz`)** : travail collaboratif en binôme avec séparation par branches (`main`, `dev`, `dev-ali`, `dev-aubin` — voir [[03 - Git - Branches]]), Pull Requests vers `dev`/`main`, exclusion de `vendor/` et `build/` via `.gitignore` (voir [[02 - Git - Commandes]]), et déclenchement automatique de la CI **GitHub Actions** (`.github/workflows/doxygen.yml` — voir [[06 - Git - GitHub]]).
> - **`Encyclopedie-Developpement-Obsidian`** : synchronisation multi-PC via GitHub (`git pull`, `git add -A`, `git commit`, `git push`), `.gitignore` pour éviter les conflits sur `.obsidian/workspace.json`, et configuration locale du proxy (`git config http.proxy`) pour travailler derrière un réseau d'école ou d'entreprise (voir [[01 - Git - Concepts]] et [[06 - Git - GitHub]]).
