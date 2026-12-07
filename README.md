# Encyclopédie du Développement — BTS SIO SLAM & Au-delà

Coffre **Obsidian** réunissant mes cours, mes projets BTS SIO (option SLAM) et mes fiches de référence en développement, modélisation et administration système.

- **225 notes** (`204` fiches atomiques courtes + `20` index de chapitres + `1` accueil) structurées et reliées entre elles (`[[...]]`)
- **20 chapitres** organisés en **6 pôles thématiques** (`Programmation`, `Bases de Données`, `Formats de Données`, `Conception & Modélisation`, `OS`, `Infrastructure & DevOps`)
- **Format atomique** (`NN - Langage - Titre court.md`) : 1 notion précise par fiche, classée dans l'ordre d'apprentissage
- **Explications « pourquoi du comment »**, extraits propres et fonctionnels de projets BTS (anonymisés RGPD), compléments fondamentaux, concepts avancés et bonnes pratiques générales
- **[`agent.md`](agent.md)** à la racine : guide des conventions du coffre pour tout agent IA qui maintient ou enrichit l'encyclopédie

---

## Contenu de l'encyclopédie

### Point d'entrée
- **[Accueil (Menu principal)](Encyclopedie-Developpement/00%20-%20Sommaire/00%20-%20Accueil.md)** — Menu par langage, par catégorie et cartographie des projets BTS

### Arborescence et les 20 chapitres

#### `01 - Programmation/`
| Chapitre | Notes | Thèmes principaux |
| :--- | :-: | :--- |
| **[C♯ (.NET)](Encyclopedie-Developpement/01%20-%20Programmation/C%E2%99%AF/00%20-%20Index%20C%E2%99%AF.md)** | 17 | Bases, Console, Conditions, Boucles, Tableaux, Listes, LINQ, Classes, Héritage, Interfaces, DLL, WinForms, ADO.NET, Dates, Exceptions, Fichiers |
| **[VB.NET](Encyclopedie-Developpement/01%20-%20Programmation/VB.NET/00%20-%20Index%20VB.NET.md)** | 9 | Bases, Conditions, Boucles, Fonctions (`Sub`/`Function`), POO & DLL, WinForms (`Handles`), Dates, ADO.NET |
| **[C++](Encyclopedie-Developpement/01%20-%20Programmation/C%2B%2B/00%20-%20Index%20C%2B%2B.md)** | 12 | Bases, Entrées-Sorties, Conditions, Boucles, Fonctions (`&`), Pointeurs, Tableaux 1D/2D, STL, Fichiers, Classes, Héritage |
| **[Python](Encyclopedie-Developpement/01%20-%20Programmation/Python/00%20-%20Index%20Python.md)** | 18 | Bases, Conditions, Boucles, Exceptions, Fonctions, Lambdas, Listes & Slicing, Dicts & Sets, Maths & Matrices, Graphes, POO, Fichiers/JSON, Dates/SMTP, SQLite, Web Scraping, PySide6, Tests (`unittest`) |
| **[PHP & Symfony](Encyclopedie-Developpement/01%20-%20Programmation/PHP/00%20-%20Index%20PHP.md)** | 15 | Bases, Fonctions, Formulaires, Sessions, Authentification, PDO, POO, Namespaces/PSR-4, MVC, Routage, Sécurité (XSS/CSRF/SQLi/RBAC), PHPUnit, Doxygen & CI, Symfony 8 |
| **[JavaScript](Encyclopedie-Developpement/01%20-%20Programmation/JavaScript/00%20-%20Index%20JavaScript.md)** | 11 | Bases, Conditions, Boucles, Fonctions, DOM, Événements, UI & Modales, Timers & Storage, ES6+, Async & Fetch |
| **[HTML & CSS](Encyclopedie-Developpement/01%20-%20Programmation/HTML%20%26%20CSS/00%20-%20Index%20HTML%20%26%20CSS.md)** | 9 | HTML Sémantique, Accessibilité (RGAA), Formulaires, Sélecteurs CSS, Box Model, Flexbox & Grid, Responsive, Variables & Animations |
| **[Rust](Encyclopedie-Developpement/01%20-%20Programmation/Rust/00%20-%20Index%20Rust.md)** | 13 | Bases, Conditions & Boucles, Ownership, Lifetimes, Structs & Enums, Erreurs (`Result`), Traits & Génériques, Collections, SQLx, Axum, Concurrence, Async (Tokio) |
| **[TypeScript](Encyclopedie-Developpement/01%20-%20Programmation/TypeScript/00%20-%20Index%20TypeScript.md)** | 12 | Bases, Typage, Interfaces & Types, Classes, Génériques, Narrowing, Async & Fetch, Express & Zod, Prisma, Types Avancés, Tests (Vitest) |
| **[Go](Encyclopedie-Developpement/01%20-%20Programmation/Go/00%20-%20Index%20Go.md)** | 12 | Bases, Conditions & Boucles, Fonctions (`defer`), Slices & Maps, Pointeurs & Structs, Interfaces, Génériques, Base de Données (`database/sql`, `pgx`), HTTP & REST, Goroutines, Tests |
| **[Ruby](Encyclopedie-Developpement/01%20-%20Programmation/Ruby/00%20-%20Index%20Ruby.md)** | 11 | Bases, Conditions & Pattern Matching, Boucles, Méthodes (`?`/`!`), Collections (`Enumerable`), Blocs & Procs, Classes, Modules & Héritage, Exceptions & Fichiers, Gems, RSpec & Rails |

