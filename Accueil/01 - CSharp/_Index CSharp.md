---
langage: C#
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
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[_Index CSharp|C#]] [[_Index VB.NET|VB.NET]] [[_Index C++|C++]] [[_Index Python|Python]] [[_Index PHP|PHP]] [[_Index JavaScript|JavaScript]] [[_Index HTML & CSS|HTML & CSS]] [[_Index SQL|SQL]] [[_Index Rust|Rust]] [[_Index TypeScript|TypeScript]] [[_Index Go|Go]] [[_Index JSON|JSON]] [[_Index YAML|YAML]] [[_Index XML|XML]] [[_Index Diagrammes|Diagrammes]] [[_Index Linux|Linux]]

# 🔷 Index — C# (.NET Framework 4.7.2)

> [!info] Pourquoi du comment
> **C#** (prononcé *C Sharp*) est le langage phare de l'écosystème **.NET** de Microsoft. Fortement typé, orienté objet de bout en bout et compilé en code intermédiaire (**CIL / IL**) exécuté par le **CLR** (*Common Language Runtime*), il te permet de créer aussi bien des applications **Console**, des interfaces bureau **WinForms / WPF**, des bibliothèques réutilisables (**DLL**), que des API Web modernes (**ASP.NET Core**).

---

## 🗺️ Sommaire des fiches C#

### 1. Les fondamentaux du langage
- [[CSharp - Bases, Variables et Console]] — Types primitifs, conversions (`Parse`, `TryParse`, `Convert`), entrées/sorties Console, interpolation de chaînes, `Random`, `var` et `const`.
- [[CSharp - Conditions et Boucles]] — Structures conditionnelles (`if/else if/else`, `switch`, ternaire), boucles (`for`, `while`, `do...while`, `foreach`), drapeaux booléens, `break` et `continue`.
- [[CSharp - Tableaux, Listes et LINQ]] — Tableaux 1D/2D (`string[]`, `int[,]`), collections génériques (`List<T>`, `Dictionary<K,V>`, `HashSet<T>`) et requêtes **LINQ** (`OrderByDescending`, `OfType`, `Where`, `Select`).

### 2. Programmation Orientée Objet & Architecture
- [[CSharp - POO - Classes, Encapsulation et Composition]] — Classes, attributs, visibilité (`private`, `public`, `internal`), constructeurs et méthodes surchargés, propriétés, `static`, composition d'objets et Singleton.
- [[CSharp - Héritage, Polymorphisme et Interfaces]] — Héritage (`:`), `base`, masquage (`new`) vs polymorphisme dynamique (`virtual` / `override`), `is` / downcast, classes `abstract` et `interface`.
- [[CSharp - Bibliothèques DLL et Interopérabilité VB.NET]] — Solutions multi-projets, création et référencement de DLL (`Class Library`), espaces de noms (`namespace`) et appels croisés **C# ↔ VB.NET** via le CLR.

### 3. Applications graphiques, Données & Robustesse
- [[CSharp - WinForms et Événements]] — Architecture `Form`, contrôles (`TextBox`, `ComboBox`, `RadioButton`, `DataGridView`), événements (`_Load`, `_Click`, `_SelectedIndexChanged`), validation et navigation entre fenêtres.
- [[CSharp - Connexion Base de Données (ADO.NET)]] — Connexion à **SQL Server** (`SqlConnection`, `SqlCommand`, `SqlDataReader`), hydratation d'objets métier, bloc `using`, requêtes paramétrées anti-injection SQL et opérations CRUD.
- [[CSharp - Dates, Exceptions et Fichiers]] — Manipulation de `DateTime` et `TimeSpan`, gestion des erreurs (`try / catch / finally`, `throw`) et lecture/écriture de fichiers (`System.IO`, CSV, JSON).

---

## 📂 Cartographie de tes projets BTS en C#

> [!example] Dans tes projets BTS
> Voici la liste complète des projets C# que tu as réalisés en cours et en TP (tous ciblant **.NET Framework 4.7.2** dans `C:\BTS\TP\KREYDER\C#\` et `C:\BTS\AP-Devoir\`) :
>
> | Projet | Notions clés pratiquées | Fiches associées |
> | :--- | :--- | :--- |
> | **CSharp_Voyage / Voyage** | Tableaux 1D/2D, `Random`, `for`, `while` avec drapeau | [[CSharp - Bases, Variables et Console]], [[CSharp - Tableaux, Listes et LINQ]] |
> | **Objet / DevoirC#** | Classes, surcharges de constructeurs, encapsulation | [[CSharp - POO - Classes, Encapsulation et Composition]] |
> | **ChoixDuParcours** | Composition `ELEVE` → `MATIERE`, `if/else if`, DLL | [[CSharp - Conditions et Boucles]], [[CSharp - Bibliothèques DLL et Interopérabilité VB.NET]] |
> | **Restaurant2** | Surcharge de méthodes, héritage `ClientFidele : Client`, `base` | [[CSharp - POO - Classes, Encapsulation et Composition]], [[CSharp - Héritage, Polymorphisme et Interfaces]] |
> | **MereFille** | Héritage, `: base(...)`, `new`, `is`, downcast, `List<Mere>` | [[CSharp - Héritage, Polymorphisme et Interfaces]] |
> | **BTS-BLANC** | Composition 4 classes (`Atelier`, `Vehicule`, `Entretien`, `EntretienType`), héritage `VehiculeSousGarantie`, `DateTime` | [[CSharp - POO - Classes, Encapsulation et Composition]], [[CSharp - Dates, Exceptions et Fichiers]] |
> | **ParticipantFormation** | Association bidirectionnelle `Formation` ↔ `Session` ↔ `Participant`, LINQ `OrderByDescending`, `$"..."` | [[CSharp - Tableaux, Listes et LINQ]], [[CSharp - POO - Classes, Encapsulation et Composition]] |
> | **MiniExcursion** | `List<Etape>`, `TimeSpan`, piège de `Contains` sans `Equals` | [[CSharp - Tableaux, Listes et LINQ]], [[CSharp - Dates, Exceptions et Fichiers]] |
> | **DataBase (ConsLecture)** | ADO.NET Console, `Integrated Security=SSPI`, `SqlDataReader` | [[CSharp - Connexion Base de Données (ADO.NET)]] |
> | **CreditCeleste / CreditCeleste2partie** | WinForms multi-fenêtres, `Globales`, ADO.NET SQL Auth, LINQ `OfType<RadioButton>`, **DLL VB.NET `CalculVb.dll`** | [[CSharp - WinForms et Événements]], [[CSharp - Bibliothèques DLL et Interopérabilité VB.NET]], [[CSharp - Connexion Base de Données (ADO.NET)]] |

---

## 🔗 Liens connexes
- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[_Index VB.NET]] *(même plateforme .NET / CLR que C#)*
- [[_Index C++]] *(syntaxe parente issue de la famille C)*
- [[_Index SQL]] *(requêtes exécutées via ADO.NET)*
