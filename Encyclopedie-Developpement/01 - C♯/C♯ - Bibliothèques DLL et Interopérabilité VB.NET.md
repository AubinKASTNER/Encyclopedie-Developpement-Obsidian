---
langage: C#
aliases:
  - "C# - Bibliothèques DLL et Interopérabilité VB.NET"
categorie: Architecture
niveau: Intermédiaire
tags:
  - csharp
  - vbnet
  - dll
  - interop
  - dotnet
  - namespace
  - architecture
projets_bts:
  - BTS-BLANC
  - ParticipantFormation
  - ChoixDuParcours
  - MereFille
  - Restaurant2
  - Voyage
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - Héritage, Polymorphisme et Interfaces|← Héritage & Polymorphisme]] [[C♯ - WinForms et Événements|WinForms & Événements →]]

# C# — Bibliothèques DLL et Interopérabilité VB.NET

> [!info] Pourquoi du comment
> Dans une application professionnelle, on ne met jamais tout le code dans un seul gros projet : on sépare les **classes métier** dans des **Bibliothèques de classes (DLL — *Dynamic Link Library*)** et l'interface utilisateur (Console, WinForms, Web) dans un projet exécutable (`.exe`).
>
> Comme **C#** et **VB.NET** compilent tous les deux vers le même langage intermédiaire (**CIL**) exécuté par le **CLR** de .NET, un projet C# peut appeler directement une DLL écrite en VB.NET (et inversement) sans aucune couche de traduction.

---

## 1. Architecture d'une solution multi-projets (.NET)

