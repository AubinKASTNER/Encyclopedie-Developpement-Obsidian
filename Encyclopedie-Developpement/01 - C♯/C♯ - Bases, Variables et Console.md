---
langage: C#
aliases:
  - "C# - Bases, Variables et Console"
categorie: Fondamentaux
niveau: Fondamental
tags:
  - csharp
  - variables
  - types
  - console
  - conversion
  - random
projets_bts:
  - CSharp_Voyage
  - Voyage
  - ParticipantFormation
  - CreditCeleste2partie
  - DevoirC#
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - Conditions et Boucles|Conditions & Boucles →]]

# C# — Bases, Variables et Console

> [!info] Pourquoi du comment
> C# est un langage **statiquement et fortement typé** : chaque variable possède un type fixe connu dès la compilation. Cela empêche d'additionner accidentellement un texte avec un nombre ou de stocker un décimal dans un entier sans conversion explicite. La classe `Console` fournit quant à elle l'interface d'entrée/sortie standard en ligne de commande pour tester rapidement tes algorithmes et tes classes métier.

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

## 3. Entrées / Sorties Console et Manipulation de chaînes

### Lire et écrire dans la console
- `Console.Write("...")` : affiche sans retour à la ligne.
- `Console.WriteLine("...")` : affiche avec retour à la ligne.
- `Console.ReadLine()` : lit toute la ligne tapée par l'utilisateur et renvoie toujours un `string`.
- `Console.ReadKey()` : attend l'appui sur une touche (souvent utilisé à la fin du `Main` sous Visual Studio).

### Concaténation vs Interpolation de chaînes (`$"..."`)
En C# moderne (C# 6+), l'**interpolation** avec le préfixe `$` est bien plus lisible que les concaténations `+` :

```csharp
string nom = "Dupont";
int anciennete = 5;
double prix = 1245.5;

// Concaténation classique
Console.WriteLine("Nom : " + nom + ", ancienneté : " + anciennete + " ans");

// Interpolation moderne (avec formatage : F2 = 2 décimales, C2 = monnaie)
Console.WriteLine($"Nom : {nom}, ancienneté : {anciennete} ans, prix : {prix:F2} €");
```

Autres utilitaires de `string` que tu as pratiqués :
- `string.IsNullOrEmpty(texte)` : retourne `true` si la chaîne est `null` ou `""`.
- `string.IsNullOrWhiteSpace(texte)` : encore plus sûr — détecte aussi les chaînes contenant uniquement des espaces `"   "`.
- `Environment.NewLine` : saut de ligne portable (`\r\n` sous Windows, `\n` sous Linux).

---

## 4. Conversions de types (`Parse`, `Convert`, `TryParse`)

Puisque `Console.ReadLine()` ou `txtMontant.Text` (en WinForms) renvoie toujours un `string`, tu dois convertir le texte en nombre avant de calculer.

```csharp
// 1. int.Parse / double.Parse (lève FormatException si la saisie est invalide)
int quantite = int.Parse("42");
double taux = double.Parse("3,5"); // Attention à la culture FR (virgule vs point)

// 2. Convert.ToDouble / Convert.ToInt32 (renvoie 0 si la valeur est null, mais lève FormatException si texte invalide)
double note = Convert.ToDouble(Console.ReadLine());

// 3. ✅ BONNE PRATIQUE : TryParse (ne plante JAMAIS le programme !)
Console.Write("Entrez votre âge : ");
string saisie = Console.ReadLine();

if (int.TryParse(saisie, out int age) && age > 0)
{
    Console.WriteLine($"Âge valide : {age} ans");
}
else
{
    Console.WriteLine("Saisie invalide, veuillez saisir un entier positif.");
}
```

> [!tip] Bonne pratique
> Préfère toujours `int.TryParse` / `double.TryParse` / `decimal.TryParse` dès que la donnée provient d'un utilisateur (Console ou WinForms). En cas de saisie erronée (`"abc"` ou champ vide), ton application affiche un message propre au lieu de planter avec une `FormatException`.

---

## 5. Génération de nombres aléatoires (`Random`)

```csharp
Random alea = new Random(); // À instancier UNE SEULE FOIS hors d'une boucle !
int prixAleatoire = alea.Next(100, 1001); // Entier entre 100 inclus et 1000 inclus (1001 exclu)
double pourcentage = alea.NextDouble();   // Flottant entre 0.0 inclus et 1.0 exclu
```

---

## 6. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`CSharp_Voyage` et `Voyage`** (`C:\BTS\TP\****\C#\CSharp_Voyage\`) : utilisation de `int.MaxValue` pour rechercher le prix minimum d'un voyage, `Random` pour générer des tarifs aléatoires, et `Console.WriteLine` / `Console.ReadLine` pour l'interaction utilisateur.
> - **`ParticipantFormation`** (`C:\BTS\TP\****\C#\ParticipantFormation\`) : utilisation de l'interpolation `$"..."` pour formater proprement l'affichage des participants et de leurs sessions.
> - **`CreditCeleste2partie/Crédit/Crédit/Credit.cs`** : validation de champs vides avec `string.IsNullOrEmpty(...)` et conversion avec `double.Parse(...)` :
>
> ```csharp
> // Extrait réel de CreditCeleste2partie/Crédit/Crédit/Credit.cs
> if (string.IsNullOrEmpty(txtMontant.Text))
> {
>     CalculVB calcul = new CalculVB(0, double.Parse(txtDuree.Text), double.Parse(txtTaux.Text), double.Parse(txtMensualite.Text));
>     MessageBox.Show("Le montant est : " + calcul.calculMontant());
> }
> ```
> - **`DevoirC#`** (`C:\BTS\TP\****\Aubin-KASTNER\DevoirC#\`) : lecture Console avec `Convert.ToDouble(Console.ReadLine())` et pause avec `Console.ReadKey()`.

---

## 7. Points de vigilance

> [!warning] Point de vigilance
> 1. **Division entière piégeuse** : en C#, `5 / 2` vaut **`2`** (pas `2.5`) car les deux opérandes sont des `int` ! Pour obtenir un résultat décimal, au moins un opérande doit être flottant : `5.0 / 2` ou `(double)a / b`.
> 2. **Séparateur décimal (`,` vs `.`)** : sur un Windows en français, `double.Parse("3.5")` peut être interprété comme `35` ou lever une `FormatException` car la culture FR attend `"3,5"`. Pour accepter le point partout : `double.Parse("3.5", CultureInfo.InvariantCulture)`.
> 3. **`new Random()` dans une boucle** : en .NET Framework 4.7.2, instancier `new Random()` à chaque itération d'une boucle rapide réutilise la même graine (l'horloge système) et génère **le même nombre en boucle** ! Instancie-le toujours avant la boucle.
> 4. **Finance et `double`** : `0.1 + 0.2 == 0.3` vaut **`false`** avec `double` (à cause du codage binaire IEEE 754 : `0.30000000000000004`). Utilise `decimal` (`0.1m + 0.2m == 0.3m` → `true`) pour tout montant monétaire.

---

## 🔗 Liens connexes
- [[00 - Index C♯|Index C♯]]
- [[00 - Accueil]]
- [[C♯ - Conditions et Boucles]]
- [[C♯ - Dates, Exceptions et Fichiers]]
- [[VB.NET - Bases, Variables, Conditions et Boucles]]
- [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]]

> [!nav] Continuer la lecture
> [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[C♯ - Conditions et Boucles|Conditions & Boucles →]]
