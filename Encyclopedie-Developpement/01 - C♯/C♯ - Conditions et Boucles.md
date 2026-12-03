---
langage: C#
aliases:
  - "C# - Conditions et Boucles"
categorie: Structures de contrôle
niveau: Fondamental
tags:
  - csharp
  - conditions
  - boucles
  - algorithmique
  - switch
projets_bts:
  - ChoixDuParcours
  - BTS-BLANC
  - CreditCeleste2partie
  - CSharp_Voyage
  - Restaurant2
  - ParticipantFormation
  - MiniExcursion
  - MereFille
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - Bases, Variables et Console|← Bases & Console]] [[C♯ - Tableaux, Listes et LINQ|Tableaux, Listes & LINQ →]]

# C# — Conditions et Boucles

> [!info] Pourquoi du comment
> Les **structures de contrôle** donnent son intelligence à un programme : les **conditions** permettent de choisir un chemin d'exécution selon l'état des données, et les **boucles** évitent de dupliquer du code en répétant un traitement un nombre connu (`for`, `foreach`) ou inconnu (`while`, `do...while`) de fois.

---

## 1. Les structures conditionnelles

### `if / else if / else` et opérateurs logiques
En C#, les opérateurs booléens sont :
- `&&` (**ET logique** avec court-circuit : si la gauche est fausse, la droite n'est pas évaluée)
- `||` (**OU logique** avec court-circuit)
- `!` (**NON logique**)
- `==`, `!=`, `<`, `<=`, `>`, `>=` (comparaisons)

```csharp
if (moyenne >= 16)
{
    Console.WriteLine("Mention Très Bien");
}
else if (moyenne >= 12)
{
    Console.WriteLine("Mention Assez Bien / Bien");
}
else if (moyenne >= 10)
{
    Console.WriteLine("Admis");
}
else
{
    Console.WriteLine("Ajourné");
}
```

### L'opérateur ternaire `condition ? valeurSiVrai : valeurSiFaux`
Très utile pour affecter une variable sur une seule ligne quand l'alternative est simple :

```csharp
string statut = (nbInscrits >= nbPlaces) ? "Complet" : "Places disponibles";
```

> [!tip] Bonne pratique
> Si tu retournes directement un booléen, évite `return (a == b) ? true : false;` (qui est redondant — tu l'avais d'ailleurs commenté dans `MiniExcursion.cs` !). Écris simplement `return a == b;`.

### `switch / case / default`
Quand tu testes **une même variable** contre plusieurs valeurs exactes (`int`, `char`, `string`, `enum`), `switch` est beaucoup plus propre qu'une cascade de `else if`.

```csharp
Console.Write("Choix du menu (1-3) : ");
string choix = Console.ReadLine();

switch (choix)
{
    case "1":
        Console.WriteLine("Afficher les véhicules");
        break; // Obligatoire en C# !
    case "2":
    case "3": // Plusieurs cas regroupés
        Console.WriteLine("Gérer les entretiens");
        break;
    default:  // Cas par défaut si aucune correspondance
        Console.WriteLine("Choix invalide.");
        break;
}
```

---

## 2. Les boucles

### Quand choisir quelle boucle ?

| Boucle | Condition testée | Nombre d'itérations | Quand l'utiliser |
| :--- | :--- | :--- | :--- |
| `for` | Avant | Connu à l'avance (ou besoin de l'indice `i`) | Parcourir un tableau avec indices, boucles imbriquées 2D |
| `foreach` | Avant | Tous les éléments d'une collection | Lecture simple d'une `List<T>`, d'un tableau, ou de `Controls` |
| `while` | Avant (0 à N tours) | Inconnu à l'avance | Recherche avec drapeau booléen, lecture `oReader.Read()` |
| `do ... while` | Après (**au moins 1 tour**) | Inconnu, mais exécuté ≥ 1 fois | **Menu console**, contrôle de saisie utilisateur |

### `for` (simple et imbriquée)
```csharp
// Exemple : parcours d'une grille 2D (agences x destinations)
for (int i = 0; i < nbAgences; i++)
{
    for (int j = 0; j < nbDestinations; j++)
    {
        Console.Write($"{tarifs[i, j],6} € ");
    }
    Console.WriteLine();
}
```

### `while` avec drapeau booléen (recherche optimisée)
C'est un grand classique du BTS SIO SLAM : s'arrêter dès qu'un élément est trouvé sans parcourir le reste de la collection !

```csharp
int i = 0;
bool trouve = false;

while (i < lesTypesExistants.Count && !trouve)
{
    if (condition)
    {
        trouve = true;
    }
    else
    {
        i++;
    }
}
```

