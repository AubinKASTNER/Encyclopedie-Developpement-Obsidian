---
langage: C#
aliases:
  - "C# - Listes"
categorie: Structures de données
niveau: Intermédiaire
tags:
  - csharp
  - list
  - collections
  - dictionary
  - hashset
projets_bts:
  - BTS-BLANC
  - Restaurant2
  - CreditCeleste
  - MiniExcursion
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[05 - C♯ - Tableaux|← Tableaux]] [[07 - C♯ - LINQ|LINQ →]]

# C# — Collections génériques (`List<T>`, `Dictionary`, `HashSet`)

> [!info] Pourquoi du comment
> Dès que le nombre d'éléments (clients, véhicules, étapes) varie dynamiquement, on remplace les tableaux fixes par les **collections génériques** de `System.Collections.Generic` : `List<T>`, `Dictionary<TKey, TValue>` et `HashSet<T>`.

---

## 1. `List<T>` — La collection incontournable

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

---

## 2. `Dictionary<TKey, TValue>` — Clé → Valeur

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

---

## 3. `HashSet<T>` — Ensemble sans doublons

Idéal pour stocker des éléments uniques (ex. numéros d'étapes déjà utilisés) et tester l'appartenance en $O(1)$ :

```csharp
HashSet<int> numerosUtilises = new HashSet<int>();
bool ajoute = numerosUtilises.Add(1); // true
bool doublon = numerosUtilises.Add(1); // false (déjà présent !)
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`BTS-BLANC`**, **`Restaurant2`**, **`CreditCeleste`**, **`MiniExcursion`** : usage intensif de `List<T>` (`.Add()`, `.Count`, `[i]`, initialiseur `new List<Session> { ... }`).

---

## 5. Point de vigilance : le piège de `List.Contains()` sur un objet !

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
> 2. Ou redéfinir `Equals(object obj)` et `GetHashCode()` dans la classe `Etape` (voir [[08 - C♯ - Classes|Classes]]).
>
> **Autre oubli dans `MiniExcursion.cs`** : le constructeur `public MiniExcursion() { }` n'initialisait pas `lesEtapes = new List<Etape>();` ! Appeler `lesEtapes.Add(...)` sans initialisation provoque une `NullReferenceException`.

---

> [!nav] Continuer la lecture
> [[05 - C♯ - Tableaux|← Tableaux]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[07 - C♯ - LINQ|LINQ →]]
