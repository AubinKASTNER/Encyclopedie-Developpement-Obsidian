---
langage: Python
categorie: Index
niveau: Fondamental
tags:
  - python
  - index
  - bts-sio
projets_bts:
  - AgendaCoachSportif
  - QuizMathFariat
  - ScrapperFariah
  - Agenda (PySide6)
  - Tirage au sort
  - Calcul Matriciel & Graphes
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🐍 Index — Python

> [!info] Pourquoi du comment
> **Python** est un langage interprété, dynamiquement typé et multiparadigme (impératif, orienté objet, fonctionnel). En BTS SIO (et particulièrement en mathématiques pour l'informatique et en projets d'automatisation), il brille par sa syntaxe épurée, sa bibliothèque standard extrêmement riche (`json`, `datetime`, `smtplib`, `sqlite3`, `unittest`...) et son écosystème scientifique et applicatif (`requests`, `BeautifulSoup`, `PySide6`, `numpy`).

---

## 🗺️ Parcours de lecture recommandé

### 1. Les fondamentaux du langage
- [[Python - Bases, Conditions, Boucles et Exceptions]] — Types primitifs, chaînes et f-strings, `if/elif/else`, `match/case`, boucles `for`/`while`, gestion d'erreurs `try/except/else/finally`, expressions régulières (`re`) et `logging`.
- [[Python - Fonctions, Récursivité et Lambdas]] — Définition de fonctions, paramètres par défaut/nommés, `*args`/`**kwargs`, unpacking, récursivité, lambdas, générateurs (`yield`), décorateurs et typage (`type hints`).
- [[Python - Structures de Données (Listes, Dicts, Sets, Slicing)]] — Listes, tuples, dictionnaires, ensembles (`set`), compréhensions 1D/2D, slicing (`[debut:fin:pas]`) et pièges d'aliasing mémoire.

### 2. Algorithmique & Programmation Orientée Objet
- [[Python - Algorithmique Mathématique, Matrices et Graphes]] — Euclide, Bézout, Syracuse, tirage sans remise, calcul matriciel (déterminant, inverse, systèmes linéaires), graphes pondérés, BFS/DFS/Dijkstra et ouverture vers `numpy`/`matplotlib`.
- [[Python - POO en Python]] — Classes, attributs privés (`__name`), `@property`, méthodes spéciales (`__str__`, `__repr__`, `__eq__`), héritage avec `super()`, `@dataclass`, classes abstraites (`ABC`).

### 3. Projets concrets, persistance & qualité logicielle
- [[Python - Fichiers, JSON, Dates, SMTP et SQLite]] — Lecture/écriture sécurisée (`with open`), JSON, fichiers `.env`, `datetime`/`timedelta`, envoi d'e-mails SMTP, `pathlib`, CSV et base de données locale `sqlite3`.
- [[Python - Web Scraping et Interfaces Graphiques (PySide6)]] — Requêtes HTTP avec `requests`, extraction HTML avec `BeautifulSoup`, interfaces desktop Qt avec `PySide6` (widgets, layouts, signaux & slots).
- [[Python - Tests Unitaires et Mocking (unittest)]] — Tests isolés avec `unittest.TestCase`, `setUp`/`tearDown`, dossiers temporaires, mocking (`patch`, `MagicMock`), introduction à `pytest` et gestion d'environnement (`venv`).

---

## 📂 Cartographie de tes projets BTS en Python

> [!example] Dans tes projets BTS
> Tu as pratiqué Python dans deux grands dossiers de ton espace `/mnt/c/BTS/MATH/` :
>
> | Projet / Dossier | Emplacement | Notions phares pratiquées |
> | :--- | :--- | :--- |
> | **AgendaCoachSportif** | `MATH/Projet/AgendaCoachSportif/` | Architecture propre, JSON, `.env`, `datetime`, `smtplib`, RGPD (`chmod 0o600`), `unittest` + `mock` |
> | **QuizMathFariat** | `MATH/Projet/QuizMathFariat/` | Validation de saisie (`try/except`), classe `Question` avec encapsulation `__attribut` |
> | **ScrapperFariah** | `MATH/Projet/Scrapper/ScrapperFariah/` | Web scraping HTTP (`requests` + `BeautifulSoup`), dictionnaires |
> | **Agenda (PySide6)** | `MATH/Projet/Agenda/` | POO (`Client`, `RendezVous`), GUI Qt (`PySide6`, signaux/slots, héritage `QWidget`) |
> | **Tirage au sort** | `MATH/Projet/Tirage au sort/` | Boucle de saisie robuste, tirage sans remise (et piège d'aliasing de liste !) |
> | **Maths & Algo** | `MATH/Python/` | Euclide/Bézout, Syracuse, matrices 2x2 et 3x3, graphes pondérés, CCF blancs |

---

## 🔗 Liens connexes
- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[00 - Index SQL|Index SQL]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]]
