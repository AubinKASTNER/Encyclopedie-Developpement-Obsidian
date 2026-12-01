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
- [[YAML - Syntaxe, Types, Listes, Blocs et Pièges]] — Indentation par espaces, scalaires, listes et dictionnaires, blocs multi-lignes (`|`, `>`, `|-`, `|+`), commentaires `#` et les pièges légendaires de YAML (*Norway problem* `NO`, flottants `3.10`, octaux `06000`).

### 2. Factorisation DRY et cas réels BTS
- [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)]] — Ancres (`&`), alias (`*`), fusion (`<<:`), multi-documents (`---`) et décryptage ligne par ligne de tes vrais fichiers BTS (GitHub Actions `doxygen.yml`, Docker Compose `compose.yaml` et configuration Symfony `doctrine.yaml` / `security.yaml`).

### 3. Écosystème DevOps avancé et sécurité du parsing
- [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)]] — Manifestes Kubernetes (`Deployment`/`Service`), contrats OpenAPI 3.1, playbooks Ansible, validation (`yamllint`, JSON Schema) et faille critique **`yaml.load()` RCE** en Python vs **`yaml.safe_load()`** (avec exemples Go et JS).

---

## 📂 Cartographie de tes fichiers YAML en BTS

> [!example] Dans tes projets BTS
> Tu utilises déjà YAML dans les trois piliers de l'ingénierie logicielle moderne :
>
> | Projet | Fichier | Rôle concret |
> | :--- | :--- | :--- |
> | **AP-PHP** | `.github/workflows/doxygen.yml` | Pipeline CI/CD GitHub Actions (installation Doxygen/Graphviz, build HTML, upload d'artefact) |
> | **SymfonyProject** | `my_project/compose.yaml` & `compose.override.yaml` | Orchestration Docker locale : PostgreSQL 16 + Mailpit + healthchecks + volumes |
> | **SymfonyProject** | `my_project/config/packages/doctrine.yaml` & `security.yaml` | Configuration déclarative ORM, caches par environnement (`when@test`, `when@prod`) et pare-feu de sécurité |

---

## 🔗 Passerelles avec les autres fiches

- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] — Le pipeline Doxygen en contexte PHP
- [[PHP - Introduction à Symfony]] — Architecture et fichiers de configuration Symfony
- [[00 - Index JSON|Index JSON]] — Sous-ensemble strict de YAML 1.2 et schémas de validation
- [[00 - Index XML|Index XML]] — Alternative structurée pour les contrats stricts (`.csproj`, `phpunit.dist.xml`)
- [[00 - Accueil]] · [[00 - Index par Catégorie]]
