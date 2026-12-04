---
langage: C#
aliases:
  - "C# - Bases"
categorie: Fondamentaux
niveau: Fondamental
tags:
  - csharp
  - variables
  - types
  - random
projets_bts:
  - CSharp_Voyage
  - Voyage
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[02 - C♯ - Console|Console →]]

# C# — Bases, Types et Variables

> [!info] Pourquoi du comment
> C# est un langage **statiquement et fortement typé** : chaque variable possède un type fixe connu dès la compilation. Cela empêche d'additionner accidentellement un texte avec un nombre ou de stocker un décimal dans un entier sans conversion explicite.

---

## 1. Structure minimale d'un programme Console (.NET Framework 4.7.2)

```csharp
using System; // Importe Console, Convert, Random, DateTime...

namespace MonProjet
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Bonjour BTS SIO !");
            Console.ReadKey(); // Met en pause la fenêtre avant fermeture
        }
    }
}
```

- `using System;` évite d'écrire `System.Console.WriteLine(...)` à chaque ligne.
- `namespace` regroupe logiquement tes classes pour éviter les conflits de noms.
- `static void Main(string[] args)` est le **point d'entrée** unique d'une application Console.

---

## 2. Les types de données essentiels

| Type C# | Catégorie | Taille / Précision | Exemple | Usage typique |
| :--- | :--- | :--- | :--- | :--- |
| `int` | Entier signé | 32 bits (`-2 147 483 648` à `2 147 483 647`) | `int age = 19;` | Compteurs, indices, quantités |
| `long` | Grand entier | 64 bits | `long population = 68000000L;` | Grands identifiants, timestamps |
| `double` | Flottant binaire | 64 bits (~15 chiffres) | `double taux = 3.5;` | Calculs scientifiques, moyennes |
| `decimal` | Décimal exact | 128 bits (~28 chiffres) | `decimal prix = 19.99m;` | **Finance, prix, TVA (zéro erreur d'arrondi)** |
| `bool` | Booléen | `true` / `false` | `bool trouve = false;` | Drapeaux, conditions |
| `char` | Caractère Unicode | 16 bits (guillemets simples) | `char initiale = 'A';` | Un seul caractère |
| `string` | Chaîne de caractères | Immuable (guillemets doubles) | `string nom = "Aubin";` | Textes, noms, requêtes |

### Constantes spéciales, `const` et `var`
- **`int.MaxValue` / `int.MinValue`** : bornes maximale et minimale d'un `int` (très utile pour initialiser une recherche de minimum, comme tu l'as fait dans `CSharp_Voyage`).
- **`const`** : déclare une valeur immuable connue à la compilation (par convention en `UPPER_SNAKE_CASE` ou `PascalCase` en C#).
- **`var`** : **inférence de type** à la compilation. La variable reste **fortement typée** (ce n'est pas du typage dynamique comme en Python ou JavaScript !).

```csharp
const double TAUX_TVA = 0.20;
var message = "Bienvenue";   // Le compilateur déduit string
var compteur = 0;            // Le compilateur déduit int
// compteur = "texte";       // ❌ Erreur de compilation !
```

---

## 3. Génération de nombres aléatoires (`Random`)

```csharp
Random alea = new Random(); // À instancier UNE SEULE FOIS hors d'une boucle !
int prixAleatoire = alea.Next(100, 1001); // Entier entre 100 inclus et 1000 inclus (1001 exclu)
double pourcentage = alea.NextDouble();   // Flottant entre 0.0 inclus et 1.0 exclu
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`CSharp_Voyage` et `Voyage`** (`C:\BTS\TP\****\C#\CSharp_Voyage\`) : utilisation de `int.MaxValue` pour rechercher le prix minimum d'un voyage et `Random` pour générer des tarifs aléatoires.

---

## 5. Points de vigilance

> [!warning] Point de vigilance
> 1. **Division entière piégeuse** : en C#, `5 / 2` vaut **`2`** (pas `2.5`) car les deux opérandes sont des `int` ! Pour obtenir un résultat décimal, au moins un opérande doit être flottant : `5.0 / 2` ou `(double)a / b`.
> 2. **`new Random()` dans une boucle** : en .NET Framework 4.7.2, instancier `new Random()` à chaque itération d'une boucle rapide réutilise la même graine (l'horloge système) et génère **le même nombre en boucle** ! Instancie-le toujours avant la boucle.
> 3. **Finance et `double`** : `0.1 + 0.2 == 0.3` vaut **`false`** avec `double` (à cause du codage binaire IEEE 754 : `0.30000000000000004`). Utilise `decimal` (`0.1m + 0.2m == 0.3m` → `true`) pour tout montant monétaire.

---

> [!nav] Continuer la lecture
> [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[02 - C♯ - Console|Console →]]
