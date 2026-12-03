---
langage: C++
categorie: Fondamentaux
niveau: Fondamental
tags:
  - cpp
  - variables
  - cin-cout
  - conditions
  - boucles
  - switch
  - random
projets_bts:
  - PremierProgramme
  - justeprix
  - societe_voyage
  - Pizza
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[C++ - Fonctions, Références et Pointeurs|Fonctions & Pointeurs →]]

# C++ — Bases, Entrées-Sorties, Conditions et Boucles

> [!info] Pourquoi du comment
> C++ hérite sa syntaxe du langage **C** tout en apportant des flux d'entrées/sorties typés (`<iostream>` : `cin`, `cout`), de vraies chaînes de caractères (`<string>`), et des opérateurs booléens lisibles (`and`, `or`, `not` ou `&&`, `||`, `!`). Maîtriser ses bases et ses pièges classiques (`cin` + `getline`, conditions booléennes, `switch`) te donne des fondations solides pour tout le reste de ton parcours.

---

## 1. Structure d'un programme, types et Entrées-Sorties

```cpp
#include <iostream> // cout, cin, endl
#include <string>   // std::string, getline
#include <limits>   // numeric_limits (pour vider le buffer cin)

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
    return 0;
}
```

### `cin >>` vs `getline(cin, var)` vs `printf`
- **`cin >> variable`** : lit jusqu'au **premier espace** ou retour à la ligne. Idéal pour un nombre ou un mot unique.
- **`getline(cin, ligne)`** : lit **toute la ligne**, espaces compris (indispensable pour une adresse comme `"13 rue des Lilas"` !).
- **`printf("...")`** (issu du C via `<stdio.h>` / `<cstdio>`) : formatage style C (`%d`, `%f`, `%s`). En C++ idiomatique, on préfère `cout` (ou `<iomanip>` / `std::format` en C++20).

> [!tip] Bonne pratique — Mélanger `cin >>` et `getline` + sécuriser `cin`
> 1. Après un `cin >> choix;`, un retour à la ligne `'\n'` reste dans le tampon clavier ! Si tu appelles `getline(cin, nom)` juste après, il lit une chaîne vide. Vide toujours le tampon avec **`cin.ignore(numeric_limits<streamsize>::max(), '\n');`**.
> 2. Si l'utilisateur tape `"abc"` quand tu attends un `int`, `cin` passe en état d'erreur (`cin.fail()`) et ignore toutes les saisies suivantes ! Voici comment le sécuriser :
>
> ```cpp
> int nb;
> while (!(cin >> nb))
> {
>     cout << "Saisie invalide ! Entrez un entier : ";
>     cin.clear();                                         // Réinitialise le drapeau d'erreur
>     cin.ignore(numeric_limits<streamsize>::max(), '\n'); // Vide la ligne invalide
> }
> ```

---

## 2. Conditions, ASCII et `switch`

### Opérateurs logiques et caractères ASCII
En C++, chaque `char` est en réalité un petit entier correspondant à son **code ASCII** (`'0'` = 48 .. `'9'` = 57, `'A'` = 65 .. `'Z'` = 90, `'a'` = 97 .. `'z'` = 122). C'est pourquoi tu as pu écrire dans `Devoir-testCar-corrigé.cpp` :

```cpp
// Extrait réel de Pizza/Devoir-testCar-corrigé.cpp
bool estUneLettre(char carTest)
{
    if (((carTest >= 'A') and (carTest <= 'Z')) or ((carTest >= 'a') and (carTest <= 'z')))
        return true;
    else
        return false;
}
```
*(En version ultra-concise : `return (carTest >= 'A' && carTest <= 'Z') || (carTest >= 'a' && carTest <= 'z');`)*

