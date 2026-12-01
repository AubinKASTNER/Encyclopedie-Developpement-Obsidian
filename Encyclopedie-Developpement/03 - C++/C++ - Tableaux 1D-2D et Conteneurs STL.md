---
langage: C++
categorie: Structures de données
niveau: Intermédiaire
tags:
  - cpp
  - tableaux
  - matrices
  - stl
  - vector
  - map
  - algorithmes
projets_bts:
  - societe_voyage
  - Pizza
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[C++ - Fonctions, Références et Pointeurs|← Fonctions & Pointeurs]] [[C++ - POO (Classes, Surcharge et Héritage)|POO C++ →]]

# C++ — Tableaux 1D-2D et Conteneurs STL

> [!info] Pourquoi du comment
> En C++, tu disposes de deux générations de structures de données :
> 1. Les **tableaux statiques hérités du C** (`int tab[10]`, `int mat[4][7]`), de taille fixe et sans vérification de dépassement d'indice — parfaits pour comprendre la mémoire contiguë et l'algorithmique de base en TP.
> 2. Les **conteneurs de la STL** (*Standard Template Library*) comme `std::vector`, `std::array` et `std::map`, redimensionnables, sécurisés et compatibles avec les algorithmes standards (`<algorithm>`), qui sont la norme en C++ moderne.

---

## 1. Tableaux C 1D, Tableaux parallèles et Matrices 2D

