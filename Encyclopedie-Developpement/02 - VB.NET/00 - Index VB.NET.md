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

## 🗺️ Parcours d'apprentissage (8 fiches atomiques)

### Fondamentaux
1. [[01 - VB.NET - Bases|Bases]] — `Option Explicit/Strict`, `Module`, `Dim ... As`, opérateurs (`^`, `&`, `AndAlso`, `IsNot`), conversions (`Val()`, `TryParse`) et `Try/Catch`.
2. [[02 - VB.NET - Conditions|Conditions]] — `If/ElseIf/Else`, `Select Case` (intervalles `To`, `Is >=`), opérateur ternaire `If()` et piège `And` vs `AndAlso`.
3. [[03 - VB.NET - Boucles|Boucles]] — `For`, `For Each`, `While`, `Do ... Loop`, `TryCast` et collections `List(Of T)`.
4. [[04 - VB.NET - Fonctions|Fonctions]] — `Sub` vs `Function`, retour historique VB6 vs `Return`, `ByVal` vs `ByRef`.

### POO, Interface Graphique & Données
5. [[05 - VB.NET - POO et DLL|POO et DLL]] — Classes, `Me`, `Sub New`, `Property`, héritage (`Inherits`, `Overridable`/`Overrides`), `Interface` et DLL appelée depuis C#.
6. [[06 - VB.NET - WinForms|WinForms]] — Événements `Handles` (simple et multi-contrôles), filtrage clavier `KeyPress`, `MessageBox.Show` et `Application.Exit()`.
7. [[07 - VB.NET - Dates|Dates]] — `Now`, `Format` (`HH` vs `hh`), `DateDiff`, `TimeSpan` et composant `Timer`.
8. [[08 - VB.NET - ADO.NET|ADO.NET]] — Mode déconnecté (`SqlDataAdapter`, `SqlCommandBuilder`, `DataSet`) et mode connecté (`SqlCommand`, requêtes paramétrées).

---

## 📂 Cartographie de tes projets BTS en VB.NET

> [!example] Dans tes projets BTS
> Tous tes projets VB.NET se trouvent dans `C:\BTS\TP\****\VB\`, `C:\BTS\TP\****\Aubin-KASTNER\DevoirVB\` et `C:\BTS\TP\****\C#\CreditCeleste2partie\CalculVb\` :
>
> | Projet | Notions clés pratiquées | Fiches associées |
> | :--- | :--- | :--- |
> | **Calcul** | WinForms, `KeyPress`, `Char.IsDigit`, `e.Handled`, `Val()` | [[01 - VB.NET - Bases\|Bases]], [[06 - VB.NET - WinForms\|WinForms]] |
> | **Chronometre** | `Option Explicit On`, `Now`, `Format`, `DateDiff`, `.Enabled`, `End` | [[01 - VB.NET - Bases\|Bases]], [[07 - VB.NET - Dates\|Dates]] |
> | **PIZZA_VB** | `Handles` multi-contrôles, `For Each`, `TryCast`, `AndAlso`, limite à 4 ingrédients | [[02 - VB.NET - Conditions\|Conditions]], [[03 - VB.NET - Boucles\|Boucles]], [[06 - VB.NET - WinForms\|WinForms]] |
> | **DevoirVB** (`ClDevoir` + `PPDevoir`) | `Module`, `Sub Main()`, `Class`, `ByVal`, retour historique (`moyenne = ...`), `Convert.ToDouble`, `CStr` | [[04 - VB.NET - Fonctions\|Fonctions]], [[05 - VB.NET - POO et DLL\|POO et DLL]] |
> | **CalculVb** (dans `CreditCeleste2partie`) | DLL `Namespace Credit`, `Public Class CalculVB`, `Me`, `Sub New` surchargés, dichotomie `For 1 To 100`, **appelée depuis C#** | [[03 - VB.NET - Boucles\|Boucles]], [[05 - VB.NET - POO et DLL\|POO et DLL]], [[11 - C♯ - DLL\|C♯ DLL]] |
> | **DATABASE** | ADO.NET déconnecté (`SqlDataAdapter`, `DataSet`, `SqlCommandBuilder`, `DBNull.Value`) + connecté (`INSERT`) | [[08 - VB.NET - ADO.NET\|ADO.NET]] |
