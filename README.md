# Encyclopédie du Développement — BTS SIO SLAM & Au-delà

Coffre **Obsidian** réunissant mes cours, mes projets BTS SIO (option SLAM) et mes fiches de référence en développement, modélisation et administration système.

- **117 fiches** structurées et reliées entre elles (`[[...]]`)
- **19 chapitres** (langages BTS, langages modernes, formats de données, diagrammes UML/Merise, Linux, Docker, Apache et Git)
- **Explications « pourquoi du comment »**, extraits réels de projets BTS, compléments fondamentaux, concepts avancés et points de vigilance.
- **[`agent.md`](agent.md)** à la racine : guide des conventions du coffre pour tout agent IA qui enrichit l'encyclopédie.

---

## Contenu de l'encyclopédie

### Point d'entrée
- **[Accueil (Menu principal)](Encyclopedie-Developpement/00%20-%20Sommaire/00%20-%20Accueil.md)** — Menu en boutons par langage et par catégorie
- **[Index par Catégorie](Encyclopedie-Developpement/00%20-%20Sommaire/00%20-%20Index%20par%20Cat%C3%A9gorie.md)** — Comparatif transversal (Connexion BDD, Boucles, POO, Concurrence, Sécurité, Tests…)

### Les 19 chapitres

| # | Chapitre | Fiches | Thèmes principaux |
| :-: | :--- | :-: | :--- |
| 01 | **[C♯ (.NET)](Encyclopedie-Developpement/01%20-%20C%E2%99%AF/00%20-%20Index%20C%E2%99%AF.md)** | 10 | Bases, boucles, `List<T>` & LINQ, POO, héritage/interfaces, DLL & interop VB.NET, WinForms, ADO.NET |
| 02 | **[VB.NET](Encyclopedie-Developpement/02%20-%20VB.NET/00%20-%20Index%20VB.NET.md)** | 5 | Bases, `Sub`/`Function`, DLL financière, WinForms (`Handles`), ADO.NET déconnecté & connecté |
| 03 | **[C++](Encyclopedie-Developpement/03%20-%20C%2B%2B/00%20-%20Index%20C%2B%2B.md)** | 5 | Bases, boucles, fonctions, références `&` & pointeurs, tableaux 1D/2D & STL, POO |
| 04 | **[Python](Encyclopedie-Developpement/04%20-%20Python/00%20-%20Index%20Python.md)** | 9 | Bases, fonctions/lambdas, listes/dicts/slicing, maths/matrices/graphes, POO, JSON/SMTP/SQLite, Scraping & PySide6, `unittest` |
| 05 | **[PHP & Symfony](Encyclopedie-Developpement/05%20-%20PHP/00%20-%20Index%20PHP.md)** | 9 | Formulaires, sessions/auth, PDO & `mysqli`, POO/PSR-4, MVC, sécurité (XSS/CSRF/SQLi/RBAC), PHPUnit/CI, Symfony 8 |
| 06 | **[JavaScript](Encyclopedie-Developpement/06%20-%20JavaScript/00%20-%20Index%20JavaScript.md)** | 5 | Bases ES6+, DOM & événements, UI/modales/timers, asynchrone & `fetch()` |
| 07 | **[HTML & CSS](Encyclopedie-Developpement/07%20-%20HTML%20%26%20CSS/00%20-%20Index%20HTML%20%26%20CSS.md)** | 5 | HTML5 sémantique, formulaires IHM, Flexbox & CSS Grid, Responsive, variables & animations |
| 08 | **[SQL & BDD](Encyclopedie-Developpement/08%20-%20SQL%20%26%20Bases%20de%20Donn%C3%A9es/00%20-%20Index%20SQL.md)** | 5 | Modélisation & 3FN, DDL (`CREATE TABLE`), DQL (`SELECT`/`JOIN`/`GROUP BY`), DML, transactions ACID & droits |
| 09 | **[Rust](Encyclopedie-Developpement/09%20-%20Rust/00%20-%20Index%20Rust.md)** | 7 | Bases, Ownership/Borrowing/Lifetimes, Structs/Enums/`Result`, Traits/Itérateurs, SQLx & Axum, Concurrence & Tokio |
| 10 | **[TypeScript](Encyclopedie-Developpement/10%20-%20TypeScript/00%20-%20Index%20TypeScript.md)** | 7 | Typage strict, Interfaces/POO, Génériques/Narrowing, Fetch + Zod & Express, Prisma/PostgreSQL, types avancés & Vitest |
| 11 | **[Go](Encyclopedie-Developpement/11%20-%20Go/00%20-%20Index%20Go.md)** | 7 | Bases/`for`/`defer`, Slices/Maps/Structs, Interfaces implicites & génériques, `database/sql` & `pgx`, HTTP/REST, Goroutines & tests |
| 12 | **[JSON](Encyclopedie-Developpement/12%20-%20JSON/00%20-%20Index%20JSON.md)** | 4 | Syntaxe RFC 8259 & `jq`, sérialisation multi-langages & REST, JSON Schema, JWT & `JSONB` PostgreSQL |
| 13 | **[YAML](Encyclopedie-Developpement/13%20-%20YAML/00%20-%20Index%20YAML.md)** | 4 | Indentation, blocs `|`/`>`, pièges, ancres/alias, Docker/CI-CD/Symfony, Kubernetes/OpenAPI & sécurité `safe_load` |
| 14 | **[XML](Encyclopedie-Developpement/14%20-%20XML/00%20-%20Index%20XML.md)** | 4 | DOM, attributs, `CDATA`, namespaces, DTD/XSD, XPath/XSLT, parsing DOM/SAX, SOAP/SVG & faille XXE |
| 15 | **[Diagrammes & Modélisation](Encyclopedie-Developpement/15%20-%20Diagrammes%20et%20Mod%C3%A9lisation/00%20-%20Index%20Diagrammes.md)** | 7 | Contexte statique/dynamique, Cas d'utilisation UML, Classes UML, Séquence/Activité/États, Merise (MCD/MLD/MPD), Gantt/PERT & Architecture |
| 16 | **[OS — Linux](Encyclopedie-Developpement/16%20-%20OS/Linux/00%20-%20Index%20Linux.md)** | 7 | Noyau/Shell/FHS, commandes utiles, utilisateurs & droits (`chmod`/`chown`/`sudo`), pipes/processus/`systemd`, réseau/SSH/UFW/LAMP, Bash & Cron |
| 17 | **[Docker](Encyclopedie-Developpement/17%20-%20Docker/00%20-%20Index%20Docker.md)** | 5 | Concepts & commandes, Dockerfile & builds multi-étapes, volumes, réseaux, Docker Compose (`compose.yaml`), sécurité & production |
| 18 | **[Apache](Encyclopedie-Developpement/18%20-%20Apache/00%20-%20Index%20Apache.md)** | 5 | Fonctionnement & `/etc/apache2`, VirtualHosts & PHP-FPM, `.htaccess` & `mod_rewrite`, HTTPS (Certbot), Reverse Proxy & sécurité |
| 19 | **[Git](Encyclopedie-Developpement/19%20-%20Git/00%20-%20Index%20Git.md)** | 5 | Zones & commandes de base, `.gitignore`, branches/`merge`/`rebase`/conflits/`stash`, GitHub/SSH/PR/workflows, `reset`/`revert`/`reflog`/`bisect` |