#### `02 - Bases de Données/`
| Chapitre | Notes | Thèmes principaux |
| :--- | :-: | :--- |
| **[SQL & BDD](Encyclopedie-Developpement/02%20-%20Bases%20de%20Donn%C3%A9es/SQL/00%20-%20Index%20SQL.md)** | 11 | Modélisation, Normalisation (3FN), DDL, Contraintes, `SELECT`, Jointures, Agrégations, DML, Transactions ACID, Sécurité & DCL |

#### `03 - Formats de Données/`
| Chapitre | Notes | Thèmes principaux |
| :--- | :-: | :--- |
| **[JSON](Encyclopedie-Developpement/03%20-%20Formats%20de%20Donn%C3%A9es/JSON/00%20-%20Index%20JSON.md)** | 7 | Syntaxe (RFC 8259), Outils (`jq`), Sérialisation multi-langages, API REST, JSON Schema, JWT & `JSONB` |
| **[YAML](Encyclopedie-Developpement/03%20-%20Formats%20de%20Donn%C3%A9es/YAML/00%20-%20Index%20YAML.md)** | 7 | Syntaxe, Pièges (`Norway problem`), Ancres & Alias, Cas Réels (Docker, CI/CD, Symfony), DevOps (K8s, OpenAPI, Ansible), Parsing & Sécurité (`safe_load`) |
| **[XML](Encyclopedie-Developpement/03%20-%20Formats%20de%20Donn%C3%A9es/XML/00%20-%20Index%20XML.md)** | 7 | Syntaxe & `CDATA`, Namespaces, DTD & XSD, XPath & XSLT, Parsing (DOM/SAX/StAX), Sécurité XXE |

#### `04 - Conception & Modélisation/`
| Chapitre | Notes | Thèmes principaux |
| :--- | :-: | :--- |
| **[Diagrammes](Encyclopedie-Developpement/04%20-%20Conception%20%26%20Mod%C3%A9lisation/Diagrammes/00%20-%20Index%20Diagrammes.md)** | 11 | Contexte statique/dynamique, Use Case UML, Classes UML, Séquence, Activité, États-Transitions, MCD, MLD & MPD, Gantt & PERT, Architecture 3-tiers/LAMP |

#### `05 - OS/`
| Chapitre | Notes | Thèmes principaux |
| :--- | :-: | :--- |
| **[Linux](Encyclopedie-Developpement/05%20-%20OS/Linux/00%20-%20Index%20Linux.md)** | 13 | Noyau & FHS, Commandes, Recherche & Archives, Utilisateurs, Droits (`chmod`/`chown`/ACL), Flux & Pipes, Processus, `systemd`, Réseau & SSH, Pare-feu & LAMP, Bash, Cron |

