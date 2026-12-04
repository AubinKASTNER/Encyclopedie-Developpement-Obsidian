---
langage: Git
categorie: Versioning & Collaboration
niveau: Intermédiaire
tags:
  - git
  - github
  - remote
  - ssh
  - sync
projets_bts:
  - AP-PHP (eduQuiz)
  - Encyclopedie-Developpement-Obsidian
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[05 - Git - Conflits et Stash|← Conflits et Stash]] [[07 - Git - Workflows|Workflows →]]

# ☁️ Git — Dépôts Distants (`remote`), SSH et GitHub

## 1. Le pourquoi du comment : synchroniser son code à plusieurs (ou entre plusieurs PC)

> [!info] Pourquoi du comment
> Tant que tu utilises uniquement `git add` et `git commit`, tout reste sur ton disque dur dans `.git/`. Si ton PC tombe en panne, ton travail disparaît ; et tes coéquipiers ne voient rien de ce que tu as codé.
>
> En connectant ton dépôt local à un **dépôt distant (*remote*)** hébergé sur **GitHub**, **GitLab** ou un serveur Git privé, tu disposes à la fois d'une **sauvegarde externalisée**, d'un point de **synchronisation multi-PC**, et d'un espace de **collaboration structurée** (revue de code par *Pull Request*, protection de `main` et exécution automatique des tests CI/CD).

---

## 2. Gérer les dépôts distants (`git remote`)

Un **remote** est simplement un alias (par convention **`origin`**) qui pointe vers l'URL d'un dépôt distant. Lorsque tu fais un `git clone`, Git crée automatiquement le remote `origin`.

```bash
# Lister les dépôts distants et leurs URL (fetch et push)
git remote -v

# Associer un dépôt local créé avec git init à un dépôt vide sur GitHub
git remote add origin git@github.com:utilisateur/mon-projet.git

# Changer l'URL d'un remote (ex. passer de HTTPS à SSH)
git remote set-url origin git@github.com:utilisateur/mon-projet.git

# Ajouter un 2e remote (ex. dépôt d'origine d'un fork, nommé par convention "upstream")
git remote add upstream https://github.com/organisation/projet-source.git

# Supprimer un remote
git remote remove upstream
```

---

## 3. Authentification : HTTPS vs SSH

Pour pousser du code vers GitHub ou GitLab, tu dois prouver ton identité. Deux protocoles existent :

| Critère | **HTTPS** (`https://github.com/...`) | **SSH** (`git@github.com:...`) |
| :--- | :--- | :--- |
| **Authentification** | *Personal Access Token (PAT)* ou *Git Credential Manager* | Paire de clés cryptographiques (**Ed25519**) |
| **Confort au quotidien** | Bon avec gestionnaire d'identifiants, sinon token à renouveler | **Excellent** : zéro mot de passe à retaper une fois configuré |
| **Derrière un proxy d'école** | **Passe presque toujours** (port `443`) | Le port `22` est parfois bloqué par le pare-feu *(contournable sur port 443)* |

### Configurer rapidement une clé SSH pour GitHub

```bash
# 1. Générer une paire de clés moderne Ed25519 (voir [[09 - Linux - Réseau et SSH]])
ssh-keygen -t ed25519 -C "aubin@exemple.fr"

# 2. Afficher la clé PUBLIQUE (.pub) pour la copier dans GitHub → Settings → SSH Keys
cat ~/.ssh/id_ed25519.pub

# 3. Tester la connexion authentifiée à GitHub
ssh -T git@github.com
# Sortie attendue : Hi <ton-pseudo>! You've successfully authenticated...
```

---

## 4. Synchroniser : `fetch` vs `pull` vs `push`

C'est la distinction que tout développeur doit maîtriser parfaitement :

- **`git fetch`** : télécharge les nouveaux commits et nouvelles branches depuis `origin` dans ton dossier `.git/`, **sans jamais toucher à ton répertoire de travail ni à ta branche active**. C'est 100 % sans risque : tu peux inspecter les changements avant de les intégrer (`git log main..origin/main`).
- **`git pull`** : raccourci qui exécute **`git fetch` + `git merge`** (ou `git fetch` + `git rebase` avec `git pull --rebase`). Il modifie immédiatement ta branche locale.
- **`git push`** : envoie tes commits locaux vers le dépôt distant.

### Cycle collaboratif complet entre deux développeurs

```mermaid
sequenceDiagram
    participant A as Développeur A (local)
    participant GH as GitHub (origin)
    participant B as Développeur B (local)

    A->>A: git switch -c feature/quiz
    A->>A: Code + git add + git commit
    A->>GH: git push -u origin feature/quiz
    A->>GH: Ouvre une Pull Request vers main
    GH->>GH: CI GitHub Actions (tests / doc)
    B->>GH: Relit le code (Code Review) et approuve
    GH->>GH: Merge de la PR dans main
    B->>GH: git switch main && git pull
    GH-->>B: Récupère les nouveaux commits de main
```

### Commandes de synchronisation indispensables

```bash
# Premier push d'une nouvelle branche locale :
# -u (--set-upstream) lie la branche locale à origin/feature/quiz
# Ensuite, un simple "git push" ou "git pull" suffira sur cette branche !
git push -u origin feature/quiz

# Télécharger l'état distant sans toucher à tes fichiers, et nettoyer les branches supprimées
git fetch --prune

# Récupérer et fusionner les nouveautés de la branche suivie
git pull

# Variante très appréciée : récupérer en rejouant ses commits locaux au-dessus (évite un merge inutile)
git pull --rebase

# Supprimer une branche distante après fusion d'une Pull Request
git push origin --delete feature/quiz
```

---

> [!example] Dans tes projets BTS
> - Dans **`AP-PHP` (eduQuiz)**, chaque `push` sur `main`, `dev`, `dev-ali`, `dev-aubin` ainsi que chaque `pull_request` vers `main` ou `dev` déclenche automatiquement votre workflow GitHub Actions `.github/workflows/doxygen.yml` pour regénérer et vérifier la documentation HTML.
> - Pour **`Encyclopedie-Developpement-Obsidian`**, la synchronisation entre plusieurs PC repose sur le réflexe `git pull` avant d'éditer, puis `git add -A` → `git commit` → `git push` (automatisable via le plugin *Obsidian Git*).

> [!warning] Point de vigilance : `git push --force` vs `--force-with-lease`
> Après un `rebase` sur une branche personnelle déjà poussée, Git refuse un `git push` normal car l'historique distant diffère. **Évite `git push --force` (`-f`)**, qui écrase aveuglément le serveur même si quelqu'un a poussé entre-temps. Utilise toujours **`git push --force-with-lease`**, qui refuse l'opération si la branche distante a bougé depuis ton dernier `fetch` — et ne force **jamais** un push sur `main` !

---

> [!nav] Continuer la lecture
> [[05 - Git - Conflits et Stash|← Conflits et Stash]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[07 - Git - Workflows|Workflows →]]
