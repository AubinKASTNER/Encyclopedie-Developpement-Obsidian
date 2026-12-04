---
langage: C#
aliases:
  - "C# - Exceptions"
categorie: Bibliothèque Standard
niveau: Intermédiaire
tags:
  - csharp
  - exceptions
  - try-catch
projets_bts:
  - DataBase
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[14 - C♯ - Dates|← Dates]] [[16 - C♯ - Fichiers|Fichiers →]]

# C# — Gestion des Exceptions (`try / catch / finally`)

> [!info] Pourquoi du comment
> Une **exception** est un objet qui signale une erreur à l'exécution (réseau coupé, saisie invalide, fichier introuvable). Sans bloc `try / catch`, elle fait planter immédiatement le programme.

---

## 1. Attraper du plus précis au plus général

On place **toujours** les exceptions spécialisées avant le `catch (Exception ex)` générique :

```csharp
using System;
using System.Data.SqlClient;

try
{
    int km = int.Parse(saisieUtilisateur);
    if (km < 0)
    {
        // Lever volontairement une exception métier
        throw new ArgumentOutOfRangeException(nameof(km), "Le kilométrage ne peut pas être négatif.");
    }
    // ... opération SQL ou fichier
}
catch (FormatException)
{
    Console.WriteLine("Erreur : veuillez saisir un nombre entier valide.");
}
catch (SqlException sqlEx)
{
    Console.WriteLine($"Erreur SQL Server (code {sqlEx.Number}) : {sqlEx.Message}");
}
catch (Exception ex)
{
    // Filet de sécurité final
    Console.WriteLine($"Erreur inattendue : {ex.Message}");
}
finally
{
    // Toujours exécuté, qu'il y ait eu une exception ou non !
    Console.WriteLine("Fin du traitement.");
}
```

---

## 2. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`DataBase/ConsLecture/Program.cs`** et **`CreditCeleste2partie/CreditCeleste/frmAccueil.cs`** : gestion des erreurs SQL avec `try / catch (Exception ex)` et affichage via `Console.WriteLine` ou `MessageBox.Show("Erreur : " + ex.Message)`.

---

## 3. Point de vigilance

> [!warning] Point de vigilance — Jamais de `catch (Exception) { }` vide !
> Avaler une exception sans message ni log rend les bugs impossibles à diagnostiquer.

---

> [!nav] Continuer la lecture
> [[14 - C♯ - Dates|← Dates]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[16 - C♯ - Fichiers|Fichiers →]]
