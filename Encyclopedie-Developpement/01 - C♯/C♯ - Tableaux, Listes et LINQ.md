---
langage: C#
aliases:
  - "C# - Tableaux, Listes et LINQ"
categorie: Structures de données
niveau: Intermédiaire
tags:
  - csharp
  - tableaux
  - list
  - collections
  - linq
  - dictionary
projets_bts:
  - CSharp_Voyage
  - Voyage
  - BTS-BLANC
  - ParticipantFormation
  - CreditCeleste
  - CreditCeleste2partie
  - Restaurant2
  - MiniExcursion
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - Conditions et Boucles|← Conditions & Boucles]] [[C♯ - POO - Classes, Encapsulation et Composition|POO : Classes & Composition →]]

# C# — Tableaux, Listes et LINQ

> [!info] Pourquoi du comment
> Manipuler une variable par objet devient vite impossible dès qu'il y a plusieurs clients, véhicules ou étapes. C# propose d'abord les **tableaux statiques** (taille fixe, très rapides), puis les **collections génériques** (`System.Collections.Generic`) comme `List<T>` ou `Dictionary<TKey, TValue>` dont la taille s'adapte dynamiquement, et enfin **LINQ** (*Language Integrated Query*) pour filtrer, trier et transformer tes collections de manière déclarative et expressive.

---

## 1. Les tableaux statiques (1D et 2D)

### Tableau 1D (`Type[]`)
```csharp
string[] agences = new string[4];
agences[0] = "Nile Frontiere";
agences[1] = "FRAM";

// Ou avec initialisation directe
string[] destinations = { "Grece", "Italie", "Crete", "Rhodes" };
int nb = destinations.Length; // Propriété .Length (majuscule)
```

### Tableau rectangulaire 2D (`Type[,]`)
À la différence du C++ (`tab[4][7]`), C# dispose d'une syntaxe dédiée `[,]` pour les matrices rectangulaires :

```csharp
int[,] tabPrix = new int[4, 7]; // 4 lignes (agences), 7 colonnes (destinations)
tabPrix[0, 1] = 864;

int nbLignes = tabPrix.GetLength(0);   // 4
int nbColonnes = tabPrix.GetLength(1); // 7
```

---

## 2. Les collections génériques (`System.Collections.Generic`)

### `List<T>` — La collection incontournable
Une `List<T>` est un tableau redimensionnable automatiquement qui n'accepte que des objets du type `T`.

```csharp
using System.Collections.Generic;

// Déclaration + initialisation (initialiseur de collection)
List<string> villes = new List<string> { "Strasbourg", "Colmar", "Mulhouse" };

villes.Add("Metz");             // Ajout en fin de liste
villes.Insert(0, "Nancy");      // Insertion à l'indice 0
villes.Remove("Colmar");        // Supprime la première occurrence
villes.RemoveAt(0);             // Supprime par indice
bool existe = villes.Contains("Metz");
int nb = villes.Count;          // ⚠️ .Count (pas .Length !)
string premiere = villes[0];    // Accès par indexeur
villes.Clear();                 // Vide toute la liste
```

