---
langage: C++
categorie: Fondamentaux
niveau: Fondamental
tags:
  - cpp
  - conditions
  - switch
  - ascii
projets_bts:
  - societe_voyage
  - justeprix
  - Pizza
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[02 - C++ - Entrées-Sorties|← Entrées-Sorties]] [[04 - C++ - Boucles|Boucles →]]

# C++ — Conditions

> [!info] Pourquoi du comment
> Les structures conditionnelles (`if / else`, `switch`) permettent d'orienter l'exécution du programme selon des tests booléens (`&&`/`and`, `||`/`or`, `!`/`not`) ou des choix multiples.

---

## 1. `if / else`, opérateurs logiques et caractères ASCII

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
*(Version concise : `return (carTest >= 'A' && carTest <= 'Z') || (carTest >= 'a' && carTest <= 'z');`)*

---

## 2. `switch / case / break / default`

En C++, `switch` fonctionne sur les types entiers (`int`, `char`, `enum`), **jamais sur `std::string`**. Pense toujours au **`break;`** (sinon l'exécution « tombe » dans le `case` suivant) et au **`default:`** pour gérer les saisies inattendues :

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

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`societe_voyage.cpp`** (`C:\BTS\TP\****\C++\Société de voyage\`) : menu complet à 9 options piloté par `switch (chMenu)`.
> - **`Devoir-testCar-corrigé.cpp`** (`Pizza`) : détection lettre / chiffre / pair via codes ASCII et modulo `%`.
> - **`justeprix.cpp`** : comparaison `nbChoix` vs `nbATrouve` (« Trop grand » / « Trop petit » / « GAGNE »).

---

## 4. Points de vigilance (pièges réels de tes TP !)

> [!warning] Point de vigilance
> 1. **🔥 Piège classique du `or` dans `facture-tableaux-final 5-a-casser.cpp` (ligne 457)** :
>    ```cpp
>    // ❌ BUG RÉEL : cette condition est TOUJOURS VRAIE !
>    if (choix == "F" or "f")
>    ```
>    **Pourquoi ?** En C++, `"f"` est un pointeur non nul vers une chaîne en mémoire, donc évalué à **`true`** ! L'ordinateur lit `(choix == "F") or (true)` → **toujours `true`** même si `choix == "Z"`.
>    ```cpp
>    // ✅ CORRECTION : répéter la comparaison des deux côtés !
>    if (choix == "F" || choix == "f")
>    ```
> 2. **Bug de condition finale dans `justeprix.cpp` (lignes 37-45)** :
>    Si tu trouves le nombre exact **au 10e essai**, `nbChoix == nbATrouve` est vrai **ET** `i == 10` est aussi vrai → le programme affiche « GAGNE » **puis** « PERDU » ! Utilise **`if (nbChoix == nbATrouve) { ... } else { ... }`**.

---

> [!nav] Continuer la lecture
> [[02 - C++ - Entrées-Sorties|← Entrées-Sorties]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[04 - C++ - Boucles|Boucles →]]