### Tableaux parallèles
Quand plusieurs informations concernent la même entité (avant d'utiliser une `struct` ou une `class`), on relie les données par un **même indice `i`** :
```cpp
// Exemple réel (Devoir corrigé.cpp) : l'élève n°31 est "KASTNER Aubin", présent = true
string tabNom[32];
string tabPrenom[32];
bool tabPresent[32];
```

### Matrice 2D et indirection d'indices
```cpp
// 1. Matrice directe : ligne i = agence (0..3), colonne j = destination (0..6)
int tabPrixAgence[4][7];

// 2. Indirection d'indices (facture-tableaux-final 5-Complet.cpp) :
// pizzaIngredients[numPizza][pos] stocke l'INDICE de l'ingrédient dans nomingredient[] !
int idIngredient = pizzaIngredients[i][n];
cout << nomingredient[idIngredient] << endl;
```

### Recherche de minimum / maximum (patron algorithmique)
```cpp
int maxPrix = -1;
int idxAgenceMax = 0, idxDestMax = 0;

for (int i = 0; i < 4; i++)
{
    for (int j = 0; j < 7; j++)
    {
        if (tabPrixAgence[i][j] > maxPrix)
        {
            maxPrix = tabPrixAgence[i][j];
            idxAgenceMax = i; // ✅ On sauvegarde les indices du gagnant !
            idxDestMax = j;
        }
    }
}
cout << "Plus chère : " << tabDestination[idxDestMax] << " (" << tabAgence[idxAgenceMax]
     << ") = " << maxPrix << " €" << endl;
```

---

## 2. Les Conteneurs Modernes de la STL (complément indispensable)

### `std::vector<T>` — L'équivalent C++ de `List<T>` en C# !
```cpp
#include <vector>
#include <algorithm> // std::sort, std::find

vector<int> notes = {14, 18, 9, 16};
notes.push_back(12);           // Ajoute à la fin
cout << notes.size() << endl;  // Nombre d'éléments (fini sizeof !)
cout << notes.at(0) << endl;   // .at(i) vérifie les bornes (lève out_of_range si invalide)

// Boucle range-based for (équivalent du foreach C# — avec const auto& pour éviter les copies)
for (const auto &n : notes)
{
    cout << n << " ";
}

// Tri croissant avec <algorithm>
sort(notes.begin(), notes.end());
```

### `std::array<T, N>` et `std::map<K, V>`
```cpp
#include <array>
#include <map>

// Tableau de taille fixe moderne (connaît sa taille .size() et passe proprement aux fonctions)
array<string, 4> agences = {"Nile Frontiere", "FRAM", "Rev'Evasion", "Starter"};

// Dictionnaire trié par clé (équivalent de Dictionary<K,V>)
map<string, int> stockIngredients;
stockIngredients["Mozzarella"] = 25;
stockIngredients["Champignons"] = 12;

for (const auto &[nom, qte] : stockIngredients) // Structured bindings (C++17)
{
    cout << nom << " : " << qte << endl;
}
```

### Lecture / écriture de fichiers (`<fstream>`)
```cpp
#include <fstream>

// Écriture
ofstream sortie("facture.txt");
if (sortie)
{
    sortie << "Total facture : 28.50 EUR" << endl;
}

// Lecture ligne par ligne
ifstream entree("facture.txt");
string ligne;
while (getline(entree, ligne))
{
    cout << ligne << endl;
}
```

---

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`Pizza/Devoir corrigé.cpp`** : gestion d'une classe de 32 élèves avec 3 tableaux parallèles (`tabNom[32]`, `tabPrenom[32]`, `tabPresent[32]`).
> - **`Société de voyage/societe_voyage.cpp`** : `tabAgence[4]`, `tabDestination[7]` et matrice 2D `tabPrixAgence[4][7]` avec double boucle `for`, recherche de destinations disponibles (`prix != 0`) et recherche de prix extrêmes.
> - **`Pizza/facture-tableaux-final 5-Complet.cpp`** : double indirection très astucieuse combinant `pizzaIngredients[10][7]`, `nomingredient[20]` et `QuantiteIngredients[20]` :
>
> ```cpp
> // Extrait réel de facture-tableaux-final 5-Complet.cpp (ligne 336)
> if (QuantiteIngredients[pizzaIngredients[i][n]])
> {
>     cout << "Nous avons suffisamment de " << nomingredient[pizzaIngredients[i][n]] << endl;
> }
> ```

---

## 4. Points de vigilance (bugs mémoire réels détectés dans tes TP !)

> [!warning] Point de vigilance — Comportements indéfinis (*Undefined Behavior*) réels !
> En C++, dépasser les bornes d'un tableau C **ne lève pas d'exception** : le programme lit de la mémoire voisine aléatoire ou crashe violemment !
>
> 1. **💥 Accès hors bornes après une boucle dans `societe_voyage.cpp` (ligne 291)** :
>    Après `for (i = 0; i < 4; i++)` et `for (j = 0; j < 7; j++)`, `i` vaut **`4`** et `j` vaut **`7`** !
>    ```cpp
>    // ❌ BUG RÉEL : tabDestination[7] et tabAgence[4] sont HORS BORNES (indices valides : 0..6 et 0..3) !
>    cout << "La destination " << tabDestination[j] << " de l'agence " << tabAgence[i] ...
>    ```
>    **Correction** : sauvegarde toujours les indices `iMax` et `jMax` dans le `if` pendant la boucle (comme montré en section 1) et déclare `int i` **à l'intérieur** du `for (int i = 0; ...)` pour que le compilateur t'empêche de l'utiliser après !
>
> 2. **💥 `sizeof` sur un indice non initialisé dans `facture-tableaux-final 5-*.cpp` (ligne 308)** :
>    ```cpp
>    int i; // ⚠️ Non initialisé !
>    int longueur = sizeof(pizzaIngredients[i]) / sizeof(pizzaIngredients[i][0]);
>    ```
>    Bien que `sizeof` soit évalué à la compilation (ici `7`), **attention** : `sizeof(tab)/sizeof(tab[0])` renvoie toujours la **capacité totale** (7), même si une pizza n'a que 5 ingrédients — et **ne fonctionne plus du tout** sur un tableau passé en paramètre d'une fonction (où `sizeof(tab)` renvoie la taille d'un pointeur, soit 8 octets !).
>
> 3. **Préfère `std::vector` + `struct`** : au lieu de 3 tableaux parallèles `tabNom[32]`, `tabPrenom[32]`, `tabPresent[32]`, un `vector<Eleve>` regroupe les données proprement et supprime la limite arbitraire de 32 éléments.

---

## 🔗 Liens connexes
- [[00 - Index C++|Index C++]]
- [[00 - Accueil]]
- [[C++ - Fonctions, Références et Pointeurs]]
- [[C++ - POO (Classes, Surcharge et Héritage)]]
- [[C♯ - Tableaux, Listes et LINQ]]
- [[Python - Algorithmique Mathématique, Matrices et Graphes]]

> [!nav] Continuer la lecture
> [[C++ - Fonctions, Références et Pointeurs|← Fonctions & Pointeurs]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[C++ - POO (Classes, Surcharge et Héritage)|POO C++ →]]
