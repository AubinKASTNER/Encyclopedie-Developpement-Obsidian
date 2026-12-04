---
langage: C++
categorie: Index
niveau: Fondamental
tags:
  - cpp
  - index
  - algorithmique
  - poo
  - bts-sio
projets_bts:
  - PremierProgramme
  - justeprix
  - societe_voyage
  - Pizza
  - Date
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# ⚙️ Index — C++

> [!info] Pourquoi du comment
> **C++** est un langage compilé directement en **code machine natif**, offrant un contrôle très fin sur la **mémoire** (références `&`, pointeurs `*`, pile vs tas) et des performances maximales. En BTS SIO, c'est le langage avec lequel tu as forgé tes réflexes d'**algorithmique pure** (boucles, tableaux 1D/2D, passage par référence, recherche min/max) et découvert les fondations de la **POO** (classes, constructeurs, destructeurs, surcharge et héritage).

---

## 🗺️ Parcours d'apprentissage (11 fiches atomiques)

### Fondamentaux
1. [[01 - C++ - Bases|Bases]] — `#include`, `using namespace std;`, `main()`, variables, `const` et types primitifs.
2. [[02 - C++ - Entrées-Sorties|Entrées-Sorties]] — `cout`, `cin >>`, `getline`, `printf`, `cin.ignore` et sécurisation de saisie.
3. [[03 - C++ - Conditions|Conditions]] — `if/else`, opérateurs logiques, codes ASCII, `switch/case/break/default` et pièges réels.
4. [[04 - C++ - Boucles|Boucles]] — `for`, `while`, `do...while`, drapeaux booléens et aléatoire moderne `<random>`.

### Fonctions, Mémoire & Structures de données
5. [[05 - C++ - Fonctions|Fonctions]] — Prototypes, passage par valeur / `&` / `const &`, passage de tableaux et séparation `.h`/`.cpp`.
6. [[06 - C++ - Pointeurs|Pointeurs]] — `*`, `&`, `nullptr`, pointeur `this` (`->`), `new`/`delete` vs `std::unique_ptr` (RAII).
7. [[07 - C++ - Tableaux|Tableaux]] — Tableaux C 1D, tableaux parallèles, matrices 2D, indirection d'indices, min/max et pièges mémoire.
8. [[08 - C++ - STL|STL]] — Conteneurs modernes : `std::vector`, `std::array`, `std::map` et `<algorithm>`.
9. [[09 - C++ - Fichiers|Fichiers]] — Lecture et écriture de fichiers texte avec `<fstream>` (`ifstream` / `ofstream`).

### Programmation Orientée Objet
10. [[10 - C++ - Classes|Classes]] — `class`, `Date::`, constructeurs, liste d'initialisation, `~Date()`, `const`, surcharge, `struct` et `enum class`.
11. [[11 - C++ - Héritage|Héritage]] — `class DateFrance : public Date`, polymorphisme `virtual`/`override`, destructeur virtuel et `try/catch`.

---

## 📂 Cartographie de tes projets BTS en C++

> [!example] Dans tes projets BTS
> Tous tes fichiers C++ se trouvent dans `C:\BTS\TP\****\C++\` :
>
> | Dossier / Fichier | Notions clés pratiquées | Fiches associées |
> | :--- | :--- | :--- |
> | **Premier programme** (`PremierProgramme.cpp`) | `cin`/`cout`, `while`, calcul du PPCM | [[01 - C++ - Bases\|Bases]], [[04 - C++ - Boucles\|Boucles]] |
> | **Société de voyage** (`justeprix.cpp`) | Jeu du Juste Prix, `while`, `alea()`, conditions | [[03 - C++ - Conditions\|Conditions]], [[04 - C++ - Boucles\|Boucles]] |
> | **Société de voyage** (`societe_voyage.cpp`) | Menu `switch/case`, matrice 2D `tabPrixAgence[4][7]`, min/max | [[03 - C++ - Conditions\|Conditions]], [[07 - C++ - Tableaux\|Tableaux]] |
> | **Pizza** (`Devoir-testCar-corrigé.cpp`) | Caractères `char`, comparaisons ASCII (`'A'..'Z'`, `'0'..'9'`), `%` | [[03 - C++ - Conditions\|Conditions]] |
> | **Pizza** (`Devoir corrigé.cpp`) | Tableaux parallèles (`tabNom[32]`, `tabPrenom[32]`, `tabPresent[32]`), `while` | [[04 - C++ - Boucles\|Boucles]], [[07 - C++ - Tableaux\|Tableaux]] |
> | **Pizza** (`facture-tableaux-final 5-*.cpp`) | Références (`double &totalprix`, `string &i`), matrice `pizzaIngredients[10][7]`, `getline` | [[02 - C++ - Entrées-Sorties\|Entrées-Sorties]], [[05 - C++ - Fonctions\|Fonctions]], [[07 - C++ - Tableaux\|Tableaux]] |
> | **Date** (`gestionDate2026.cpp`) | POO : `class Date`, `Date::`, `~Date()`, `this`, surcharge `rajout(...)`, héritage `dateFrance` | [[06 - C++ - Pointeurs\|Pointeurs]], [[10 - C++ - Classes\|Classes]], [[11 - C++ - Héritage\|Héritage]] |
