# Encyclopédie du Développement — BTS SIO SLAM & Au-delà

Coffre **Obsidian** réunissant mes cours, mes projets BTS SIO (option SLAM) et mes fiches de référence en développement, modélisation et administration système.

- **102 fiches** structurées et reliées entre elles (`[[...]]`)
- **16 chapitres** (langages BTS, langages modernes, formats de données, diagrammes UML/Merise et Linux)
- **Explications « pourquoi du comment »**, extraits réels de projets BTS, compléments fondamentaux, concepts avancés et points de vigilance.

---

## Contenu de l'encyclopédie

### Point d'entrée
- **[Accueil (Menu principal)](Accueil/00%20-%20Sommaire/00%20-%20Accueil.md)** — Menu en boutons par langage et par catégorie
- **[Index par Catégorie](Accueil/00%20-%20Sommaire/00%20-%20Index%20par%20Cat%C3%A9gorie.md)** — Comparatif transversal (Connexion BDD, Boucles, POO, Concurrence, Sécurité, Tests…)

### Les 16 chapitres

| # | Chapitre | Fiches | Thèmes principaux |
| :-: | :--- | :-: | :--- |
| 01 | **[C♯ (.NET)](Accueil/01%20-%20C%E2%99%AF/_Index%20C%E2%99%AF.md)** | 10 | Bases, boucles, `List<T>` & LINQ, POO, héritage/interfaces, DLL & interop VB.NET, WinForms, ADO.NET |
| 02 | **[VB.NET](Accueil/02%20-%20VB.NET/_Index%20VB.NET.md)** | 5 | Bases, `Sub`/`Function`, DLL financière, WinForms (`Handles`), ADO.NET déconnecté & connecté |
| 03 | **[C++](Accueil/03%20-%20C%2B%2B/_Index%20C%2B%2B.md)** | 5 | Bases, boucles, fonctions, références `&` & pointeurs, tableaux 1D/2D & STL, POO |
| 04 | **[Python](Accueil/04%20-%20Python/_Index%20Python.md)** | 9 | Bases, fonctions/lambdas, listes/dicts/slicing, maths/matrices/graphes, POO, JSON/SMTP/SQLite, Scraping & PySide6, `unittest` |
| 05 | **[PHP & Symfony](Accueil/05%20-%20PHP/_Index%20PHP.md)** | 9 | Formulaires, sessions/auth, PDO & `mysqli`, POO/PSR-4, MVC, sécurité (XSS/CSRF/SQLi/RBAC), PHPUnit/CI, Symfony 8 |
| 06 | **[JavaScript](Accueil/06%20-%20JavaScript/_Index%20JavaScript.md)** | 5 | Bases ES6+, DOM & événements, UI/modales/timers, asynchrone & `fetch()` |
| 07 | **[HTML & CSS](Accueil/07%20-%20HTML%20%26%20CSS/_Index%20HTML%20%26%20CSS.md)** | 5 | HTML5 sémantique, formulaires IHM, Flexbox & CSS Grid, Responsive, variables & animations |
| 08 | **[SQL & BDD](Accueil/08%20-%20SQL%20%26%20Bases%20de%20Donn%C3%A9es/_Index%20SQL.md)** | 5 | Modélisation & 3FN, DDL (`CREATE TABLE`), DQL (`SELECT`/`JOIN`/`GROUP BY`), DML, transactions ACID & droits |
| 09 | **[Rust](Accueil/09%20-%20Rust/_Index%20Rust.md)** | 7 | Bases, Ownership/Borrowing/Lifetimes, Structs/Enums/`Result`, Traits/Itérateurs, SQLx & Axum, Concurrence & Tokio |
| 10 | **[TypeScript](Accueil/10%20-%20TypeScript/_Index%20TypeScript.md)** | 7 | Typage strict, Interfaces/POO, Génériques/Narrowing, Fetch + Zod & Express, Prisma/PostgreSQL, types avancés & Vitest |
| 11 | **[Go](Accueil/11%20-%20Go/_Index%20Go.md)** | 7 | Bases/`for`/`defer`, Slices/Maps/Structs, Interfaces implicites & génériques, `database/sql` & `pgx`, HTTP/REST, Goroutines & tests |
| 12 | **[JSON](Accueil/12%20-%20JSON/_Index%20JSON.md)** | 4 | Syntaxe RFC 8259 & `jq`, sérialisation multi-langages & REST, JSON Schema, JWT & `JSONB` PostgreSQL |
| 13 | **[YAML](Accueil/13%20-%20YAML/_Index%20YAML.md)** | 4 | Indentation, blocs `|`/`>`, pièges, ancres/alias, Docker/CI-CD/Symfony, Kubernetes/OpenAPI & sécurité `safe_load` |
| 14 | **[XML](Accueil/14%20-%20XML/_Index%20XML.md)** | 4 | DOM, attributs, `CDATA`, namespaces, DTD/XSD, XPath/XSLT, parsing DOM/SAX, SOAP/SVG & faille XXE |
| 15 | **[Diagrammes & Modélisation](Accueil/15%20-%20Diagrammes%20et%20Mod%C3%A9lisation/_Index%20Diagrammes.md)** | 7 | Contexte statique/dynamique, Cas d'utilisation UML, Classes UML, Séquence/Activité/États, Merise (MCD/MLD/MPD), Gantt/PERT & Architecture |
| 16 | **[OS — Linux](Accueil/16%20-%20OS/Linux/_Index%20Linux.md)** | 7 | Noyau/Shell/FHS, commandes utiles, utilisateurs & droits (`chmod`/`chown`/`sudo`), pipes/processus/`systemd`, réseau/SSH/UFW/LAMP, Bash & Cron |

