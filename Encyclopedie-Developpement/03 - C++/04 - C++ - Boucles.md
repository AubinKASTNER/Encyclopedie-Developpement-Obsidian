---
langage: C++
categorie: Fondamentaux
niveau: Fondamental
tags:
  - cpp
  - boucles
  - random
projets_bts:
  - PremierProgramme
  - justeprix
  - societe_voyage
  - Pizza
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[03 - C++ - Conditions|← Conditions]] [[05 - C++ - Fonctions|Fonctions →]]

# C++ — Boucles

> [!info] Pourquoi du comment
> Les boucles répètent un traitement tant qu'une condition est vraie (`while`, `do ... while`) ou un nombre connu de fois (`for`). C'est le cœur de l'algorithmique en C++ (menus, parcours de tableaux, jeux, calculs mathématiques).

---

## 1. Les 3 boucles C++

| Boucle | Quand l'utiliser | Particularité |
| :--- | :--- | :--- |
| **`for`** | Nombre d'itérations connu (compteur, tableau) | Déclare le compteur dans le `for (int i = 0; i < n; i++)` |
| **`while`** | Répéter **0 à N fois** tant qu'une condition est vraie | Teste la condition **avant** d'entrer |
| **`do ... while`** | Répéter **au moins 1 fois** (menus, saisies) | Teste la condition **à la fin** (`;`) |

### `do ... while` (idéal pour les menus)

```cpp
char chMenu;
do
{
    cout << "\n1. Agences | 2. Destinations | 0. Quitter : ";
    cin >> chMenu;
    // switch (chMenu) ...
} while (chMenu != '0');
```

---

## 2. Générer un vrai nombre aléatoire (`<random>`)

Dans `justeprix.cpp`, la fonction `alea()` retournait `713` en dur ! Voici la méthode C++11+ (bien meilleure que l'ancien `rand() % 1000`) :

```cpp
#include <random>

int alea(int min, int max)
{
    static random_device rd;                      // Graine matérielle
    static mt19937 gen(rd());                     // Générateur Mersenne Twister
    uniform_int_distribution<int> dist(min, max); // Distribution uniforme [min, max] inclus
    return dist(gen);
}
```

---

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`PremierProgramme.cpp`** (`C:\BTS\TP\****\C++\Premier programme\`) : calcul du **PPCM** de deux entiers positifs par additions successives dans un `while (ma != mb)`.
> - **`justeprix.cpp`** (`C:\BTS\TP\****\C++\Société de voyage\`) : boucle `while (nbChoix != nbATrouve and i < 10)` avec indices « Trop grand » / « Trop petit ».
> - **`Devoir corrigé.cpp`** (`Pizza`) : boucle `while` pilotée par un drapeau booléen `classeComplete`.

---

## 4. Points de vigilance

> [!warning] Point de vigilance
> - **Boucle infinie** (vue dans les brouillons du Juste Prix) : oublier `cin >> nbChoix;` à l'intérieur du `while` fait tourner la boucle à l'infini sur la même valeur.
> - **Portée de `i`** : déclare toujours `int i` à l'intérieur du `for (int i = 0; ...)` pour éviter de réutiliser accidentellement un indice hors bornes après la boucle.

---

> [!nav] Continuer la lecture
> [[03 - C++ - Conditions|← Conditions]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[05 - C++ - Fonctions|Fonctions →]]
