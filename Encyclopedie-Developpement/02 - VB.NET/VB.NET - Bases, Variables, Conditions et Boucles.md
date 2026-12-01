---
langage: VB.NET
categorie: Fondamentaux
niveau: Fondamental
tags:
  - vbnet
  - variables
  - conditions
  - boucles
  - collections
projets_bts:
  - Chronometre
  - DevoirVB
  - PIZZA_VB
  - DATABASE
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index VB.NET|Index VB.NET]] [[00 - Index par Catégorie|Catégories]] · [[VB.NET - Procédures, Fonctions et POO (DLL)|Fonctions & POO (DLL) →]]

# VB.NET — Bases, Variables, Conditions et Boucles

> [!info] Pourquoi du comment
> **VB.NET** privilégie la lisibilité avec des mots-clés explicites (`End If`, `Next`, `End Sub`) au lieu d'accolades `{}` et de points-virgules `;`. Il est **insensible à la casse** (`monNom` et `MonNom` désignent la même variable), et utilise `'` pour les commentaires.

---

## 1. Directives de sécurité : `Option Explicit` et `Option Strict`

Place **toujours** ces deux lignes tout en haut de tes fichiers `.vb` (ou active-les dans les propriétés du projet) :

```vbnet
Option Explicit On  ' Interdit d'utiliser une variable sans l'avoir déclarée avec Dim
Option Strict On    ' Interdit les conversions implicites risquées (ex: String -> Double automatique)
```

- Tu as utilisé `Option Explicit On` dans **`Chronometre/Form1.vb`**.
- Ajouter **`Option Strict On`** évite des bugs silencieux (par exemple `"10" + 5` ou assigner un `Long` directement dans `lblTpsEcoule.Text` sans `.ToString()`).

---

## 2. Structure Console, Variables et Conversions

### Programme Console (`Module` + `Sub Main()`)
```vbnet
Module Module1
    Sub Main()
        Dim nom As String = "Aubin"
        Dim age As Integer = 19
        Dim note As Double = 16.5
        Dim actif As Boolean = True
        Const TAUX_TVA As Double = 0.2

        Console.WriteLine("Bonjour " & nom & " !" & vbCrLf & "Note : " & note.ToString("F2"))
        ' Interpolation moderne (VB 14+) :
        Console.WriteLine($"Élève : {nom} ({age} ans)")
        Console.ReadKey()
    End Sub
End Module
```

### Opérateurs spécifiques à VB.NET
| Opération | VB.NET | Équivalent C# |
| :--- | :--- | :--- |
| Puissance | `a ^ b` (`(1 + tauxMensuel) ^ duree`) | `Math.Pow(a, b)` |
| Division entière | `a \ b` (`5 \ 2 = 2`) | `a / b` (sur deux `int`) |
| Modulo | `a Mod b` | `a % b` |
| Concaténation de chaînes | **`&`** (recommandé !) | `+` |
| Égalité / Différence | `=` / `<>` | `==` / `!=` |
| Comparaison d'objets (`null`) | `Is Nothing` / `IsNot Nothing` | `== null` / `!= null` |
| ET / OU court-circuit | **`AndAlso`** / **`OrElse`** | `&&` / `||` |
| Saut de ligne | `vbCrLf` ou `Environment.NewLine` | `Environment.NewLine` |

### Conversions et piège de `Val()`
- `Convert.ToDouble(...)`, `CInt(...)`, `CStr(...)`, `CDbl(...)` : convertissent une valeur (lèvent une exception si le texte n'est pas numérique).
- `Val("12.5abc")` → renvoie `12.5` (ignore le texte après), mais **ne reconnaît pas la virgule française** (`Val("12,5")` renvoie `12` !).
- **✅ Bonne pratique** : `Double.TryParse(saisie, valeur)` et `Integer.TryParse(saisie, entier)`.

---

## 3. Conditions (`If`, `Select Case`, opérateur `If()`)

### `If ... Then ... ElseIf ... Else ... End If`
```vbnet
If note >= 16 Then
    Console.WriteLine("Très Bien")
ElseIf note >= 10 Then
    Console.WriteLine("Admis")
Else
    Console.WriteLine("Ajourné")
End If
```

### `Select Case` (équivalent de `switch`, mais encore plus puissant !)
En VB.NET, `Select Case` supporte les **intervalles** (`To`) et les **comparaisons** (`Is >=`) sans `break` nécessaire :

```vbnet
Select Case note
    Case Is >= 16
        Console.WriteLine("Très Bien")
    Case 12 To 15.99
        Console.WriteLine("Bien / Assez Bien")
    Case 10 To 11.99
        Console.WriteLine("Admis")
    Case Else
        Console.WriteLine("Ajourné")
End Select
```

### Opérateur ternaire `If(condition, siVrai, siFaux)`
```vbnet
Dim statut As String = If(compte <= 4, "Valide", "Trop d'ingrédients")
```

---

## 4. Boucles, `List(Of T)` et `Try ... Catch ... Finally`

### Les 4 boucles VB.NET
```vbnet
' 1. For ... To ... Next (avec Step optionnel)
For i As Integer = 1 To 100 Step 1
    ' ...
