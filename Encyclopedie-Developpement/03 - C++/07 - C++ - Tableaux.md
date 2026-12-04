---
langage: C++
categorie: Structures de données
niveau: Intermédiaire
tags:
  - cpp
  - tableaux
  - matrices
projets_bts:
  - societe_voyage
  - Pizza
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[06 - C++ - Pointeurs|← Pointeurs]] [[08 - C++ - STL|STL →]]

# C++ — Tableaux

> [!info] Pourquoi du comment
> Les **tableaux statiques hérités du C** (`int tab[10]`, `int mat[4][7]`) stockent des éléments de même type en mémoire contiguë, avec une taille fixe et sans vérification de dépassement d'indice. Ils sont idéaux pour comprendre la mémoire et l'algorithmique de base (parallèles, matrices 2D, recherche min/max).

---

## 1. Tableaux 1D et Tableaux parallèles

Quand plusieurs informations concernent la même entité (avant d'utiliser une `struct` ou une `class`), on relie les données par un **même indice `i`** :

```cpp
// Exemple réel (Devoir corrigé.cpp) : l'élève n°31 est "KASTNER Aubin", présent = true
string tabNom[32];
string tabPrenom[32];
bool tabPresent[32];
```

---

## 2. Matrice 2D et indirection d'indices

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

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`Pizza/Devoir corrigé.cpp`** : gestion d'une classe de 32 élèves avec 3 tableaux parallèles (`tabNom[32]`, `tabPrenom[32]`, `tabPresent[32]`).
> - **`Société de voyage/societe_voyage.cpp`** : `tabAgence[4]`, `tabDestination[7]` et matrice 2D `tabPrixAgence[4][7]` avec double boucle `for`, recherche de destinations disponibles (`prix != 0`) et recherche de prix extrêmes.
> - **`Pizza/facture-tableaux-final 5-Complet.cpp`** : double indirection combinant `pizzaIngredients[10][7]`, `nomingredient[20]` et `QuantiteIngredients[20]` :
>   ```cpp
>   if (QuantiteIngredients[pizzaIngredients[i][n]])
>   {
>       cout << "Nous avons suffisamment de " << nomingredient[pizzaIngredients[i][n]] << endl;
>   }
>   ```

---

## 4. Points de vigilance (bugs mémoire réels détectés dans tes TP !)

> [!warning] Point de vigilance — Comportements indéfinis (*Undefined Behavior*) réels !
> En C++, dépasser les bornes d'un tableau C **ne lève pas d'exception** : le programme lit de la mémoire voisine aléatoire ou crashe !
>
> 1. **💥 Accès hors bornes après une boucle dans `societe_voyage.cpp` (ligne 291)** :
>    Après `for (i = 0; i < 4; i++)` et `for (j = 0; j < 7; j++)`, `i` vaut **`4`** et `j` vaut **`7`** !
>    ```cpp
>    // ❌ BUG RÉEL : tabDestination[7] et tabAgence[4] sont HORS BORNES (indices valides : 0..6 et 0..3) !
>    cout << "La destination " << tabDestination[j] << " de l'agence " << tabAgence[i] ...
>    ```
>    **Correction** : sauvegarde `iMax` et `jMax` dans le `if` pendant la boucle et déclare `int i` **à l'intérieur** du `for (int i = 0; ...)`.
>
> 2. **💥 `sizeof` sur un tableau (`facture-tableaux-final 5-*.cpp`, ligne 308)** :
>    ```cpp
>    int i; // ⚠️ Non initialisé !
>    int longueur = sizeof(pizzaIngredients[i]) / sizeof(pizzaIngredients[i][0]);
>    ```
>    `sizeof(tab)/sizeof(tab[0])` renvoie toujours la **capacité totale** (7), même si une pizza n'a que 5 ingrédients — et **ne fonctionne plus** sur un tableau passé en paramètre d'une fonction (où `sizeof(tab)` renvoie la taille d'un pointeur : 8 octets !).

---

> [!nav] Continuer la lecture
> [[06 - C++ - Pointeurs|← Pointeurs]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[08 - C++ - STL|STL →]]