---

## Installation et utilisation avec Obsidian

### 1. Cloner le dépôt
```bash
git clone https://github.com/AubinKASTNER/Encyclopedie-Developpement-Obsidian Developpement
```

### 2. Ouvrir le coffre dans Obsidian
1. Lance **Obsidian**.
2. Clique sur **Ouvrir un dossier en tant que coffre** (*Open folder as vault*).
3. Sélectionne le dossier `Developpement`.
4. Si Obsidian demande d'activer les **Modules complémentaires** (*Community plugins*), accepte : le thème, le CSS et les plugins déjà configurés se chargent automatiquement.

### 3. Configuration déjà incluse dans `.obsidian/`
- **Thème** : `Primary Simplified`
- **Snippet CSS personnalisé** : `.obsidian/snippets/dashboard.css` *(boutons de navigation, cartes cliquables sur l'accueil, blocs de code lisibles avec scroll horizontal)* — vérifier qu'il est activé dans **Paramètres → Apparence → Extraits de code CSS**.
- **Plugins configurés** : `Homepage`, `Omnisearch`, `Code Styler`, `Dataview`.
- **`.gitignore`** : ignore `.obsidian/workspace.json` et le cache local pour éviter les conflits Git entre plusieurs PC.

> **Conseil d'affichage :** passe en **Mode Lecture (`Ctrl + E`)** (ou définis *Vue de lecture* par défaut dans **Paramètres → Éditeur**) pour profiter pleinement des boutons, des tableaux et des diagrammes Mermaid.

---

## Synchronisation entre plusieurs PC (GitHub + Obsidian Git)

### Option automatique dans Obsidian *(recommandé)*
Sur chaque PC :
1. Va dans **Paramètres → Modules complémentaires → Parcourir**.
2. Installe et active le plugin **Git** (*Obsidian Git*).
3. Dans ses paramètres, configure :
   - **Auto pull on startup** : `Activé` *(récupère les dernières modifications dès l'ouverture)*
   - **Auto commit-and-sync interval** : `10` *(sauvegarde et pousse automatiquement toutes les 10 minutes)*
4. Pour forcer une synchronisation avant de changer de PC : `Ctrl + P` → **Git: Commit-and-sync**.

### Option manuelle en ligne de commande
```bash
# Récupérer les dernières modifications avant de travailler
git pull

# Envoyer tes modifications après édition
git add -A
git commit -m "Ajout / mise à jour de fiches"
git push
```

> **Bonne pratique :** synchronise toujours en fermant Obsidian sur le PC 1 avant d'éditer la même fiche sur le PC 2 afin d'éviter les conflits de fusion.

---

## Raccourcis utiles dans Obsidian

| Raccourci | Action |
| :--- | :--- |
| `Ctrl + O` | Ouvrir n'importe quelle fiche en tapant quelques lettres (`C#`, `PDO`, `SQLx`, `chmod`, `MCD`…) |
| `Ctrl + E` | Basculer entre **Mode Lecture** et **Mode Édition** |
| `Ctrl + Shift + F` | Rechercher un mot-clé ou un extrait de code dans tout le coffre |
| `Ctrl + Alt + ← / →` | Revenir à la fiche précédente / suivante dans l'historique |
| `Ctrl + Clic` | Ouvrir une fiche dans un nouvel onglet |
| `Ctrl + G` | Ouvrir la vue graphique des liens entre chapitres |

---

## Ajouter une nouvelle fiche (modèle)

Pour conserver la même présentation et une navigation cohérente, commence toute nouvelle fiche par ce modèle :

```markdown
---
langage: MonLangage
categorie: MaCatégorie
niveau: Fondamental
tags:
  - mon-tag
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[_Index MonLangage|Index MonLangage]] [[00 - Index par Catégorie|Catégories]]

# MonLangage — Titre de la fiche

> [!info] Pourquoi du comment
> Explication claire du concept et de son utilité.
```

Pense ensuite à ajouter le lien `[[...]]` de ta nouvelle fiche dans le `_Index` du chapitre correspondant et dans `00 - Accueil.md`.