Next

' 2. For Each ... In ... Next (parcours de collection)
For Each ctrl As Control In gpbIngredients.Controls
    Dim cb As CheckBox = TryCast(ctrl, CheckBox) ' Renvoie Nothing si le cast échoue (pas d'exception)
    If cb IsNot Nothing AndAlso cb.Checked Then
        compte += 1
    End If
Next

' 3. While ... End While
Dim essai As Integer = 0
While essai < 5
    essai += 1
End While

' 4. Do ... Loop While / Until (exécutée au moins 1 fois)
Dim saisie As String
Do
    Console.Write("Tapez O ou N : ")
    saisie = Console.ReadLine().ToUpper()
Loop Until saisie = "O" OrElse saisie = "N"
```

### Collections génériques : `List(Of T)`
```vbnet
Dim noms As New List(Of String) From {"Dupont", "Curie", "Einstein"}
noms.Add("Kastner")
Console.WriteLine($"Nombre d'éléments : {noms.Count}")
```

### Gestion des erreurs (`Try ... Catch ... Finally`)
```vbnet
Try
    Dim resultat As Double = Double.Parse(saisie)
Catch ex As FormatException
    Console.WriteLine("Saisie numérique invalide.")
Catch ex As Exception
    Console.WriteLine("Erreur : " & ex.Message)
Finally
    Console.WriteLine("Nettoyage terminé.")
End Try
```

---

## 5. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`PIZZA_VB/PIZZA_VB/Form1.vb`** : parcours `For Each`, conversion sécurisée `TryCast(ctrl, CheckBox)`, test `IsNot Nothing` avec court-circuit `AndAlso` :
>
> ```vbnet
> ' Extrait réel de PIZZA_VB/Form1.vb
> For Each ctrl As Control In gpbIngredients.Controls
>     Dim cb As CheckBox = TryCast(ctrl, CheckBox)
>     If cb IsNot Nothing AndAlso cb.Checked Then
>         compte += 1
>     End If
> Next
> ```
> - **`CreditCeleste2partie/CalculVb/CalculVb/CalculVb.vb`** : puissance `^`, `Math.Ceiling`, `Math.Log`, `CInt`, et boucle `For i As Integer = 1 To 100` pour approximer le taux d'intérêt par **dichotomie** :
>
> ```vbnet
> ' Extrait réel de CalculVb.vb
> For i As Integer = 1 To 100
>     tauxMensuel = (tauxMin + tauxMax) / 2
>     mensualiteCalculee = montant * (tauxMensuel * (1 + tauxMensuel) ^ duree) / ((1 + tauxMensuel) ^ duree - 1)
>     If mensualiteCalculee > mensualite Then
>         tauxMax = tauxMensuel
>     Else
>         tauxMin = tauxMensuel
>     End If
> Next
> ```
> - **`DevoirVB/PPDevoir/Module1.vb`** : `Module`, `Sub Main()`, `Console.WriteLine/ReadLine/ReadKey`, `Convert.ToDouble`, `CStr`.
> - **`VB/DATABASE/vb/vb/Form1.vb`** : test `IsNot DBNull.Value` pour éviter les erreurs sur les champs SQL vides.

---

## 6. Points de vigilance

> [!warning] Point de vigilance
> 1. **`&` vs `+` pour concaténer des chaînes** : en VB.NET, utilise **toujours `&`** pour concaténer des chaînes. Avec `+`, si un opérande est un nombre et l'autre une chaîne numérique (`"10" + 5`), VB tente une **addition mathématique** (`15`) au lieu d'une concaténation (`"105"`), ou plante si la chaîne n'est pas un nombre !
> 2. **`And` vs `AndAlso`** : `And` évalue **toujours les deux côtés**, même si le premier est faux ! Dans `If cb IsNot Nothing And cb.Checked Then`, si `cb` vaut `Nothing`, `cb.Checked` est quand même évalué → `NullReferenceException` ! Utilise **toujours `AndAlso` et `OrElse`** pour les conditions booléennes (comme tu l'as très bien fait dans `PIZZA_VB` !).
> 3. **Caractère de continuation `_`** : en VB classique on terminait une ligne par `_` pour continuer sur la suivante (comme dans `PIZZA_VB`). Depuis VB 2010, ce n'est plus nécessaire après une virgule ou un opérateur.

---

## 🔗 Liens connexes
- [[00 - Index VB.NET|Index VB.NET]]
- [[00 - Accueil]]
- [[VB.NET - Procédures, Fonctions et POO (DLL)]]
- [[VB.NET - WinForms, Événements et Dates]]
- [[C♯ - Bases, Variables et Console]]
- [[C♯ - Conditions et Boucles]]

> [!nav] Continuer la lecture
> [[00 - Index VB.NET|Index VB.NET]] [[00 - Accueil|Accueil]] [[VB.NET - Procédures, Fonctions et POO (DLL)|Fonctions & POO (DLL) →]]