---

## Installation et utilisation avec Obsidian

### 1. Cloner le dépôt
```bash
git clone https://github.com/AubinKASTNER/Encyclopedie-Developpement-Obsidian Encyclopedie-Developpement
```

### 2. Ouvrir le coffre dans Obsidian
1. Lance **Obsidian**. (vous pouvez le trouvez [ici](https://obsidian.md/download))
2. Clique sur **Ouvrir un dossier en tant que coffre** (*Open folder as vault*).
3. Sélectionne le sous-dossier **`Encyclopedie-Developpement/Encyclopedie-Developpement`** *(et non la racine `Encyclopedie-Developpement` : ainsi Obsidian n'affiche **que l'encyclopédie**, sans `README.md` ni `agent.md`)*.
4. Si Obsidian demande d'activer les **Modules complémentaires** (*Community plugins*), accepte : le thème, le CSS et les plugins déjà configurés dans `Encyclopedie-Developpement/.obsidian/` se chargent automatiquement.

### 3. Configuration déjà incluse dans `Encyclopedie-Developpement/.obsidian/`
- **Thème** : `Primary Simplified`
- **Snippet CSS personnalisé** : `Encyclopedie-Developpement/.obsidian/snippets/dashboard.css` *(boutons de navigation, cartes cliquables sur l'accueil, blocs de code lisibles avec scroll horizontal)* — vérifier qu'il est activé dans **Paramètres → Apparence → Extraits de code CSS**.
- **Plugins configurés** : `Homepage` (ouvre directement `00 - Sommaire/00 - Accueil.md`), `Omnisearch`, `Code Styler`, `Dataview`, `Obsidian Git`.
- **`.gitignore`** (à la racine du dépôt) : ignore `Encyclopedie-Developpement/.obsidian/workspace.json` et le cache local pour éviter les conflits Git entre plusieurs PC.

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

### Utilisation derrière un proxy (école / entreprise)
Si tu rencontres l'erreur `Failed to connect to github.com:443` lors d'un `push` ou d'un `pull` via **Obsidian Git** (même si un plugin comme *Global Proxy* est activé dans Obsidian), c'est parce que le binaire `git` lancé en arrière-plan n'utilise pas le proxy d'Obsidian.

Configure le proxy **localement** pour ce dépôt (le fichier `.git/config` n'est jamais poussé sur GitHub, donc tes autres PC ne sont pas impactés) :

```bash
# Activer le proxy (remplace <IP_PROXY>:<PORT> par ton proxy, ex: 10.x.x.x:3128)
git config http.proxy http://<IP_PROXY>:<PORT>

# Si le proxy demande une authentification :
git config http.proxy http://<UTILISATEUR>:<MOT_DE_PASSE>@<IP_PROXY>:<PORT>
```

Si tu utilises un PC portable et que tu rentres sur un réseau **sans proxy** (maison, partage de connexion), désactive-le simplement avec :

```bash
git config --unset http.proxy
```

> **Note :** utilise bien le préfixe `http://` (et non `https://`) pour `http.proxy` avec les proxys HTTP classiques (type Squid sur le port `3128`).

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
> [[00 - Accueil|Accueil]] [[00 - Index MonLangage|Index MonLangage]] [[00 - Index par Catégorie|Catégories]]

# MonLangage — Titre de la fiche

> [!info] Pourquoi du comment
> Explication claire du concept et de son utilité.
```

Pense ensuite à ajouter le lien `[[...]]` de ta nouvelle fiche dans l'`Index` du chapitre correspondant et dans `00 - Accueil.md`.
