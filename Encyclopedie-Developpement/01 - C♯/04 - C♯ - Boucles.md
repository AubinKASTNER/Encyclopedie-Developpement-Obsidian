---
langage: C#
aliases:
  - "C# - Boucles"
categorie: Structures de contrôle
niveau: Fondamental
tags:
  - csharp
  - boucles
  - algorithmique
projets_bts:
  - BTS-BLANC
  - ParticipantFormation
  - CreditCeleste2partie
  - CSharp_Voyage
  - MiniExcursion
  - MereFille
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[03 - C♯ - Conditions|← Conditions]] [[05 - C♯ - Tableaux|Tableaux →]]

# C# — Boucles (`for`, `foreach`, `while`, `do...while`)

> [!info] Pourquoi du comment
> Les **boucles** évitent de dupliquer du code en répétant un traitement un nombre connu (`for`, `foreach`) ou inconnu (`while`, `do...while`) de fois.

---

## 1. Quand choisir quelle boucle ?

| Boucle | Condition testée | Nombre d'itérations | Quand l'utiliser |
| :--- | :--- | :--- | :--- |
| `for` | Avant | Connu à l'avance (ou besoin de l'indice `i`) | Parcourir un tableau avec indices, boucles imbriquées 2D |
| `foreach` | Avant | Tous les éléments d'une collection | Lecture simple d'une `List<T>`, d'un tableau, ou de `Controls` |
| `while` | Avant (0 à N tours) | Inconnu à l'avance | Recherche avec drapeau booléen, lecture `oReader.Read()` |
| `do ... while` | Après (**au moins 1 tour**) | Inconnu, mais exécuté ≥ 1 fois | **Menu console**, contrôle de saisie utilisateur |

---

## 2. Syntaxes essentielles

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
> - **`CSharp_Voyage`**, **`Restaurant2`**, **`MiniExcursion`** et **`MereFille`** : `for` imbriqués, `while` (`budgetVacancesPossibles`) et `foreach`.

---

## 4. Points de vigilance

> [!warning] Point de vigilance
> 1. **Modifier une collection pendant un `foreach`** : faire `lesEtapes.Remove(e)` à l'intérieur d'un `foreach (Etape e in lesEtapes)` provoque une `InvalidOperationException` (*La collection a été modifiée*). Utilise plutôt une boucle `for` à l'envers (`for (int i = list.Count - 1; i >= 0; i--)`) ou `list.RemoveAll(e => ...)`.
> 2. **Boucle `while` infinie** : vérifie toujours que la variable de condition (`i++`, `temps -= 60`, re-saisie) évolue bien dans toutes les branches. Dans `MiniExcursion.cs`, la méthode `donneDuréePrévuehhmm()` faisait `while (temps >= 60) { temps -= 60; }` sans compter les heures (`heures++`) — alors qu'une simple division entière `int h = temps / 60; int m = temps % 60;` suffit et s'exécute en $O(1)$ !

---

> [!nav] Continuer la lecture
> [[03 - C♯ - Conditions|← Conditions]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[05 - C♯ - Tableaux|Tableaux →]]
