---
langage: C++
categorie: Entrées-Sorties
niveau: Intermédiaire
tags:
  - cpp
  - fichiers
  - fstream
projets_bts:
  - Pizza
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[08 - C++ - STL|← STL]] [[10 - C++ - Classes|Classes →]]

# C++ — Fichiers (`<fstream>`)

> [!info] Pourquoi du comment
> Pour persister des données après la fermeture du programme (factures, logs, sauvegardes), C++ fournit l'en-tête **`<fstream>`** qui utilise exactement les mêmes opérateurs `<<` et `>>` que `cout` et `cin`.

---

## 1. Écrire et lire un fichier texte

- **`ofstream`** (*Output File Stream*) : écriture dans un fichier (crée ou écrase ; `ios::app` pour ajouter à la fin).
- **`ifstream`** (*Input File Stream*) : lecture depuis un fichier.

```cpp
#include <fstream>
#include <iostream>
#include <string>
using namespace std;

// Écriture dans un fichier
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

> [!tip] Bonne pratique — Fermeture automatique (RAII)
> Grâce au principe **RAII** en C++, les flux `ofstream` et `ifstream` ferment automatiquement le fichier dès qu'ils sortent de leur bloc `{}` (inutile d'appeler `.close()` manuellement, même en cas d'exception). Vérifie toujours `if (entree)` ou `if (sortie)` avant d'utiliser le flux !

---

> [!nav] Continuer la lecture
> [[08 - C++ - STL|← STL]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[10 - C++ - Classes|Classes →]]
