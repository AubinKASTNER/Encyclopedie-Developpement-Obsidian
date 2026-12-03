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

## 🗺️ Sommaire des fiches C++

1. [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]] — `#include`, `using namespace std;`, `cin`/`cout`/`getline`/`printf`, types primitifs, code ASCII, `if/else`, `switch/case/default`, boucles `for`/`while`/`do...while`, `<random>` et sécurisation de `cin`.
2. [[C++ - Fonctions, Références et Pointeurs]] — Prototypes, `void` vs fonctions typées, passage par valeur vs référence (`&`) vs référence constante (`const string&`), passage de tableaux, pointeurs (`*`, `&`, `nullptr`), `this`, mémoire dynamique (`new`/`delete` vs `std::unique_ptr`) et séparation `.h`/`.cpp`.
3. [[C++ - Tableaux 1D-2D et Conteneurs STL]] — Tableaux parallèles, matrices 2D (`tabPrixAgence[4][7]`, indirection d'indices `pizzaIngredients[10][7]`), `sizeof`, et conteneurs modernes de la **STL** (`std::vector`, `std::array`, `std::map`, `<algorithm>`, `<fstream>`).
4. [[C++ - POO (Classes, Surcharge et Héritage)]] — `class`, `public`/`private`/`protected`, définition hors classe (`Date::...`), constructeurs/destructeur, liste d'initialisation, méthodes `const`, surcharge, héritage (`class dateFrance : public Date`), polymorphisme `virtual`/`override`, surcharge d'opérateurs, `struct`, `enum class` et `try/catch`.

---

## 📂 Cartographie de tes projets BTS en C++

> [!example] Dans tes projets BTS
> Tous tes fichiers C++ se trouvent dans `C:\BTS\TP\****\C++\` :
>
> | Dossier / Fichier | Notions clés pratiquées | Fiches associées |
> | :--- | :--- | :--- |
> | **Premier programme** (`PremierProgramme.cpp`) | `cin`/`cout`, `while`, calcul du PPCM | [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]] |
> | **Société de voyage** (`justeprix.cpp`) | Jeu du Juste Prix, `while`, fonction `alea()`, conditions | [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]] |
> | **Société de voyage** (`societe_voyage.cpp`) | Menu `switch/case`, matrice 2D `tabPrixAgence[4][7]`, min/max | [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]], [[C++ - Tableaux 1D-2D et Conteneurs STL]] |
> | **Pizza** (`Devoir-testCar-corrigé.cpp`) | Caractères `char`, comparaisons ASCII (`'A'..'Z'`, `'0'..'9'`), `%` | [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]] |
> | **Pizza** (`Devoir corrigé.cpp`) | Tableaux parallèles (`tabNom[32]`, `tabPrenom[32]`, `tabPresent[32]`), `while` avec drapeau `classeComplete` | [[C++ - Tableaux 1D-2D et Conteneurs STL]] |
> | **Pizza** (`facture-tableaux-final 5-*.cpp`) | Passage par référence (`double &totalprix`, `string &i`), matrice d'indices `pizzaIngredients[10][7]`, `getline` | [[C++ - Fonctions, Références et Pointeurs]], [[C++ - Tableaux 1D-2D et Conteneurs STL]] |
> | **Date** (`gestionDate2026.cpp`) | POO complète : `class Date`, `Date::`, constructeurs, `~Date()`, `this`, surcharge `rajout(...)`, héritage `dateFrance : public Date` | [[C++ - POO (Classes, Surcharge et Héritage)]] |

---

## 🔗 Liens connexes
- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[00 - Index C♯|Index C♯]] *(langage descendant de la famille C)*
- [[Python - Algorithmique Mathématique, Matrices et Graphes]]
- [[Python - POO en Python]]
