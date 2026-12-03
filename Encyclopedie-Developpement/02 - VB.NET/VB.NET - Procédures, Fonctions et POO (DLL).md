---
langage: VB.NET
categorie: POO
niveau: Intermédiaire
tags:
  - vbnet
  - sub
  - function
  - poo
  - dll
  - interop
projets_bts:
  - DevoirVB
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index VB.NET|Index VB.NET]] [[00 - Index par Catégorie|Catégories]] · [[VB.NET - Bases, Variables, Conditions et Boucles|← Bases & Boucles]] [[VB.NET - WinForms, Événements et Dates|WinForms & Dates →]]

# VB.NET — Procédures, Fonctions et POO (DLL)

> [!info] Pourquoi du comment
> Contrairement au C# ou au C++ qui utilisent le type `void`, **VB.NET distingue explicitement** une **procédure (`Sub`)** qui exécute une action sans rien renvoyer, d'une **fonction (`Function ... As Type`)** qui retourne une valeur typée. En POO, VB.NET offre exactement les mêmes capacités que C# (classes, constructeurs, propriétés, héritage, interfaces, bibliothèques DLL) grâce au socle commun .NET.

---

## 1. `Sub` vs `Function`, `ByVal` vs `ByRef`, `Return`

### Procédure (`Sub`) et Fonction (`Function`)
```vbnet
' Procédure : ne retourne rien (équivalent de void en C#)
Public Sub AfficherMessage(ByVal texte As String)
    Console.WriteLine(texte)
End Sub

' Fonction : retourne une valeur (syntaxe moderne avec Return)
Public Function Moyenne(ByVal val1 As Double, ByVal val2 As Double) As Double
    Return (val1 + val2) / 2
End Function
```

### Retour historique VB6 vs `Return` moderne
- Dans **`DevoirVB/ClDevoir/ClDevoir.vb`**, tu as utilisé la syntaxe historique (héritée de VB6) qui affecte le nom de la fonction :
  ```vbnet
  Public Function moyenne(ByVal val1 As Double, ByVal val2 As Double) As Double
      moyenne = (val1 + val2) / 2 ' ⚠️ Continue d'exécuter le reste de la fonction jusqu'à End Function !
  End Function
  ```
- Dans **`CalculVb.vb`**, tu es passé à la syntaxe moderne **`Return ...`**, qui sort immédiatement de la fonction et est beaucoup plus claire.

