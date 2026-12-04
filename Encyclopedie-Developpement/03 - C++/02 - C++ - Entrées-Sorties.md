---
langage: C++
categorie: Fondamentaux
niveau: Fondamental
tags:
  - cpp
  - cin-cout
  - getline
  - entrees-sorties
projets_bts:
  - PremierProgramme
  - Pizza
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[01 - C++ - Bases|← Bases]] [[03 - C++ - Conditions|Conditions →]]

# C++ — Entrées-Sorties

> [!info] Pourquoi du comment
> En C++, les échanges avec la console passent par les flux de `<iostream>` (`cout` pour afficher, `cin` pour lire). Bien distinguer `cin >>` et `getline` — et savoir vider le tampon clavier — évite les bugs classiques de saisie.

---

## 1. `cin >>` vs `getline(cin, var)` vs `printf`

- **`cout << ...`** : affiche sur la sortie standard (`endl` ou `'\n'` pour revenir à la ligne).
- **`cin >> variable`** : lit jusqu'au **premier espace** ou retour à la ligne. Idéal pour un nombre ou un mot unique.
- **`getline(cin, ligne)`** : lit **toute la ligne**, espaces compris (indispensable pour une adresse comme `"13 rue des Lilas"` !).
- **`printf("...")`** (issu du C via `<cstdio>`) : formatage style C (`%d`, `%f`, `%s`). En C++ idiomatique, on préfère `cout` (ou `<iomanip>` / `std::format` en C++20).

```cpp
#include <iostream>
#include <string>
#include <limits> // numeric_limits
using namespace std;

int main()
{
    int age;
    string adresse;

    cout << "Âge : ";
    cin >> age;

    // Vider le '\n' restant dans le tampon avant getline !
    cin.ignore(numeric_limits<streamsize>::max(), '\n');

    cout << "Adresse complète : ";
    getline(cin, adresse);

    cout << age << " ans — " << adresse << '\n';
    return 0;
}
```

---

## 2. Sécuriser une saisie numérique (`cin.fail()`)

Si l'utilisateur tape `"abc"` quand tu attends un `int`, `cin` passe en état d'erreur (`cin.fail()`) et ignore toutes les saisies suivantes :

```cpp
int nb;
while (!(cin >> nb))
{
    cout << "Saisie invalide ! Entrez un entier : ";
    cin.clear();                                         // Réinitialise le drapeau d'erreur
    cin.ignore(numeric_limits<streamsize>::max(), '\n'); // Vide la ligne invalide
}
```

> [!tip] Bonne pratique — Mélanger `cin >>` et `getline`
> Après un `cin >> choix;`, un retour à la ligne `'\n'` reste toujours dans le tampon clavier. Si tu appelles `getline(cin, nom)` juste après sans `cin.ignore(...)`, il lit immédiatement une chaîne vide !

---

> [!nav] Continuer la lecture
> [[01 - C++ - Bases|← Bases]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[03 - C++ - Conditions|Conditions →]]
