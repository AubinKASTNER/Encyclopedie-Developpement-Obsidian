---
langage: Git
categorie: Versioning & Collaboration
niveau: Intermédiaire
tags:
  - git
  - pull-request
  - workflow
  - github-flow
  - git-flow
  - tags
  - semver
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[06 - Git - GitHub|← GitHub]] [[08 - Git - Annuler|Annuler →]]

# 🔄 Git — Pull Requests, Workflows et Tags (SemVer)

## 1. Pull Request (PR) et Revue de Code : la routine professionnelle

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

## 2. Les grands Workflows Git en entreprise

### GitHub Flow (simple, agile, idéal pour le Web et les BTS)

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

### Git Flow (structuré pour les logiciels à versions planifiées)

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

## 3. Marquer les versions avec les Tags (SemVer)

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

> [!nav] Continuer la lecture
> [[06 - Git - GitHub|← GitHub]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[08 - Git - Annuler|Annuler →]]