### `ByVal` (par défaut) vs `ByRef`
- **`ByVal`** : transmet une **copie** de la valeur (la variable d'origine de l'appelant n'est pas modifiée). C'est le mode par défaut en VB.NET.
- **`ByRef`** : transmet la **référence** de la variable (équivalent de `ref` en C# ou `&` en C++) : toute modification à l'intérieur modifie la variable de l'appelant.

```vbnet
Public Sub Doubler(ByRef nombre As Integer)
    nombre *= 2
End Sub

Dim x As Integer = 10
Doubler(x) ' x vaut maintenant 20 !
```

---

## 2. Classes, `Me`, Constructeurs (`Sub New`) et Propriétés (`Property`)

En VB.NET, le mot-clé équivalent à `this` en C# est **`Me`**, et tous les constructeurs s'appellent **`Sub New`**.

```vbnet
Namespace Credit
    Public Class SimulationCredit
        ' Champs privés (encapsulation)
        Private _montant As Double
        Private _taux As Double

        ' Propriété auto-implémentée (complément moderne)
        Public Property Duree As Integer

        ' Propriété complète avec validation
        Public Property Montant As Double
            Get
                Return _montant
            End Get
            Set(value As Double)
                If value < 0 Then Throw New ArgumentException("Le montant doit être positif.")
                _montant = value
            End Set
        End Property

        ' Constructeur par défaut
        Public Sub New()
        End Sub

        ' Constructeur surchargé
        Public Sub New(montant As Double, taux As Double, duree As Integer)
            Me.Montant = montant
            Me._taux = taux
            Me.Duree = duree
        End Sub
    End Class
End Namespace
```

---

## 3. Héritage, Polymorphisme et Interfaces en VB.NET (complément indispensable)

Voici la correspondance exacte entre C# et VB.NET pour la POO avancée :

| Concept POO | C# | VB.NET |
| :--- | :--- | :--- |
| Héritage | `class Fille : Mere` | `Inherits Mere` |
| Constructeur parent | `: base(...)` | `MyBase.New(...)` (1ère ligne du `Sub New`) |
| Méthode virtuelle | `public virtual` | `Public Overridable` |
| Redéfinition | `public override` | `Public Overrides` |
| Classe abstraite | `public abstract class` | `Public MustInherit Class` |
| Méthode abstraite | `public abstract` | `Public MustOverride` |
| Interface | `interface I...` / `: I...` | `Interface I...` / `Implements I...` |

```vbnet
Public Interface ICalculable
    Function CalculerTotal() As Double
End Interface

Public Class Client
    Protected Nom As String
    Public Sub New(nom As String)
        Me.Nom = nom
    End Sub
    Public Overridable Function CalculerRemise() As Double
        Return 0
    End Function
End Class

Public Class ClientFidele
    Inherits Client
    Implements ICalculable

    Private _tauxRemise As Double

    Public Sub New(nom As String, tauxRemise As Double)
        MyBase.New(nom)
        Me._tauxRemise = tauxRemise
    End Sub

    Public Overrides Function CalculerRemise() As Double
        Return _tauxRemise
    End Function

    Public Function CalculerTotal() As Double Implements ICalculable.CalculerTotal
        Return 100 * (1 - _tauxRemise)
    End Function
End Class
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`DevoirVB`** (`C:\BTS\TP\****\Aubin-KASTNER\DevoirVB\`) : bibliothèque de classes `ClDevoir.vb` (champs `Private`, `Sub New()`, accesseurs `getNote`/`setNote`, `ByVal`, `message()`, `moyenne()`) consommée depuis `PPDevoir/Module1.vb` via `Dim D1 As New ClDevoir.ClDevoir`.
> - **`CreditCeleste2partie/CalculVb/CalculVb/CalculVb.vb`** : **DLL métier VB.NET** encapsulant les 4 formules financières d'un crédit amortissable (`calculMensualite`, `calculMontant`, `calculDuree` par logarithmes, et `calculTaux` par dichotomie sur 100 itérations), appelée directement depuis le projet WinForms **C#** `Crédit` !
>
> ```vbnet
> ' Extrait réel de CalculVb.vb
> Namespace Credit
>     Public Class CalculVB
>         Private montant As Double
>         Private taux As Double
>         Private duree As Double
>         Private mensualite As Double
>
>         Public Sub New(montant As Double, taux As Double, duree As Double, mensualite As Double)
>             Me.montant = montant
>             Me.taux = taux
>             Me.duree = duree
>             Me.mensualite = mensualite
>         End Sub
>
>         Public Function calculMensualite() As Double
>             Dim tauxMensuel As Double = taux / 100 / 12
>             If tauxMensuel = 0 Then Return montant / duree
>             Return montant * (tauxMensuel * (1 + tauxMensuel) ^ duree) / ((1 + tauxMensuel) ^ duree - 1)
>         End Function
>     End Class
> End Namespace
> ```

---

## 5. Points de vigilance

> [!warning] Point de vigilance
> 1. **Division par 0 et logarithme négatif dans `CalculVb.vb`** :
>    - Dans `calculDuree()`, si `mensualite <= montant * tauxMensuel`, l'argument de `Math.Log(1 - ...)` devient `<= 0` → renvoie `NaN` et `CInt(NaN)` lève une `OverflowException` ! Pense toujours à valider que la mensualité couvre au moins les intérêts mensuels.
>    - Dans `calculMensualite()`, si `duree = 0`, division par zéro (`Infinity` ou `NaN`).
> 2. **Root Namespace VB.NET vs C#** : dans un projet DLL VB.NET nommé `CalculVb`, déclarer `Namespace Credit` crée en réalité l'espace de noms complet **`CalculVb.Credit`** (vu depuis C# : `using CalculVb.Credit;`).
> 3. **Préférer `Return`** : évite l'affectation `NomFonction = valeur` (syntaxe VB6) car elle ne quitte pas la fonction immédiatement et peut provoquer des effets de bord si du code suit.

---

## 🔗 Liens connexes
- [[00 - Index VB.NET|Index VB.NET]]
- [[00 - Accueil]]
- [[VB.NET - Bases, Variables, Conditions et Boucles]]
- [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[C♯ - Héritage, Polymorphisme et Interfaces]]

> [!nav] Continuer la lecture
> [[VB.NET - Bases, Variables, Conditions et Boucles|← Bases & Boucles]] [[00 - Index VB.NET|Index VB.NET]] [[00 - Accueil|Accueil]] [[VB.NET - WinForms, Événements et Dates|WinForms & Dates →]]