### `switch / case / break / default`
En C++, `switch` fonctionne sur les types entiers (`int`, `char`, `enum`), **jamais sur `std::string`**. Pense toujours au **`break;`** (sinon l'exécution « tombe » dans le `case` suivant !) et au **`default:`** pour gérer les saisies inattendues :

```cpp
switch (chMenu)
{
    case '1':
        afficheAgence();
        break;
    case '2':
        afficheDestination();
        break;
    case '0':
        cout << "Au revoir !" << endl;
        break;
    default:
        cout << "Choix inconnu, veuillez réessayer." << endl;
        break;
}
```

---

## 3. Boucles (`for`, `while`, `do ... while`) et Vrai Aléatoire (`<random>`)

### `do ... while` (idéal pour les menus !)
Exécute le bloc **au moins une fois** avant de tester la condition de sortie :

```cpp
char chMenu;
do
{
    cout << "\n1. Agences | 2. Destinations | 0. Quitter : ";
    cin >> chMenu;
    // switch (chMenu) ...
} while (chMenu != '0');
```

### Générer un vrai nombre aléatoire en C++ moderne (`<random>`)
Dans `justeprix.cpp`, la fonction `alea()` retournait `713` en dur ! Voici la vraie méthode C++11+ (bien meilleure que l'ancien `rand() % 1000`) :

```cpp
#include <random>

int alea(int min, int max)
{
    static random_device rd;                     // Graine matérielle
    static mt19937 gen(rd());                    // Générateur Mersenne Twister
    uniform_int_distribution<int> dist(min, max); // Distribution uniforme [min, max] inclus
    return dist(gen);
}
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`PremierProgramme.cpp`** (`C:\BTS\TP\****\C++\Premier programme\`) : calcul du **PPCM** de deux entiers positifs par additions successives dans un `while (ma != mb)`.
> - **`justeprix.cpp`** (`C:\BTS\TP\****\C++\Société de voyage\`) : boucle `while (nbChoix != nbATrouve and i < 10)` avec indices « Trop grand » / « Trop petit ».
> - **`societe_voyage.cpp`** : menu complet à 9 options piloté par `switch (chMenu)`.
> - **`Devoir-testCar-corrigé.cpp`** : détection lettre / chiffre / pair via codes ASCII et modulo `%`.
> - **`Devoir corrigé.cpp`** : boucle `while` avec drapeau booléen `classeComplete`.

---

## 5. Points de vigilance (pièges réels rencontrés dans tes TP !)

> [!warning] Point de vigilance
> 1. **🔥 Piège classique du `or` dans `facture-tableaux-final 5-a-casser.cpp` (ligne 457)** :
>    ```cpp
>    // ❌ BUG RÉEL : cette condition est TOUJOURS VRAIE !
>    if (choix == "F" or "f")
>    ```
>    **Pourquoi ?** En C++, `"f"` est un pointeur non nul vers une chaîne en mémoire, donc évalué à **`true`** ! L'ordinateur lit `(choix == "F") or (true)` → **toujours `true`** même si `choix == "Z"` !
>    ```cpp
>    // ✅ CORRECTION : répéter la comparaison des deux côtés !
>    if (choix == "F" || choix == "f")
>    ```
> 2. **Bug de condition finale dans `justeprix.cpp` (lignes 37-45)** :
>    Si tu trouves le nombre exact **au 10e essai**, `nbChoix == nbATrouve` est vrai **ET** `i == 10` est aussi vrai → le programme affiche « GAGNE » **puis** « PERDU » ! Utilise **`if (nbChoix == nbATrouve) { ... } else { ... }`**.
> 3. **Boucle infinie dans les brouillons du Juste Prix** : oublier `cin >> nbChoix;` à l'intérieur du `while` fait tourner la boucle à l'infini sur la même valeur.

---

## 🔗 Liens connexes
- [[00 - Index C++|Index C++]]
- [[00 - Accueil]]
- [[C++ - Fonctions, Références et Pointeurs]]
- [[C++ - Tableaux 1D-2D et Conteneurs STL]]
- [[C♯ - Bases, Variables et Console]]
- [[C♯ - Conditions et Boucles]]

> [!nav] Continuer la lecture
> [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[C++ - Fonctions, Références et Pointeurs|Fonctions & Pointeurs →]]
