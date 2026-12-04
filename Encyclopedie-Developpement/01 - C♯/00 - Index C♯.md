---
langage: C#
aliases:
  - "Index C#"
categorie: Index
niveau: Fondamental
tags:
  - csharp
  - dotnet
  - index
  - bts-sio
projets_bts:
  - CreditCeleste
  - CreditCeleste2partie
  - BTS-BLANC
  - ParticipantFormation
  - MereFille
  - MiniExcursion
  - Restaurant2
  - CSharp_Voyage
  - ChoixDuParcours
  - DataBase
  - DevoirC#
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🔷 Index — C# (.NET Framework 4.7.2)

> [!info] Pourquoi du comment
> **C#** (prononcé *C Sharp*) est le langage phare de l'écosystème **.NET** de Microsoft. Fortement typé, orienté objet de bout en bout et compilé en code intermédiaire (**CIL / IL**) exécuté par le **CLR** (*Common Language Runtime*), il te permet de créer aussi bien des applications **Console**, des interfaces bureau **WinForms / WPF**, des bibliothèques réutilisables (**DLL**), que des API Web modernes (**ASP.NET Core**).

---

## 🗺️ Parcours d'apprentissage (16 fiches atomiques)

### 1. Fondamentaux & Structures de contrôle
1. [[01 - C♯ - Bases|Bases]] — Structure Console (`Main`), types primitifs (`int`, `double`, `decimal`), `const`, `var` et `Random`.
2. [[02 - C♯ - Console|Console]] — Entrées/sorties `Console`, interpolation `$"..."`, `IsNullOrWhiteSpace` et conversions (`Parse`, `Convert`, `TryParse`).
3. [[03 - C♯ - Conditions|Conditions]] — `if / else if / else`, opérateurs logiques, ternaire `? :` et `switch / case / default`.
4. [[04 - C♯ - Boucles|Boucles]] — `for`, `foreach`, `while` avec drapeau, `do...while`, `break` et `continue`.

### 2. Structures de données & LINQ
5. [[05 - C♯ - Tableaux|Tableaux]] — Tableaux statiques 1D (`Type[]`) et matrices 2D rectangulaires (`Type[,]`).
6. [[06 - C♯ - Listes|Listes]] — `List<T>`, `Dictionary<TKey, TValue>`, `HashSet<T>` et piège de `Contains()` sur objet.
7. [[07 - C♯ - LINQ|LINQ]] — Requêtes déclaratives `Where`, `Select`, `OrderByDescending`, `Any`, `FirstOrDefault` et `OfType<T>()`.

### 3. Programmation Orientée Objet & Architecture
8. [[08 - C♯ - Classes|Classes]] — Encapsulation, propriétés, surcharges, `static`, `enum`, `ToString()`/`Equals()`, composition et Singleton.
9. [[09 - C♯ - Héritage|Héritage]] — Héritage simple `:`, `base`, `protected`, masquage (`new`) vs polymorphisme (`virtual`/`override`), `is` et downcast.
10. [[10 - C♯ - Interfaces|Interfaces]] — Classes `abstract`, contrats `interface` (`IComparable`, `IFacturable`) et comparatif.
11. [[11 - C♯ - DLL|DLL]] — Solutions multi-projets, bibliothèques de classes (`Class Library`) et interopérabilité **C# ↔ VB.NET** via le CLR.

### 4. Applications graphiques, Données & Robustesse
12. [[12 - C♯ - WinForms|WinForms]] — Architecture `Form`, contrôles (`TextBox`, `ComboBox`, `DataGridView`), événements, validation et navigation.
13. [[13 - C♯ - ADO.NET|ADO.NET]] — SQL Server (`SqlConnection`, `SqlCommand`, `SqlDataReader`), `.env`, `using`, requêtes paramétrées et CRUD.
14. [[14 - C♯ - Dates|Dates]] — Manipulation de `DateTime` (immuabilité, formatage, `TryParse`) et `TimeSpan`.
15. [[15 - C♯ - Exceptions|Exceptions]] — Gestion des erreurs `try / catch / finally` et levée d'exceptions `throw`.
16. [[16 - C♯ - Fichiers|Fichiers]] — Lecture/écriture `System.IO` (`File`, `StreamReader`/`StreamWriter`), CSV et sérialisation JSON.

---

## 📂 Cartographie de tes projets BTS en C#

> [!example] Dans tes projets BTS
> Voici la liste complète des projets C# que tu as réalisés en cours et en TP (tous ciblant **.NET Framework 4.7.2** dans `C:\BTS\TP\****\C#\` et `C:\BTS\AP-Devoir\`) :
>
> | Projet | Notions clés pratiquées | Fiches associées |
> | :--- | :--- | :--- |
> | **CSharp_Voyage / Voyage** | Tableaux 1D/2D, `Random`, `for`, `while` avec drapeau | [[01 - C♯ - Bases\|Bases]], [[04 - C♯ - Boucles\|Boucles]], [[05 - C♯ - Tableaux\|Tableaux]] |
> | **Objet / DevoirC#** | Classes, surcharges de constructeurs, encapsulation | [[02 - C♯ - Console\|Console]], [[08 - C♯ - Classes\|Classes]] |
> | **ChoixDuParcours** | Composition `ELEVE` → `MATIERE`, `if/else if`, DLL | [[03 - C♯ - Conditions\|Conditions]], [[08 - C♯ - Classes\|Classes]], [[11 - C♯ - DLL\|DLL]] |
> | **Restaurant2** | Surcharge de méthodes, héritage `ClientFidele : Client`, `base` | [[08 - C♯ - Classes\|Classes]], [[09 - C♯ - Héritage\|Héritage]] |
> | **MereFille** | Héritage, `: base(...)`, `new`, `is`, downcast, `List<Mere>` | [[09 - C♯ - Héritage\|Héritage]] |
> | **BTS-BLANC** | Composition 4 classes (`Atelier`, `Vehicule`, `Entretien`, `EntretienType`), héritage `VehiculeSousGarantie`, `DateTime` | [[04 - C♯ - Boucles\|Boucles]], [[08 - C♯ - Classes\|Classes]], [[09 - C♯ - Héritage\|Héritage]], [[14 - C♯ - Dates\|Dates]] |
> | **ParticipantFormation** | Association bidirectionnelle `Formation` ↔ `Session` ↔ `Participant`, LINQ `OrderByDescending`, `$"..."` | [[02 - C♯ - Console\|Console]], [[07 - C♯ - LINQ\|LINQ]], [[08 - C♯ - Classes\|Classes]] |
> | **MiniExcursion** | `List<Etape>`, `TimeSpan`, piège de `Contains` sans `Equals` | [[06 - C♯ - Listes\|Listes]], [[14 - C♯ - Dates\|Dates]] |
> | **DataBase (ConsLecture)** | ADO.NET Console, `Integrated Security=SSPI`, `SqlDataReader` | [[13 - C♯ - ADO.NET\|ADO.NET]], [[15 - C♯ - Exceptions\|Exceptions]] |
> | **CreditCeleste / CreditCeleste2partie** | WinForms multi-fenêtres, `Globales`, ADO.NET SQL Auth, LINQ `OfType<RadioButton>`, **DLL VB.NET `CalculVb.dll`** | [[07 - C♯ - LINQ\|LINQ]], [[11 - C♯ - DLL\|DLL]], [[12 - C♯ - WinForms\|WinForms]], [[13 - C♯ - ADO.NET\|ADO.NET]] |
