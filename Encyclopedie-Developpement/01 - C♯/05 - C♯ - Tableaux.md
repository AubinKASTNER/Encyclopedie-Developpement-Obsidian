---
langage: C#
aliases:
  - "C# - Tableaux"
categorie: Structures de données
niveau: Fondamental
tags:
  - csharp
  - tableaux
projets_bts:
  - CSharp_Voyage
  - Voyage
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[04 - C♯ - Boucles|← Boucles]] [[06 - C♯ - Listes|Listes →]]

# C# — Tableaux statiques (1D et 2D)

> [!info] Pourquoi du comment
> Les **tableaux statiques** stockent un nombre fixe d'éléments de même type de manière contiguë en mémoire. Ils sont très rapides et idéaux lorsque la taille (ex. nombre d'agences et de destinations) est connue à l'avance.

---

## 1. Tableau 1D (`Type[]`)

```csharp
string[] agences = new string[4];
agences[0] = "Nile Frontiere";
agences[1] = "FRAM";

// Ou avec initialisation directe
string[] destinations = { "Grece", "Italie", "Crete", "Rhodes" };
int nb = destinations.Length; // Propriété .Length (majuscule)
```

---

## 2. Tableau rectangulaire 2D (`Type[,]`)

À la différence du C++ (`tab[4][7]`), C# dispose d'une syntaxe dédiée `[,]` pour les matrices rectangulaires :

```csharp
int[,] tabPrix = new int[4, 7]; // 4 lignes (agences), 7 colonnes (destinations)
tabPrix[0, 1] = 864;

int nbLignes = tabPrix.GetLength(0);   // 4
int nbColonnes = tabPrix.GetLength(1); // 7
```

---

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`CSharp_Voyage` / `Voyage`** : tableaux `string[]` (agences, destinations) et matrice 2D `int[,]` pour les prix.

---

> [!nav] Continuer la lecture
> [[04 - C♯ - Boucles|← Boucles]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[06 - C♯ - Listes|Listes →]]
