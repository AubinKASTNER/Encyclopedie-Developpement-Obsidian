---
langage: C++
categorie: Structures de données
niveau: Intermédiaire
tags:
  - cpp
  - stl
  - vector
  - map
  - algorithmes
projets_bts:
  - societe_voyage
  - Pizza
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[07 - C++ - Tableaux|← Tableaux]] [[09 - C++ - Fichiers|Fichiers →]]

# C++ — STL (Conteneurs)

> [!info] Pourquoi du comment
> Les **conteneurs de la STL** (*Standard Template Library*) — `std::vector`, `std::array`, `std::map` — remplacent avantageusement les tableaux statiques C : ils connaissent leur taille (`.size()`), se redimensionnent automatiquement, vérifient les bornes avec `.at(i)` et fonctionnent avec `<algorithm>`.

---

## 1. `std::vector<T>` (équivalent de `List<T>` en C#)

```cpp
#include <vector>
#include <algorithm> // std::sort, std::find

vector<int> notes = {14, 18, 9, 16};
notes.push_back(12);           // Ajoute à la fin
cout << notes.size() << endl;  // Nombre d'éléments (fini sizeof !)
cout << notes.at(0) << endl;   // .at(i) vérifie les bornes (lève out_of_range si invalide)

// Boucle range-based for (avec const auto& pour éviter les copies)
for (const auto &n : notes)
{
    cout << n << " ";
}

// Tri croissant avec <algorithm>
sort(notes.begin(), notes.end());
```

---

## 2. `std::array<T, N>` et `std::map<K, V>`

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

> [!tip] Bonne pratique — `std::vector` + `struct` plutôt que des tableaux parallèles
> Au lieu de 3 tableaux parallèles `tabNom[32]`, `tabPrenom[32]`, `tabPresent[32]`, utilise un `vector<Eleve>` : les données d'un même élève restent groupées et la limite arbitraire de 32 éléments disparaît !

---

> [!nav] Continuer la lecture
> [[07 - C++ - Tableaux|← Tableaux]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[09 - C++ - Fichiers|Fichiers →]]