### `do ... while` (complément indispensable)
Absente de tes TP C#, mais essentielle pour redemander une saisie tant qu'elle est invalide :

```csharp
int choix;
do
{
    Console.Write("Saisissez un nombre entre 1 et 10 : ");
}
while (!int.TryParse(Console.ReadLine(), out choix) || choix < 1 || choix > 10);
```

### `foreach`, `break` et `continue`
- **`break`** : sort **immédiatement** de la boucle en cours.
- **`continue`** : saute la fin de l'itération actuelle et passe directement à la suivante.

```csharp
foreach (int note in notes)
{
    if (note < 0)
        continue; // Ignore les notes invalides

    if (note == 20)
    {
        Console.WriteLine("Note parfaite trouvée !");
        break; // Stoppe la recherche
    }
}
```

---

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`BTS-BLANC/ClAtelier/ClAtelier/Atelier.cs`** : boucle `while` avec drapeau booléen `trouvé` pour vérifier si un véhicule nécessite un entretien :
>
> ```csharp
> // Extrait réel de BTS-BLANC/ClAtelier/ClAtelier/Atelier.cs
> int i = 0;
> bool trouvé = false;
>
> while (i < nbTypes && !trouvé)
> {
>     EntretienType unType = lesTypesExistants[i];
>     if (nbKmParcouru >= unType.getNbKm() - unType.getNbKmToléré() &&
>         nbKmParcouru <= unType.getNbKm() + unType.getNbKmToléré())
>     {
>         trouvé = true;
>     }
>     else
>     {
>         i++;
>     }
> }
> return trouvé;
> ```
> - **`ParticipantFormation/ClasseFormation/ClasseFormation/Class1.cs`** : combinaison de `foreach` + `while` dans `AffecteParticipant()` pour trouver la première session non pleine d'un participant :
>
> ```csharp
> // Extrait réel de ParticipantFormation
> while (sessionRetenue.EstPleine() && numChoix < unInscrit.getNbChoix())
> {
>     numChoix++;
>     sessionRetenue = unInscrit.GetChoixSession(numChoix);
> }
> ```
> - **`CreditCeleste2partie/CreditCeleste/CreditCeleste/frmVoiture.cs`** : boucle `foreach` + `break` pour retrouver le bouton radio coché dans un `GroupBox` :
>
> ```csharp
> // Extrait réel de frmVoiture.cs
> foreach (RadioButton xRadio in grpAgeVehicule.Controls.OfType<RadioButton>())
> {
>     if (xRadio.Checked)
>     {
>         age = xRadio.Text;
>         break;
>     }
> }
> ```
> - **`ChoixDuParcours/ELEVE`**, **`CSharp_Voyage`**, **`Restaurant2`**, **`MiniExcursion`** et **`MereFille`** : `if/else if/else`, `for` imbriqués, `while` (`budgetVacancesPossibles`) et `foreach`.

---

## 4. Points de vigilance

> [!warning] Point de vigilance
> 1. **Modifier une collection pendant un `foreach`** : faire `lesEtapes.Remove(e)` à l'intérieur d'un `foreach (Etape e in lesEtapes)` provoque une `InvalidOperationException` (*La collection a été modifiée*). Utilise plutôt une boucle `for` à l'envers (`for (int i = list.Count - 1; i >= 0; i--)`) ou `list.RemoveAll(e => ...)`.
> 2. **Boucle `while` infinie** : vérifie toujours que la variable de condition (`i++`, `temps -= 60`, re-saisie) évolue bien dans toutes les branches. Dans `MiniExcursion.cs`, la méthode `donneDuréePrévuehhmm()` faisait `while (temps >= 60) { temps -= 60; }` sans compter les heures (`heures++`) — alors qu'une simple division entière `int h = temps / 60; int m = temps % 60;` suffit et s'exécute en $O(1)$ !
> 3. **Piège du `if` non exclusif** : dans `CreditCeleste2partie/Crédit/Crédit/Credit.cs`, 4 `if` séparés testent quel champ est vide. Si deux champs sont vides à la fois, les deux `if` s'exécutent et le `double.Parse("")` plante. Utilise `if / else if` + validation préalable.

---

## 🔗 Liens connexes
- [[00 - Index C♯|Index C♯]]
- [[00 - Accueil]]
- [[C♯ - Bases, Variables et Console]]
- [[C♯ - Tableaux, Listes et LINQ]]
- [[VB.NET - Bases, Variables, Conditions et Boucles]]
- [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]]

> [!nav] Continuer la lecture
> [[C♯ - Bases, Variables et Console|← Bases & Console]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[C♯ - Tableaux, Listes et LINQ|Tableaux, Listes & LINQ →]]
