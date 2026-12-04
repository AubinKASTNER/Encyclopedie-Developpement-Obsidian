---
langage: C#
aliases:
  - "C# - LINQ"
categorie: Structures de données
niveau: Intermédiaire
tags:
  - csharp
  - linq
  - lambda
projets_bts:
  - ParticipantFormation
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[06 - C♯ - Listes|← Listes]] [[08 - C♯ - Classes|Classes →]]

# C# — Requêtes LINQ (`System.Linq`)

> [!info] Pourquoi du comment
> **LINQ** (*Language Integrated Query*) permet d'interroger, filtrer, trier et transformer n'importe quelle collection (`List<T>`, tableau, `Controls`) avec des **expressions lambda** (`p => p.GetAncienneté()`), un peu comme du SQL directement en C# !

---

## 1. Les méthodes LINQ indispensables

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

---

## 2. Exemples d'utilisation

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

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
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

---

> [!nav] Continuer la lecture
> [[06 - C♯ - Listes|← Listes]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[08 - C♯ - Classes|Classes →]]
