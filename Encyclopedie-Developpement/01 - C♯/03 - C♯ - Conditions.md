---
langage: C#
aliases:
  - "C# - Conditions"
categorie: Structures de contrôle
niveau: Fondamental
tags:
  - csharp
  - conditions
  - switch
projets_bts:
  - ChoixDuParcours
  - CreditCeleste2partie
  - MiniExcursion
  - Restaurant2
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[02 - C♯ - Console|← Console]] [[04 - C♯ - Boucles|Boucles →]]

# C# — Conditions (`if`, Ternaire, `switch`)

> [!info] Pourquoi du comment
> Les **structures conditionnelles** permettent à un programme de choisir un chemin d'exécution selon l'état des données (`if / else if / else`, opérateur ternaire `? :`, ou `switch / case`).

---

## 1. `if / else if / else` et opérateurs logiques

En C#, les opérateurs booléens sont :
- `&&` (**ET logique** avec court-circuit : si la gauche est fausse, la droite n'est pas évaluée)
- `||` (**OU logique** avec court-circuit)
- `!` (**NON logique**)
- `==`, `!=`, `<`, `<=`, `>`, `>=` (comparaisons)

```csharp
if (moyenne >= 16)
{
    Console.WriteLine("Mention Très Bien");
}
else if (moyenne >= 12)
{
    Console.WriteLine("Mention Assez Bien / Bien");
}
else if (moyenne >= 10)
{
    Console.WriteLine("Admis");
}
else
{
    Console.WriteLine("Ajourné");
}
```

---

## 2. L'opérateur ternaire `condition ? valeurSiVrai : valeurSiFaux`

Très utile pour affecter une variable sur une seule ligne quand l'alternative est simple :

```csharp
string statut = (nbInscrits >= nbPlaces) ? "Complet" : "Places disponibles";
```

> [!tip] Bonne pratique
> Si tu retournes directement un booléen, évite `return (a == b) ? true : false;` (qui est redondant — tu l'avais d'ailleurs commenté dans `MiniExcursion.cs` !). Écris simplement `return a == b;`.

---

## 3. `switch / case / default`

Quand tu testes **une même variable** contre plusieurs valeurs exactes (`int`, `char`, `string`, `enum`), `switch` est beaucoup plus propre qu'une cascade de `else if`.

```csharp
Console.Write("Choix du menu (1-3) : ");
string choix = Console.ReadLine();

switch (choix)
{
    case "1":
        Console.WriteLine("Afficher les véhicules");
        break; // Obligatoire en C# !
    case "2":
    case "3": // Plusieurs cas regroupés
        Console.WriteLine("Gérer les entretiens");
        break;
    default:  // Cas par défaut si aucune correspondance
        Console.WriteLine("Choix invalide.");
        break;
}
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`ChoixDuParcours/ELEVE`**, **`Restaurant2`**, **`MiniExcursion`** et **`CreditCeleste2partie`** : cascades `if / else if / else` et retours booléens.

---

## 5. Point de vigilance

> [!warning] Point de vigilance — Piège du `if` non exclusif
> Dans `CreditCeleste2partie/Crédit/Crédit/Credit.cs`, 4 `if` séparés testent quel champ est vide. Si deux champs sont vides à la fois, les deux `if` s'exécutent et le `double.Parse("")` plante. Utilise `if / else if` + validation préalable.

---

> [!nav] Continuer la lecture
> [[02 - C♯ - Console|← Console]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[04 - C♯ - Boucles|Boucles →]]
