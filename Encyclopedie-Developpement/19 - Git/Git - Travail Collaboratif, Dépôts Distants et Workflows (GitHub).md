---
langage: Git
categorie: Versioning & Collaboration
niveau: Intermédiaire
tags:
  - git
  - github
  - remote
  - pull-request
  - workflow
  - ssh
projets_bts:
  - AP-PHP (eduQuiz)
  - Encyclopedie-Developpement-Obsidian
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[Git - Branches, Fusion (Merge), Rebase et Résolution de Conflits|← Branches & Merge]] [[Git - Annuler, Corriger, Déboguer et Outils Avancés|Annuler & Outils Avancés →]]

# Git — Travail Collaboratif, Dépôts Distants et Workflows (GitHub)

## Le pourquoi du comment : synchroniser son code à plusieurs (ou entre plusieurs PC)

> [!info] Pourquoi du comment
> Tant que tu utilises uniquement `git add` et `git commit`, tout reste sur ton disque dur dans `.git/`. Si ton PC tombe en panne, ton travail disparaît ; et tes coéquipiers ne voient rien de ce que tu as codé.
>
> En connectant ton dépôt local à un **dépôt distant (*remote*)** hébergé sur **GitHub**, **GitLab** ou un serveur Git privé, tu disposes à la fois d'une **sauvegarde externalisée**, d'un point de **synchronisation multi-PC**, et d'un espace de **collaboration structurée** (revue de code par *Pull Request*, protection de `main` et exécution automatique des tests CI/CD).

---

## Gérer les dépôts distants (`git remote`)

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

## Authentification : HTTPS vs SSH

Pour pousser du code vers GitHub ou GitLab, tu dois prouver ton identité. Deux protocoles existent :

| Critère | **HTTPS** (`https://github.com/...`) | **SSH** (`git@github.com:...`) |
| :--- | :--- | :--- |
| **Authentification** | *Personal Access Token (PAT)* ou *Git Credential Manager* | Paire de clés cryptographiques (**Ed25519**) |
| **Confort au quotidien** | Bon avec gestionnaire d'identifiants, sinon token à renouveler | **Excellent** : zéro mot de passe à retaper une fois configuré |
| **Derrière un proxy d'école** | **Passe presque toujours** (port `443`) | Le port `22` est parfois bloqué par le pare-feu *(contournable sur port 443)* |

### Configurer rapidement une clé SSH pour GitHub

```bash
# 1. Générer une paire de clés moderne Ed25519 (voir fiche Linux SSH)
ssh-keygen -t ed25519 -C "aubin@exemple.fr"

# 2. Afficher la clé PUBLIQUE (.pub) pour la copier dans GitHub → Settings → SSH Keys
cat ~/.ssh/id_ed25519.pub

# 3. Tester la connexion authentifiée à GitHub
ssh -T git@github.com
# Sortie attendue : Hi <ton-pseudo>! You've successfully authenticated...
```

---

## Synchroniser : `fetch` vs `pull` vs `push`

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

## Pull Request (PR) et Revue de Code : la routine professionnelle

Dans un projet sérieux, on **protège la branche `main`** (interdiction de pousser directement dessus). Toute évolution suit ce cycle en 6 étapes :

```bash
# 1. Partir d'un main parfaitement à jour
git switch main
git pull

# 2. Créer une branche dédiée au ticket / à la fonctionnalité
git switch -c feat/export-pdf

# 3. Développer avec des commits atomiques et propres
git add src/ExportPdf.php
git commit -m "feat(export): ajoute la génération de relevé PDF"

# 4. Pousser la branche sur GitHub
git push -u origin feat/export-pdf

# 5. Sur GitHub : ouvrir une Pull Request (PR) vers main (ou dev)
#    → La CI lance les tests automatiquement
#    → Un coéquipier relit le diff, commente et approuve
#    → Merge de la PR sur GitHub

# 6. Nettoyer en local après le merge
git switch main
git pull
git branch -d feat/export-pdf
```

---

## Les grands Workflows Git en entreprise

### 1. GitHub Flow (simple, agile, idéal pour le Web et les BTS)

Règle unique : **`main` est toujours déployable**. Pour chaque fonctionnalité ou correctif, on crée une branche courte, on ouvre une PR, la CI valide, on merge dans `main` et on déploie.

```mermaid
flowchart LR
    M1["main: C1"] --> M2["main: C2"]
    M1 --> F1["feat/login: F1"]
    F1 --> F2["feat/login: F2"]
    F2 -->|Pull Request + CI| M2
    M2 --> M3["main: C3 (Déploiement)"]
    M2 --> H1["fix/score: H1"]
    H1 -->|Pull Request + CI| M3
```

