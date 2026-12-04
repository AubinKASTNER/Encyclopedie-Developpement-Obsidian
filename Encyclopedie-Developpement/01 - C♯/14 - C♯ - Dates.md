---
langage: C#
aliases:
  - "C# - Dates"
categorie: Bibliothèque Standard
niveau: Intermédiaire
tags:
  - csharp
  - datetime
  - timespan
projets_bts:
  - BTS-BLANC
  - MiniExcursion
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[13 - C♯ - ADO.NET|← ADO.NET]] [[15 - C♯ - Exceptions|Exceptions →]]

# C# — Dates et Durées (`DateTime`, `TimeSpan`)

> [!info] Pourquoi du comment
> Toute application métier manipule le **temps** : dates de garantie, dates d'entretien, horaires de départ ou durées. En C#, `DateTime` représente un instant précis et `TimeSpan` représente une durée ou une heure dans la journée.

---

## 1. `DateTime` — Un instant précis (date + heure)

`DateTime` est une structure immuable : toute méthode comme `.AddDays()` renvoie une **nouvelle** `DateTime` sans modifier l'originale !

```csharp
DateTime maintenant = DateTime.Now;                // Date et heure locales actuelles
DateTime aujourdhui = DateTime.Today;              // Date du jour à 00:00:00
DateTime finGarantie = new DateTime(2026, 3, 12);  // Année, Mois, Jour

// Formatage
Console.WriteLine(finGarantie.ToShortDateString());         // "12/03/2026" (selon culture)
Console.WriteLine(finGarantie.ToString("dd/MM/yyyy HH:mm")); // Format explicite garanti

// Calculs (attention : immuable !)
DateTime dansDeuxAns = finGarantie.AddYears(2);
bool estExpiree = DateTime.Today > finGarantie;

// Parsing sécurisé
if (DateTime.TryParse("12/03/2026", out DateTime dateSaisie))
{
    Console.WriteLine($"Jour de la semaine : {dateSaisie.DayOfWeek}");
}
```

---

## 2. `TimeSpan` — Une durée ou une heure dans la journée

Utilisé dans `MiniExcursion` pour représenter `heureDépart` ou une différence entre deux `DateTime` :

```csharp
TimeSpan heureDepart = new TimeSpan(9, 30, 0);          // 09:30:00
TimeSpan dureeExcursion = TimeSpan.FromMinutes(135);    // 02:15:00
TimeSpan heureRetour = heureDepart.Add(dureeExcursion); // 11:45:00

Console.WriteLine($"Durée : {dureeExcursion:hh\\:mm}"); // "02:15"

// Différence entre deux dates
TimeSpan ecart = finGarantie - DateTime.Today;
Console.WriteLine($"Jours restants : {ecart.Days}");
```

---

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`BTS-BLANC`** (`VehiculeSousGarantie.cs`, `Entretien.cs`, `Program.cs`) : création de dates précises avec `new DateTime(2026, 3, 12)`, utilisation de `DateTime.Now` et affichage formaté via `.ToShortDateString()`.
> - **`MiniExcursion`** (`MiniExcursionPlannifie.cs`) : attribut `TimeSpan heureDépart` pour planifier l'horaire d'une excursion dans une journée.

---

## 4. Point de vigilance

> [!warning] Point de vigilance — `DateTime` est immuable
> Écrire `maDate.AddDays(5);` seul ne fait **rien** ! Il faut écrire `maDate = maDate.AddDays(5);`.

---

> [!nav] Continuer la lecture
> [[13 - C♯ - ADO.NET|← ADO.NET]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[15 - C♯ - Exceptions|Exceptions →]]