### `Dictionary<TKey, TValue>` — Clé → Valeur (complément essentiel)
Quand tu cherches souvent un objet par son identifiant unique (ex. numéro d'immatriculation → `Vehicule`, code formation → `Formation`), un `Dictionary` effectue la recherche en **$O(1)$** au lieu de parcourir toute une liste !

```csharp
Dictionary<string, double> tarifs = new Dictionary<string, double>
{
    ["Grece"] = 206.0,
    ["Italie"] = 864.0
};

tarifs["Egypte"] = 331.0; // Ajout ou mise à jour

if (tarifs.TryGetValue("Italie", out double prix))
{
    Console.WriteLine($"Tarif Italie : {prix} €");
}

foreach (KeyValuePair<string, double> entree in tarifs)
{
    Console.WriteLine($"{entree.Key} => {entree.Value} €");
}
```

### `HashSet<T>` — Ensemble sans doublons
Idéal pour stocker des éléments uniques (ex. numéros d'étapes déjà utilisés) et tester l'appartenance en $O(1)$ :

```csharp
HashSet<int> numerosUtilises = new HashSet<int>();
bool ajoute = numerosUtilises.Add(1); // true
bool doublon = numerosUtilises.Add(1); // false (déjà présent !)
```

---

## 3. LINQ (`using System.Linq;`)

LINQ permet d'interroger n'importe quelle collection (`List<T>`, tableau, `Controls`) avec des **expressions lambda** (`p => p.GetAncienneté()`), un peu comme du SQL directement en C# !

| Méthode LINQ | Équivalent SQL | Rôle |
| :--- | :--- | :--- |
| `.Where(x => ...)` | `WHERE` | Filtre les éléments correspondant à un prédicat |
| `.Select(x => ...)` | `SELECT` | Transforme / projette chaque élément |
| `.OrderBy(x => ...)` / `.OrderByDescending(...)` | `ORDER BY ASC/DESC` | Trie les éléments |
| `.FirstOrDefault(x => ...)` | `LIMIT 1` | Renvoie le 1er élément trouvé ou `null` / valeur par défaut |
| `.Any(x => ...)` | `EXISTS` | Renvoie `true` si au moins un élément vérifie la condition |
| `.Count(x => ...)` / `.Sum(...)` / `.Average(...)` | `COUNT` / `SUM` / `AVG` | Agrégations |
| `.OfType<T>()` | Filtre par type | Ne garde que les éléments du type `T` (ex. `RadioButton`) |
| `.ToList()` | Matérialisation | Convertit le résultat (`IEnumerable<T>`) en `List<T>` |

```csharp
using System.Linq;

// Filtrer, trier et projeter en une seule chaîne fluide
List<string> nomsSeniors = lesInscrits
    .Where(p => p.GetAncienneté() >= 5)
    .OrderByDescending(p => p.GetAncienneté())
    .Select(p => p.GetNom())
    .ToList();

// Vérifier si une étape n°3 existe déjà (remplace une boucle complète !)
bool existeDeja = lesEtapes.Any(e => e.getNumEtape() == 3);

// Récupérer un véhicule par immatriculation (ou null s'il n'existe pas)
Vehicule v = lesVehicules.FirstOrDefault(x => x.getNumImma() == "AB-123-CD");
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`CSharp_Voyage` / `Voyage`** : tableaux `string[]` (agences, destinations) et matrice 2D `int[,]` pour les prix.
> - **`ParticipantFormation/ClasseFormation/ClasseFormation/Class1.cs`** : tri décroissant avec **LINQ** avant l'affectation prioritaire des participants :
>
> ```csharp
> // Extrait réel de ParticipantFormation
> lesInscrits = lesInscrits.OrderByDescending(p => p.GetAncienneté()).ToList();
> ```
> - **`CreditCeleste2partie/CreditCeleste/CreditCeleste/frmIntroduction.cs`** et **`frmVoiture.cs`** : filtrage des contrôles d'un `GroupBox` avec `Controls.OfType<RadioButton>()` :
>
> ```csharp
> // Extrait réel de frmIntroduction.cs
> foreach (RadioButton xRadio in grpAgeVehicule.Controls.OfType<RadioButton>())
> {
>     if (xRadio.Text == Globales.uneVoiture.getAgeVoiture())
>     {
>         xRadio.Checked = true;
>         break;
>     }
> }
> ```
> - **`BTS-BLANC`**, **`Restaurant2`**, **`CreditCeleste`**, **`MiniExcursion`** : usage intensif de `List<T>` (`.Add()`, `.Count`, `[i]`, initialiseur `new List<Session> { ... }`).

---

## 5. Points de vigilance : le piège de `List.Contains()` sur un objet !

> [!warning] Point de vigilance — Bug réel dans `MiniExcursion.cs` !
> Dans `C:\BTS\TP\****\C#\MiniExcursion\MiniExcursion\MiniExcursion.cs`, regarde bien tes deux versions de `ajouteEtape` :
>
> ```csharp
> // ❌ Version 1 : NE FONCTIONNE PAS comme attendu !
> public Boolean ajouteEtape(int unNumEtape, string uneDescription, int uneDuréePrévue)
> {
>     if (lesEtapes.Contains(new Etape(unNumEtape, uneDescription, uneDuréePrévue)))
>     {
>         return false;
>     }
>     lesEtapes.Add(new Etape(unNumEtape, uneDescription, uneDuréePrévue));
>     return true;
> }
> ```
>
> **Pourquoi ça renvoie toujours `false` dans le `if` ?**
> Parce que pour une `class` (type référence), `Contains()` compare les objets avec `Object.Equals()`, qui par défaut compare **les adresses mémoire** (références), pas les valeurs des attributs ! Comme tu fais `new Etape(...)`, c'est un **nouvel objet en mémoire**, donc son adresse ne sera **jamais** égale à celle d'une étape déjà présente dans `lesEtapes`.
>
> **Deux bonnes solutions :**
> 1. Ce que tu as corrigé dans `ajouteEtape2` (ou encore plus court avec LINQ `Any`) :
> ```csharp
> // ✅ Version corrigée propre avec LINQ
> public bool ajouteEtape(int unNumEtape, string uneDescription, int uneDuréePrévue)
> {
>     if (lesEtapes.Any(e => e.getNumEtape() == unNumEtape))
>         return false;
>
>     lesEtapes.Add(new Etape(unNumEtape, uneDescription, uneDuréePrévue));
>     return true;
> }
> ```
> 2. Ou redéfinir `Equals(object obj)` et `GetHashCode()` dans la classe `Etape` (voir [[C♯ - POO - Classes, Encapsulation et Composition]]).
>
> **Autre oubli dans `MiniExcursion.cs`** : le constructeur `public MiniExcursion() { }` n'initialisait pas `lesEtapes = new List<Etape>();` ! Appeler `lesEtapes.Add(...)` sans initialisation provoque une `NullReferenceException`.

---

## 🔗 Liens connexes
- [[00 - Index C♯|Index C♯]]
- [[00 - Accueil]]
- [[C♯ - Conditions et Boucles]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[C++ - Tableaux 1D-2D et Conteneurs STL]]
- [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]]

> [!nav] Continuer la lecture
> [[C♯ - Conditions et Boucles|← Conditions & Boucles]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[C♯ - POO - Classes, Encapsulation et Composition|POO : Classes & Composition →]]
