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

# Git — Index du cours complet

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

## Plan progressif du cours (4 fiches)

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| **01** | [[Git - Concepts, Zones, Installation et Commandes de Base]] | Fondamental | Git vs GitHub, les 4 zones, cycle de vie des fichiers, `git config`, `init`/`clone`, `status`, `add`, `commit`, `diff`, `log`, `.gitignore` et *Conventional Commits*. |
| **02** | [[Git - Branches, Fusion (Merge), Rebase et Résolution de Conflits]] | Intermédiaire | Fonctionnement de `HEAD` et des branches, `git switch`, **Fast-Forward** vs **3-Way Merge**, `git rebase`, résolution complète d'un conflit et mise en réserve (`git stash`). |
| **03** | [[Git - Travail Collaboratif, Dépôts Distants et Workflows (GitHub)]] | Intermédiaire | `remote`, authentification **SSH vs HTTPS**, `fetch` vs `pull` vs `push`, Pull Requests & revue de code, **GitHub Flow** vs **Git Flow**, tags et releases SemVer. |
| **04** | [[Git - Annuler, Corriger, Déboguer et Outils Avancés]] | Avancé | `git restore`, `commit --amend`, `reset` (`--soft`/`--mixed`/`--hard`) vs `revert`, récupération d'urgence avec **`git reflog`**, `cherry-pick`, `rebase -i`, `blame`, `bisect` et hooks. |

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
> - **AP-PHP (`eduQuiz`)** : travail collaboratif en binôme avec séparation par branches (`main`, `dev`, `dev-ali`, `dev-aubin`), Pull Requests vers `dev`/`main`, exclusion de `vendor/` et `build/` via `.gitignore`, et déclenchement automatique de la CI **GitHub Actions** (`.github/workflows/doxygen.yml`) à chaque `push` et `pull_request`.
> - **`Encyclopedie-Developpement-Obsidian`** : synchronisation multi-PC via GitHub (`git pull`, `git add -A`, `git commit`, `git push`), `.gitignore` pour éviter les conflits sur `.obsidian/workspace.json`, et configuration locale du proxy (`git config http.proxy`) pour travailler derrière un réseau d'école ou d'entreprise.

---

## Liens connexes

- [[00 - Accueil]] — Retour à la page d'accueil de l'encyclopédie
- [[00 - Index par Catégorie]] — Explorer toutes les fiches par thématique
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] — Intégration continue avec GitHub Actions sur `AP-PHP (eduQuiz)`
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] — Clés SSH et connexions sécurisées
- [[00 - Index YAML|Index YAML]] — Syntaxe des workflows `.github/workflows/*.yml`
- [[00 - Index Docker|Index Docker]] — Déploiement reproductible en complément du versioning Git
