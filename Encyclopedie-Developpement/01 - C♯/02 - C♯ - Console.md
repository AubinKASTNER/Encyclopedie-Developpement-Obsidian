---
langage: C#
aliases:
  - "C# - Console"
categorie: Fondamentaux
niveau: Fondamental
tags:
  - csharp
  - console
  - conversion
  - string
projets_bts:
  - CSharp_Voyage
  - ParticipantFormation
  - CreditCeleste2partie
  - DevoirC#
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[01 - C♯ - Bases|← Bases]] [[03 - C♯ - Conditions|Conditions →]]

# C# — Console, Chaînes et Conversions

> [!info] Pourquoi du comment
> La classe `Console` fournit l'interface d'entrée/sortie standard en ligne de commande pour tester rapidement tes algorithmes et tes classes métier. Comme toute saisie renvoie un `string`, maîtriser l'interpolation et les conversions sécurisées (`TryParse`) est indispensable.

---

## 1. Entrées / Sorties Console et Manipulation de chaînes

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

## 2. Conversions de types (`Parse`, `Convert`, `TryParse`)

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

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`CSharp_Voyage` et `Voyage`** (`C:\BTS\TP\****\C#\CSharp_Voyage\`) : `Console.WriteLine` / `Console.ReadLine` pour l'interaction utilisateur.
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

## 4. Point de vigilance

> [!warning] Point de vigilance — Séparateur décimal (`,` vs `.`)
> Sur un Windows en français, `double.Parse("3.5")` peut être interprété comme `35` ou lever une `FormatException` car la culture FR attend `"3,5"`. Pour accepter le point partout : `double.Parse("3.5", CultureInfo.InvariantCulture)`.

---

> [!nav] Continuer la lecture
> [[01 - C♯ - Bases|← Bases]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[03 - C♯ - Conditions|Conditions →]]
