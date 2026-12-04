---
langage: C++
categorie: Fondamentaux
niveau: Fondamental
tags:
  - cpp
  - bases
  - variables
  - types
projets_bts:
  - PremierProgramme
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[02 - C++ - Entrées-Sorties|Entrées-Sorties →]]

# C++ — Bases

> [!info] Pourquoi du comment
> **C++** hérite sa syntaxe du langage **C** tout en apportant des flux typés (`<iostream>`), de vraies chaînes de caractères (`<string>`) et un typage strict compilé directement en code machine. Maîtriser la structure minimale d'un programme et les types primitifs est le point de départ indispensable.

---

## 1. Structure minimale d'un programme

```cpp
#include <iostream> // cout, cin, endl
#include <string>   // std::string

using namespace std; // Pratique en TP ; à éviter dans les fichiers d'en-tête (.h) !

int main()
{
    const int MAX_ESSAIS = 10; // Constante immuable
    int entier = 42;
    double prix = 12.90;
    bool estValide = true;
    char lettre = 'A';         // Caractère ASCII (code 65)
    string nom = "Kastner";

    cout << "Bonjour " << nom << " !" << endl;
    return 0; // 0 = exécution réussie
}
```

---

## 2. Types primitifs essentiels

| Type | Rôle | Exemple |
| :--- | :--- | :--- |
| `int` | Entier signé | `int age = 20;` |
| `double` | Nombre décimal (double précision) | `double prix = 12.90;` |
| `bool` | Booléen (`true` / `false`) | `bool ok = true;` |
| `char` | Caractère unique (stocké en code ASCII) | `char lettre = 'A';` |
| `string` | Chaîne de caractères (`#include <string>`) | `string nom = "BTS";` |
| `const` | Rend une variable non modifiable | `const int MAX = 10;` |

> [!tip] Bonne pratique — `using namespace std;`
> En TP dans un fichier `.cpp`, `using namespace std;` évite d'écrire `std::cout` partout. En revanche, ne le mets **jamais** dans un fichier d'en-tête `.h` pour éviter les conflits de noms dans tout le projet.

---

> [!nav] Continuer la lecture
> [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[02 - C++ - Entrées-Sorties|Entrées-Sorties →]]
