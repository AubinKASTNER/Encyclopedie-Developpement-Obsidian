---
langage: YAML
aliases:
  - "Index YML"
  - "YML"
categorie: Index
niveau: Fondamental
tags:
  - yaml
  - yml
  - index
  - configuration
  - devops
  - bts-sio
projets_bts:
  - AP-PHP
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# ⚙️ Index — YAML (YAML Ain't Markup Language)

> [!info] Pourquoi du comment
> **YAML** (*YAML Ain't Markup Language*) est un format de sérialisation pensé avant tout pour la **lisibilité humaine**. Sur-ensemble officiel de JSON depuis sa version 1.2, il élimine les accolades et guillemets superflus au profit d'une indentation claire et de commentaires natifs. Il est devenu la langue maternelle du DevOps, de la CI/CD et de frameworks comme Symfony.

---

## 🗺️ Parcours de lecture recommandé

### 1. Syntaxe, blocs multi-lignes et pièges célèbres
- [[01 - YAML - Syntaxe]] — Indentation par espaces, scalaires, listes et dictionnaires, blocs multi-lignes (`|`, `>`, `|-`, `|+`), commentaires `#` et différence `.yaml` / `.yml`.
- [[02 - YAML - Pièges]] — Les pièges légendaires de YAML (*Norway problem* `NO`, flottants `3.10`, octaux `06000`, caractères réservés) et choix des guillemets.

### 2. Factorisation DRY et cas réels BTS
- [[03 - YAML - Ancres et Alias]] — Ancres (`&`), alias (`*`), fusion (`<<:`) et multi-documents (`---` / `...`).
- [[04 - YAML - Cas Réels]] — Décryptage ligne par ligne de tes vrais fichiers BTS : GitHub Actions (`doxygen.yml`), Docker Compose (`compose.yaml`) et Symfony (`doctrine.yaml` / `security.yaml`).

### 3. Écosystème DevOps avancé et sécurité du parsing
- [[05 - YAML - DevOps]] — Manifestes Kubernetes (`Deployment`/`Service`), contrats OpenAPI 3.1, playbooks Ansible et validation (`yamllint`, JSON Schema).
- [[06 - YAML - Parsing et Sécurité]] — Faille critique **`yaml.load()` RCE** en Python vs **`yaml.safe_load()`**, parsing sécurisé en Go et JS, et protection contre la bombe à alias.

---

## 📂 Cartographie de tes fichiers YAML en BTS

> [!example] Dans tes projets BTS
> Tu utilises déjà YAML dans les trois piliers de l'ingénierie logicielle moderne :
>
> | Projet | Fichier | Rôle concret | Fiche associée |
> | :--- | :--- | :--- | :--- |
> | **AP-PHP** | `.github/workflows/doxygen.yml` | Pipeline CI/CD GitHub Actions (installation Doxygen/Graphviz, build HTML, upload d'artefact) | [[01 - YAML - Syntaxe]] · [[04 - YAML - Cas Réels]] |
> | **SymfonyProject** | `my_project/compose.yaml` & `compose.override.yaml` | Orchestration Docker locale : PostgreSQL 16 + Mailpit + healthchecks + volumes | [[03 - YAML - Ancres et Alias]] · [[04 - YAML - Cas Réels]] |
> | **SymfonyProject** | `my_project/config/packages/doctrine.yaml` & `security.yaml` | Configuration déclarative ORM, caches par environnement (`when@test`, `when@prod`) et pare-feu de sécurité | [[02 - YAML - Pièges]] · [[04 - YAML - Cas Réels]] |