#### `06 - Infrastructure & DevOps/`
| Chapitre | Notes | Thèmes principaux |
| :--- | :-: | :--- |
| **[Docker](Encyclopedie-Developpement/06%20-%20Infrastructure%20%26%20DevOps/Docker/00%20-%20Index%20Docker.md)** | 10 | Concepts, Commandes, Dockerfile, Multi-Stage, Volumes, Réseaux, Docker Compose, Sécurité, Débogage |
| **[Apache](Encyclopedie-Developpement/06%20-%20Infrastructure%20%26%20DevOps/Apache/00%20-%20Index%20Apache.md)** | 9 | Installation, Arborescence `/etc/apache2`, VirtualHosts, PHP-FPM, `.htaccess`, `mod_rewrite`, HTTPS (Certbot), Reverse Proxy |
| **[Git](Encyclopedie-Developpement/06%20-%20Infrastructure%20%26%20DevOps/Git/00%20-%20Index%20Git.md)** | 10 | Concepts & Zones, Commandes, Branches, Merge & Rebase, Conflits & Stash, GitHub & SSH, Workflows & Tags, Annuler (`restore`/`reset`/`revert`/`reflog`), Outils Avancés (`bisect`, hooks) |

---

## Installation et utilisation avec Obsidian

### 1. Cloner le dépôt
```bash
git clone https://github.com/AubinKASTNER/Encyclopedie-Developpement-Obsidian Encyclopedie-Developpement
```

### 2. Ouvrir le coffre dans Obsidian
1. Lance **Obsidian** ([télécharger ici](https://obsidian.md/download)).
2. Clique sur **Ouvrir un dossier en tant que coffre** (*Open folder as vault*).
3. Sélectionne le sous-dossier **`Encyclopedie-Developpement/Encyclopedie-Developpement`** *(et non la racine `Encyclopedie-Developpement` : ainsi Obsidian n'affiche **que l'encyclopédie**, sans `README.md` ni `agent.md`)*.
4. Si Obsidian demande d'activer les **Modules complémentaires** (*Community plugins*), accepte : le thème, le CSS et les plugins déjà configurés dans `Encyclopedie-Developpement/.obsidian/` se chargent automatiquement.

### 3. Configuration déjà incluse dans `Encyclopedie-Developpement/.obsidian/`
- **Thème** : `Primary Simplified`
- **Snippet CSS personnalisé** : `Encyclopedie-Developpement/.obsidian/snippets/dashboard.css` *(boutons de navigation, cartes cliquables sur l'accueil, blocs de code lisibles avec scroll horizontal)* — vérifier qu'il est activé dans **Paramètres → Apparence → Extraits de code CSS**.
- **Plugins configurés** : `Homepage` (ouvre directement `00 - Sommaire/00 - Accueil.md`), `Omnisearch`, `Code Styler`, `Dataview`, `Obsidian Git`.
- **Vue Graphique** : couleurs dédiées par dossier configurées dans `Encyclopedie-Developpement/.obsidian/graph.json`.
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
| `Ctrl + O` | Ouvrir n'importe quelle fiche en tapant quelques lettres (`C#`, `PDO`, `SQLx`, `Ruby`, `chmod`, `MCD`…) |
| `Ctrl + E` | Basculer entre **Mode Lecture** et **Mode Édition** |
| `Ctrl + Shift + F` | Rechercher un mot-clé ou un extrait de code dans tout le coffre |
| `Ctrl + Alt + ← / →` | Revenir à la fiche précédente / suivante dans l'historique |
| `Ctrl + Clic` | Ouvrir une fiche dans un nouvel onglet |
| `Ctrl + G` | Ouvrir la vue graphique des liens entre chapitres |

---

## Ajouter une nouvelle fiche (modèle)

Nomme chaque fiche au format **`NN - <Langage> - <Titre court>.md`** (1 à 2 mots maximum pour le titre, dans l'ordre d'apprentissage, sans section « Liens connexes » en bas de page) :

```markdown
---
langage: MonLangage
categorie: MaCatégorie
niveau: Fondamental
tags:
  - mon-langage
  - mon-concept
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index MonLangage|Index MonLangage]] · [[NN - MonLangage - Prec|← Précédent]] [[NN - MonLangage - Suiv|Suivant →]]

# MonLangage — Titre court

> [!info] Pourquoi du comment
> Explication claire du concept et de son utilité.

---

> [!nav] Continuer la lecture
> [[NN - MonLangage - Prec|← Précédent]] [[00 - Index MonLangage|Index MonLangage]] [[00 - Accueil|Accueil]] [[NN - MonLangage - Suiv|Suivant →]]
```

Pense ensuite à ajouter le lien `[[...]]` dans le `00 - Index <Chapitre>.md` correspondant, dans `00 - Accueil.md`, et à mettre à jour `README.md`.
