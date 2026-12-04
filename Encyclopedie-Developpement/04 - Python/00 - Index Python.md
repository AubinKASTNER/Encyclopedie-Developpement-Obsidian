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
- [[01 - Python - Bases]] — Types primitifs, constantes, chaînes de caractères, f-strings et expressions régulières (`re`).
- [[02 - Python - Conditions]] — `if/elif/else`, opérateurs logiques, comparaisons chaînées, ternaire et `match/case`.
- [[03 - Python - Boucles]] — Boucles `while`/`while True`, `for`, `range()`, `enumerate()` et pièges classiques.
- [[04 - Python - Exceptions]] — Gestion d'erreurs `try/except/else/finally`, `raise` et journalisation (`logging`).
- [[05 - Python - Fonctions]] — Définition, paramètres par défaut/nommés, `*args`/`**kwargs`, unpacking, récursivité et *type hints*.
- [[06 - Python - Lambdas]] — Fonctions anonymes `lambda`, `map`/`filter`/`zip`/`any`/`all`, générateurs (`yield`) et décorateurs.

### 2. Structures de données, Algorithmique & POO
- [[07 - Python - Listes et Slicing]] — Listes, tuples, slicing (`[debut:fin:pas]`), compréhensions 1D/2D et pièges d'aliasing mémoire.
- [[08 - Python - Dicts et Sets]] — Dictionnaires (`dict`), ensembles (`set`), opérations ensemblistes et compréhensions.
- [[09 - Python - Maths et Matrices]] — Euclide, Bézout, Syracuse, tirage sans remise, calcul matriciel (déterminant, inverse, systèmes linéaires) et `numpy`/`matplotlib`.
- [[10 - Python - Graphes]] — Modélisation par listes d'adjacence (`Graphe`, `GraphePondere`) et parcours BFS, DFS et Dijkstra.
- [[11 - Python - POO]] — Classes, attributs privés (`__name`), `@property`, méthodes spéciales (`__str__`, `__repr__`, `__eq__`), héritage avec `super()`, `@dataclass` et classes abstraites (`ABC`).

### 3. Persistance, Web, Interfaces & Qualité logicielle
- [[12 - Python - Fichiers et JSON]] — Lecture/écriture sécurisée (`with open`), `pathlib`, JSON et RGPD (`chmod 0o600`), fichiers `.env` et CSV.
- [[13 - Python - Dates et SMTP]] — Manipulation de dates (`datetime`, `strptime`, `timedelta`) et envoi d'e-mails SMTP chiffrés.
- [[14 - Python - SQLite]] — Base de données relationnelle locale `sqlite3`, `Row` et requêtes paramétrées anti-injection SQL.
- [[15 - Python - Web Scraping]] — Requêtes HTTP avec `requests`, extraction HTML avec `BeautifulSoup`, sélecteurs CSS et bonnes pratiques.
- [[16 - Python - PySide6]] — Interfaces desktop Qt6 avec `PySide6` (widgets, layouts, signaux & slots, `QMainWindow`).
- [[17 - Python - Tests]] — Tests isolés avec `unittest.TestCase`, `setUp`/`tearDown`, dossiers temporaires, mocking (`patch`, `MagicMock`), `pytest` et `venv`.

---

## 📂 Cartographie de tes projets BTS en Python

> [!example] Dans tes projets BTS
> Tu as pratiqué Python dans deux grands dossiers de ton espace `/mnt/c/BTS/MATH/` :
>
> | Projet / Dossier | Emplacement | Notions phares pratiquées | Fiches associées |
> | :--- | :--- | :--- | :--- |
> | **AgendaCoachSportif** | `MATH/Projet/AgendaCoachSportif/` | Architecture propre, JSON, `.env`, `datetime`, `smtplib`, RGPD (`chmod 0o600`), `unittest` + `mock` | [[12 - Python - Fichiers et JSON]], [[13 - Python - Dates et SMTP]], [[17 - Python - Tests]] |
> | **QuizMathFariat** | `MATH/Projet/QuizMathFariat/` | Validation de saisie (`try/except`), classe `Question` avec encapsulation `__attribut` | [[03 - Python - Boucles]], [[04 - Python - Exceptions]], [[11 - Python - POO]] |
> | **ScrapperFariah** | `MATH/Projet/Scrapper/ScrapperFariah/` | Web scraping HTTP (`requests` + `BeautifulSoup`), dictionnaires | [[08 - Python - Dicts et Sets]], [[15 - Python - Web Scraping]] |
> | **Agenda (PySide6)** | `MATH/Projet/Agenda/` | POO (`Client`, `RendezVous`), GUI Qt (`PySide6`, signaux/slots, héritage `QWidget`) | [[11 - Python - POO]], [[16 - Python - PySide6]] |
> | **Tirage au sort** | `MATH/Projet/Tirage au sort/` | Boucle de saisie robuste, tirage sans remise (et piège d'aliasing de liste !) | [[03 - Python - Boucles]], [[07 - Python - Listes et Slicing]] |
> | **Maths & Algo** | `MATH/Python/` | Euclide/Bézout, Syracuse, matrices 2x2 et 3x3, graphes pondérés, CCF blancs | [[09 - Python - Maths et Matrices]], [[10 - Python - Graphes]] |
