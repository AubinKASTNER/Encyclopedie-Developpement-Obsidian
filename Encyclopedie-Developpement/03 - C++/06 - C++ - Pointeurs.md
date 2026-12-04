---
langage: C++
categorie: Fonctions et Mémoire
niveau: Intermédiaire
tags:
  - cpp
  - pointeurs
  - memoire
  - smart-pointers
projets_bts:
  - Date
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[05 - C++ - Fonctions|← Fonctions]] [[07 - C++ - Tableaux|Tableaux →]]

# C++ — Pointeurs

> [!info] Pourquoi du comment
> Un **pointeur** est une variable qui stocke l'**adresse mémoire** d'une autre variable. En C++, ils servent à comprendre la mémoire bas niveau, le pointeur `this` en POO, le polymorphisme dynamique et l'allocation sur le tas (*heap*).

---

## 1. Syntaxe de base (`*`, `&`, `nullptr`)

```cpp
int age = 20;
int *ptr = &age;   // & (opérateur d'adresse) : récupère l'adresse mémoire de "age"

cout << ptr << endl;   // Affiche l'adresse hexadécimale (ex: 0x7ffde8...)
cout << *ptr << endl;  // * (déréférencement) : lit la valeur pointée → 20

*ptr = 21;             // Modifie "age" à travers le pointeur → age vaut maintenant 21 !

int *vide = nullptr;   // ✅ Toujours initialiser un pointeur nul avec nullptr (pas NULL ni 0)
if (vide != nullptr)
{
    cout << *vide << endl; // Toujours vérifier avant de déréférencer !
}
```

---

## 2. Le pointeur `this` en POO C++

Dans toute méthode de classe C++, **`this`** est un **pointeur** vers l'objet courant (`Date*`), contrairement au C# où `this` est une référence :
- On accède aux membres via la flèche **`->`** : `this->jour = jj;` (équivalent à `(*this).jour`).
- Afficher `cout << this;` affiche l'adresse mémoire exacte de l'objet.

> [!example] Dans tes projets BTS
> Dans **`Date/gestionDate2026.cpp`**, tu observes les adresses mémoire de tes objets grâce à `this` :
> ```cpp
> cout << "constructeur de date avec parametres " << this << endl;
> ```

---

## 3. Allocation dynamique : `new`/`delete` vs `std::unique_ptr`

- **Sur la pile (*stack*)** : `Date d(2026, 3, 12);` → détruit automatiquement en fin de bloc `{}`. **À privilégier à 95 % !**
- **Sur le tas (*heap*)** :
  ```cpp
  // ⚠️ Style historique C++98 (risque de fuite mémoire si on oublie delete ou en cas d'exception)
  Date *pDate = new Date(2026, 3, 12);
  pDate->Affiche();
  delete pDate;
  pDate = nullptr;

  // ✅ Style moderne C++14+ (pointeur intelligent RAII — libération automatique !)
  #include <memory>
  auto pDateModerne = make_unique<Date>(2026, 3, 12);
  pDateModerne->Affiche();
  // Aucun delete nécessaire : libéré automatiquement en fin de portée !
  ```

---

## 4. Points de vigilance

> [!warning] Point de vigilance
> - **Déréférencer `nullptr`** ou un pointeur déjà libéré (*dangling pointer*) → crash immédiat (*Segmentation Fault*).
> - **Oublier `delete[]`** pour un tableau alloué avec `new int[n]` provoque une fuite mémoire. Préfère `std::vector<int>` pour ne jamais écrire `new`/`delete` à la main !

---

> [!nav] Continuer la lecture
> [[05 - C++ - Fonctions|← Fonctions]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[07 - C++ - Tableaux|Tableaux →]]
