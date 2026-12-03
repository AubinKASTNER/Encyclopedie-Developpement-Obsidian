---
langage: VB.NET
categorie: Index
niveau: Fondamental
tags:
  - vbnet
  - dotnet
  - index
  - bts-sio
projets_bts:
  - Calcul
  - Chronometre
  - PIZZA_VB
  - DATABASE
  - DevoirVB
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🟣 Index — VB.NET (.NET Framework 4.7.2)

> [!info] Pourquoi du comment
> **VB.NET** (*Visual Basic .NET*) partage exactement le même socle technique que **C#** : le **Framework .NET**, le **CLR** et le **CTS**. Sa syntaxe verbeuse en anglais naturel (`If ... Then ... End If`, `For ... Next`, `Sub` / `Function`, insensibilité à la casse) le rend très lisible et très répandu dans les applications métiers Windows historiques (WinForms, ERP, banques) ainsi que pour l'interopérabilité directe avec C# via des **DLL**.

---

## 🗺️ Sommaire des fiches VB.NET

1. [[VB.NET - Bases, Variables, Conditions et Boucles]] — `Option Explicit/Strict`, `Module`, `Dim ... As`, opérateurs (`^`, `&`, `AndAlso`, `IsNot`), `If/ElseIf`, `Select Case`, boucles (`For`, `For Each`, `While`, `Do Loop`), `TryCast`, `List(Of T)` et `Try/Catch`.
2. [[VB.NET - Procédures, Fonctions et POO (DLL)]] — `Sub` vs `Function`, `ByVal` vs `ByRef`, retour historique vs `Return`, classes, `Me`, `Sub New`, `Property`, héritage (`Inherits`, `Overridable`/`Overrides`), `Interface`, et bibliothèque financière **DLL** appelée depuis C#.
3. [[VB.NET - WinForms, Événements et Dates]] — Événements `Handles` (simple et multi-contrôles), filtrage clavier `KeyPress`, `Now` / `Format` / `DateDiff`, composant `Timer`, `MessageBox.Show` et fermeture propre (`Application.Exit()` vs `End`).
4. [[VB.NET - Connexion Base de Données (ADO.NET)]] — Mode **déconnecté** (`SqlDataAdapter`, `SqlCommandBuilder`, `DataSet`, `DataRow`, navigation par curseur) et mode **connecté** (`SqlCommand`, `ExecuteNonQuery`), correction de la faille d'injection SQL et débogage du `DataSet`.

---

## 📂 Cartographie de tes projets BTS en VB.NET

> [!example] Dans tes projets BTS
> Tous tes projets VB.NET se trouvent dans `C:\BTS\TP\****\VB\`, `C:\BTS\TP\****\Aubin-KASTNER\DevoirVB\` et `C:\BTS\TP\****\C#\CreditCeleste2partie\CalculVb\` :
>
> | Projet | Notions clés pratiquées | Fiches associées |
> | :--- | :--- | :--- |
> | **Calcul** | WinForms, `KeyPress`, `Char.IsDigit`, `e.Handled`, `Val()` | [[VB.NET - WinForms, Événements et Dates]] |
> | **Chronometre** | `Option Explicit On`, `Now`, `Format`, `DateDiff`, `.Enabled`, `End` | [[VB.NET - WinForms, Événements et Dates]] |
> | **PIZZA_VB** | `Handles` multi-contrôles, `For Each`, `TryCast`, `AndAlso`, limite à 4 ingrédients | [[VB.NET - Bases, Variables, Conditions et Boucles]], [[VB.NET - WinForms, Événements et Dates]] |
> | **DevoirVB** (`ClDevoir` + `PPDevoir`) | `Module`, `Sub Main()`, `Class`, `ByVal`, retour historique (`moyenne = ...`), `Convert.ToDouble`, `CStr` | [[VB.NET - Procédures, Fonctions et POO (DLL)]] |
> | **CalculVb** (dans `CreditCeleste2partie`) | DLL `Namespace Credit`, `Public Class CalculVB`, `Me`, `Sub New` surchargés, dichotomie `For 1 To 100`, **appelée depuis C#** | [[VB.NET - Procédures, Fonctions et POO (DLL)]], [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]] |
> | **DATABASE** | ADO.NET déconnecté (`SqlDataAdapter`, `DataSet`, `SqlCommandBuilder`, `DBNull.Value`) + connecté (`INSERT`) | [[VB.NET - Connexion Base de Données (ADO.NET)]] |

---

## 🔗 Liens connexes
- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[00 - Index C♯|Index C♯]] *(langage frère sur la même plateforme .NET)*
- [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]]
- [[00 - Index SQL|Index SQL]]