### 2. Git Flow (structuré pour les logiciels à versions planifiées)

Utilise deux branches permanentes (`main` pour la production, `develop` pour l'intégration) et trois types de branches temporaires (`feature/*`, `release/*`, `hotfix/*`).

```mermaid
flowchart LR
    MAIN1["main (v1.0)"] --> HOT["hotfix/v1.0.1"]
    HOT --> MAIN2["main (v1.0.1)"]
    HOT --> DEV2["develop"]

    MAIN1 --> DEV1["develop"]
    DEV1 --> FEAT["feature/panier"]
    FEAT --> DEV2
    DEV2 --> REL["release/v1.1"]
    REL --> MAIN3["main (v1.1)"]
    REL --> DEV3["develop"]
```

### Tableau comparatif des workflows

| Workflow | Complexité | Branches principales | Quand l'utiliser ? |
| :--- | :---: | :--- | :--- |
| **GitHub Flow** | Simple | `main` + branches courtes | Applications web, API, SaaS, déploiement continu, projets BTS |
| **Git Flow** | Élevée | `main`, `develop`, `feature/*`, `release/*`, `hotfix/*` | Logiciels desktop, apps mobiles, versions numérotées strictes |
| **Trunk-Based** | Très courte | `main` (+ branches de < 24h et *feature flags*) | Équipes expérimentées avec forte couverture de tests automatisés |

---

## Marquer les versions avec les Tags (SemVer)

Contrairement aux branches qui avancent, un **tag** est une étiquette **figée** sur un commit précis pour marquer une version livrée (convention **Semantic Versioning** : `vMAJEURE.MINEURE.CORRECTIF`, ex. `v1.4.2`).

```bash
# Créer un tag annoté (recommandé : contient auteur, date et message de release)
git tag -a v1.0.0 -m "Release v1.0.0 : première version stable d'eduQuiz"

# Lister les tags existants
git tag -l

# Inspecter un tag
git show v1.0.0

# IMPORTANT : git push n'envoie PAS les tags par défaut !
# Pousser un tag précis :
git push origin v1.0.0

# Ou pousser tous les tags locaux d'un coup :
git push origin --tags
```

---

> [!example] Dans tes projets BTS
> - Dans **`AP-PHP` (eduQuiz)**, chaque `push` sur `main`, `dev`, `dev-ali`, `dev-aubin` ainsi que chaque `pull_request` vers `main` ou `dev` déclenche automatiquement votre workflow GitHub Actions `.github/workflows/doxygen.yml` pour regénérer et vérifier la documentation HTML.
> - Pour **`Encyclopedie-Developpement-Obsidian`**, la synchronisation entre plusieurs PC repose sur le réflexe `git pull` avant d'éditer, puis `git add -A` → `git commit` → `git push` (automatisable via le plugin *Obsidian Git*).

> [!warning] Point de vigilance : `git push --force` vs `--force-with-lease`
> Après un `rebase` sur une branche personnelle déjà poussée, Git refuse un `git push` normal car l'historique distant diffère. **Évite `git push --force` (`-f`)**, qui écrase aveuglément le serveur même si quelqu'un a poussé entre-temps. Utilise toujours **`git push --force-with-lease`**, qui refuse l'opération si la branche distante a bougé depuis ton dernier `fetch` — et ne force **jamais** un push sur `main` !

---

## Liens connexes

- [[00 - Index Git|Index Git]] — Retour à l'index du cours Git
- [[Git - Branches, Fusion (Merge), Rebase et Résolution de Conflits]] — Fiche précédente : maîtriser `branch`, `merge` et `rebase`
- [[Git - Annuler, Corriger, Déboguer et Outils Avancés]] — Fiche suivante : réparer les erreurs, `reflog` et `bisect`
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] — Génération et sécurisation des clés SSH
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] — Exemple réel de pipeline GitHub Actions (`.github/workflows/doxygen.yml`)
- [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)]] — Syntaxe YAML des workflows GitHub Actions
- [[00 - Accueil]] — Retour à l'accueil de l'encyclopédie

> [!nav] Continuer la lecture
> [[Git - Branches, Fusion (Merge), Rebase et Résolution de Conflits|← Branches & Merge]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[Git - Annuler, Corriger, Déboguer et Outils Avancés|Annuler & Outils Avancés →]]