Une **solution Visual Studio** (`.sln`) regroupe plusieurs projets (`.csproj` en C#, `.vbproj` en VB.NET) :

```text
Solution CreditCeleste2partie.sln
├── CalculVb/          (Class Library VB.NET  → produit CalculVb.dll)
├── Client/            (Class Library C#      → produit Client.dll)
├── Crédit/            (WinForms C#           → produit Credit.exe, référence CalculVb.dll)
└── CreditCeleste/     (WinForms C#           → produit CreditCeleste.exe, référence Client.dll)
```

### Pourquoi découper en DLL ?
1. **Réutilisabilité** : la même DLL `CalculVb.dll` ou `ClVehicule.dll` peut être utilisée dans une app Console, WinForms, et un site ASP.NET.
2. **Séparation des responsabilités** : le métier (calcul de crédit, gestion d'atelier) est totalement indépendant de l'affichage (`Console.WriteLine` ou `MessageBox.Show`).
3. **Travail en équipe & multi-langages** : un développeur code un module financier en VB.NET, un autre code l'IHM en C#.

---

## 2. Créer et référencer une DLL en C#

### Côté Bibliothèque (`Class Library`)
Pour qu'une classe soit utilisable depuis un autre projet, elle doit **impérativement** être déclarée `public` (car par défaut en C#, une classe sans modificateur est `internal`, donc invisible hors de sa DLL !).

```csharp
namespace BTSBLANC
{
    public class Vehicule // ✅ public obligatoire pour être visible hors de ClVehicule.dll !
    {
        private string numImma;
        // ...
    }
}
```

### Côté Projet consommateur (`.csproj`)
Dans Visual Studio, tu ajoutes la référence via *Références → Ajouter une référence* :
- **Référence de projet (`<ProjectReference>`)** ✅ *(à privilégier dans une même solution)* : recompile automatiquement la DLL si tu la modifies.
- **Référence de fichier DLL (`<Reference><HintPath>`)** : pointe vers un fichier `.dll` déjà compilé :

```xml
<Reference Include="CalculVb">
  <HintPath>..\..\CalculVb\CalculVb\bin\Debug\CalculVb.dll</HintPath>
</Reference>
```

Ensuite, il suffit d'ajouter le `using` correspondant au `namespace` de la DLL (ou de partager le même `namespace`, comme tu l'as fait dans `BTS-BLANC` avec `namespace BTSBLANC` ou `MereFille` avec `namespace PPMereFille`).

---

## 3. Interopérabilité C# ↔ VB.NET : comment ça marche ?

```text
Code C# (.cs)   ──[csc.exe]──►  CIL (Common Intermediate Language)  ──┐
                                                                      ├──► CLR (.NET Framework 4.7.2) ──► Code machine
Code VB (.vb)   ──[vbc.exe]──►  CIL (Common Intermediate Language)  ──┘
```

Grâce au **CTS** (*Common Type System*) de .NET, les types correspondent exactement entre les deux langages :

| Type C# | Type VB.NET | Type .NET (CTS) |
| :--- | :--- | :--- |
| `int` | `Integer` | `System.Int32` |
| `double` | `Double` | `System.Double` |
| `decimal` | `Decimal` | `System.Decimal` |
| `string` | `String` | `System.String` |
| `bool` | `Boolean` | `System.Boolean` |
| `void` (méthode) | `Sub` | `System.Void` |

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **Solutions multi-projets C#** : `BTS-BLANC` (5 DLL + 1 Console), `ParticipantFormation` (3 DLL + 1 Console), `ChoixDuParcours`, `MereFille`, `Restaurant2`, `Voyage`.
> - **Interopérabilité C# ↔ VB.NET dans `CreditCeleste2partie`** :
>   1. **DLL VB.NET** (`C:\BTS\TP\****\C#\CreditCeleste2partie\CalculVb\CalculVb\CalculVb.vb`) :
>      ```vbnet
>      Namespace Credit
>          Public Class CalculVB
>              Public Sub New(montant As Double, taux As Double, duree As Double, mensualite As Double)
>                  Me.montant = montant
>                  Me.taux = taux
>                  Me.duree = duree
>                  Me.mensualite = mensualite
>              End Sub
>              Public Function calculMensualite() As Double
>                  ' ...
>              End Function
>          End Class
>      End Namespace
>      ```
>   2. **Appel depuis WinForms C#** (`C:\BTS\TP\****\C#\CreditCeleste2partie\Crédit\Crédit\Credit.cs`) :
>      ```csharp
>      using CalculVb.Credit; // Namespace racine de l'assembly VB ("CalculVb") + Namespace "Credit"
>
>      // Instanciation de la classe VB.NET directement en C# !
>      CalculVB calcul = new CalculVB(montant, taux, duree, mensualite);
>      double resultat = calcul.calculMensualite();
>      ```
>      *Note intéressante* : en VB.NET, le *Root Namespace* du projet (`CalculVb`) est automatiquement préfixé au `Namespace Credit` déclaré dans le fichier, d'où le `using CalculVb.Credit;` en C# !

---

## 5. Points de vigilance

> [!warning] Point de vigilance — Bug réel repéré dans `CreditCeleste2partie/Crédit/Crédit/Credit.cs` !
> Compare attentivement l'ordre des paramètres dans le constructeur VB.NET (`CalculVb.vb`, ligne 12) et son appel depuis C# (`Credit.cs`, lignes 30-45) :
>
> ```vbnet
> ' Dans CalculVb.vb : (montant, taux, duree, mensualite)
> Public Sub New(montant As Double, taux As Double, duree As Double, mensualite As Double)
> ```
> ```csharp
> // ❌ Dans Credit.cs : duree et taux ont été INVERSÉS !
> CalculVB calcul = new CalculVB(
>     double.Parse(txtMontant.Text),
>     double.Parse(txtDuree.Text),   // ⚠️ Passé dans "taux" !
>     double.Parse(txtTaux.Text),    // ⚠️ Passé dans "duree" !
>     0
> );
> ```
>
> **Comment éviter ce piège à 100 % en C# ?** Utilise les **arguments nommés** (*named arguments*) :
> ```csharp
> // ✅ Impossible d'inverser l'ordre des paramètres !
> CalculVB calcul = new CalculVB(
>     montant: montant,
>     taux: taux,
>     duree: duree,
>     mensualite: 0
> );
> ```
>
> **Autres pièges classiques des DLL** :
> - **Oublier `public`** sur une classe de bibliothèque → erreur de compilation *« inaccessible en raison de son niveau de protection »*.
> - **Dépendance circulaire** : le projet A référence B qui référence A → interdit par le compilateur. Il faut extraire les types communs dans une troisième DLL (ex. `Commun.dll`).
> - **Sensibilité à la casse** : VB.NET est insensible à la casse (`calculTaux` = `CalculTaux`), mais C# y est sensible ! Respecte donc la casse exacte de la déclaration VB lors de l'appel en C#.

---

## 🔗 Liens connexes
- [[00 - Index C♯|Index C♯]]
- [[00 - Accueil]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[C♯ - WinForms et Événements]]
- [[VB.NET - Procédures, Fonctions et POO (DLL)]]
- [[00 - Index VB.NET|Index VB.NET]]

> [!nav] Continuer la lecture
> [[C♯ - Héritage, Polymorphisme et Interfaces|← Héritage & Polymorphisme]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[C♯ - WinForms et Événements|WinForms & Événements →]]
