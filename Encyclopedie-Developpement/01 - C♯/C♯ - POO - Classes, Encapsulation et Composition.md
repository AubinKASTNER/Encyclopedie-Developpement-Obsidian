---
langage: C#
aliases:
  - "C# - POO - Classes, Encapsulation et Composition"
categorie: POO
niveau: Intermédiaire
tags:
  - csharp
  - poo
  - encapsulation
  - composition
  - surcharge
  - static
  - singleton
projets_bts:
  - Objet
  - DevoirC#
  - ChoixDuParcours
  - Restaurant2
  - BTS-BLANC
  - ParticipantFormation
  - CreditCeleste
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - Tableaux, Listes et LINQ|← Tableaux, Listes & LINQ]] [[C♯ - Héritage, Polymorphisme et Interfaces|Héritage & Polymorphisme →]]

# C# — POO : Classes, Encapsulation et Composition

> [!info] Pourquoi du comment
> La **Programmation Orientée Objet (POO)** modélise un problème réel sous forme d'objets qui regroupent leurs **données** (attributs) et leurs **comportements** (méthodes). L'**encapsulation** protège l'état interne d'un objet pour garantir sa cohérence, tandis que la **composition** permet d'assembler des objets complexes (`Atelier` → `Vehicule` → `Entretien`) en reflétant fidèlement le diagramme de classes UML.

---

## 1. Anatomie d'une classe et modificateurs d'accès

| Modificateur | Visible depuis… | Usage typique |
| :--- | :--- | :--- |
| `private` | Uniquement l'intérieur de la classe | **Tous les attributs** (principe d'encapsulation) |
| `protected` | La classe et ses classes dérivées | Membres partagés avec les classes filles (voir héritage) |
| `internal` | Tout le projet (assembly / DLL), mais pas l'extérieur | Classes utilitaires internes (`Globales`) |
| `public` | Partout (y compris d'autres projets référençant la DLL) | Constructeurs, propriétés et méthodes de l'API publique |

### Attributs, `this`, `readonly` et Propriétés C#
En BTS, tu as d'abord écrit des accesseurs manuels façon Java (`getAdresseConcession()` / `setAdresseConcession(...)`), puis découvert les **propriétés C#** (`MonAdresseConcession`). En C# idiomatique, les propriétés remplacent les getters/setters manuels :

```csharp
public class Vehicule
{
    // Champ privé readonly : modifiable uniquement dans le constructeur
    private readonly string numImma;
    private int nbKmActuel;

    // 1. Propriété avec logique de validation (encapsulation forte !)
    public int NbKmActuel
    {
        get => nbKmActuel;
        set
        {
            if (value < nbKmActuel)
                throw new ArgumentException("Le kilométrage ne peut pas reculer !");
            nbKmActuel = value;
        }
    }

    // 2. Propriété en lecture seule (expression-bodied)
    public string NumImma => numImma;

    // 3. Propriété auto-implémentée (C# crée le champ privé caché automatiquement)
    public string Modele { get; set; }
    public DateTime DateMiseEnService { get; private set; } // Modifiable seulement dans la classe

    public Vehicule(string numImma, int nbKmActuel, string modele = "Inconnu")
    {
        this.numImma = numImma;
        this.nbKmActuel = nbKmActuel;
        this.Modele = modele;
        this.DateMiseEnService = DateTime.Now;
    }
}
```

---

## 2. Surcharge (*Overloading*) de constructeurs et de méthodes

La **surcharge** consiste à définir plusieurs constructeurs ou méthodes portant le **même nom**, mais avec des **signatures différentes** (nombre ou types de paramètres différents).

- **Surcharge de constructeurs** : permet d'instancier un objet avec plus ou moins d'informations (et d'éviter la duplication via `: this(...)`).
- **Surcharge de méthodes** : permet d'adapter un même traitement selon les paramètres fournis.

```csharp
public class Client
{
    private string identite;
    private string nom;
    private string prenom;

    // Chaînage de constructeurs avec : this(...) pour ne pas dupliquer le code
    public Client() : this("M.", "Inconnu", "Inconnu") { }

    public Client(string nom, string prenom) : this("M.", nom, prenom) { }

    public Client(string identite, string nom, string prenom)
    {
        this.identite = identite;
        this.nom = nom;
        this.prenom = prenom;
    }
}
```

---

## 3. Membres `static`, `enum`, `ToString()` et `Equals()`

### `static` (membre de classe vs membre d'instance)
Un membre `static` appartient à la **classe elle-même** et non à un objet particulier : il est partagé par toutes les instances et appelé via `NomClasse.Membre`.
- Exemple dans ton projet `CreditCeleste` : `Concession.maRegion = "Alsace"` et `internal static class Globales`.

### `enum` (type énuméré)
Bien plus sûr qu'un `string` libre (fini les fautes de frappe `"M."` vs `"Mr"` vs `"Monsieur"`) :

```csharp
public enum Civilite
{
    Monsieur,
    Madame,
    Autre
}
```

### Redéfinir `ToString()` et `Equals()`
Toute classe C# hérite implicitement de `System.Object`. Redéfinir `ToString()` facilite l'affichage (`Console.WriteLine(monObjet)` ou remplissage de `ComboBox` / `ListBox`), et redéfinir `Equals()` + `GetHashCode()` rend `List.Contains()` fonctionnel sur tes objets :

```csharp
public class Etape
{
    public int NumEtape { get; }
    public string Description { get; }

    public Etape(int numEtape, string description)
    {
        NumEtape = numEtape;
        Description = description;
    }

    public override string ToString() => $"Étape #{NumEtape} : {Description}";

    public override bool Equals(object obj) =>
        obj is Etape autre && this.NumEtape == autre.NumEtape;

    public override int GetHashCode() => NumEtape.GetHashCode();
}
```

---

## 4. Composition & Association entre classes

Un objet peut contenir un autre objet ou une `List<AutreClasse>`. C'est la traduction directe des multiplicités UML (`1`, `0..*`, `1..*`) :

- **`ELEVE` → `List<MATIERE>`** (`ChoixDuParcours`)
- **`Atelier` → `List<Vehicule>` et `List<EntretienType>`** ; **`Vehicule` → `List<Entretien>`** ; **`Entretien` → `EntretienType`** (`BTS-BLANC`)
- **`Formation` ↔ `Session` ↔ `Participant`** (`ParticipantFormation`)

---

## 5. Le design pattern Singleton (que tu as noté en TODO dans `frmAccueil.cs` !)

Dans `CreditCeleste2partie/CreditCeleste/CreditCeleste/frmAccueil.cs` ligne 26, tu avais écrit :
`// il faut créer un singleton pour que l'utilisateur ne puisse pas ouvrir plusieurs fenêtres d'introduction`

Voici comment implémenter un **Singleton** proprement en C# :

```csharp
public partial class frmIntroduction : Form
{
    // 1. Instance unique privée et statique
    private static frmIntroduction instance = null;

    // 2. Constructeur privé : interdit d'appeler "new frmIntroduction()" de l'extérieur
    private frmIntroduction()
    {
        InitializeComponent();
    }

    // 3. Point d'accès public unique
    public static frmIntroduction GetInstance()
    {
        if (instance == null || instance.IsDisposed)
        {
            instance = new frmIntroduction();
        }
        return instance;
    }
}

// Utilisation depuis frmAccueil :
frmIntroduction fen = frmIntroduction.GetInstance();
fen.Show();
fen.BringToFront();
```

---

## 6. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`CreditCeleste2partie/CreditCeleste/CreditCeleste/Concession.cs`** : mélange de champ `static`, collection `List<Vendeur>`, getters/setters classiques et propriété C# expression-bodied :
>
> ```csharp
> // Extrait réel de Concession.cs
> public class Concession
> {
>     private string monNomConcession;
>     private string monAdresseConcession;
>     private List<Vendeur> lesVendeurs = new List<Vendeur>();
>
>     public static string maRegion = "Alsace";
>
>     public Concession(string nomConcession, string adresseConcession)
>     {
>         this.monNomConcession = nomConcession;
>         this.monAdresseConcession = adresseConcession;
>     }
>
>     public void AjouterVendeur(Vendeur unVendeur) => lesVendeurs.Add(unVendeur);
>
>     // Propriété expression-bodied
>     public string MonAdresseConcession { get => monAdresseConcession; set => monAdresseConcession = value; }
> }
> ```
> - **Surcharges massives de constructeurs** : `Objet` (5 constructeurs), `Voiture` (8 constructeurs), `Client` (4 constructeurs), `ClasseMere` (5 constructeurs), `Menu`, `Entretien`.
> - **`Restaurant2`** (`Menu`, `Menu-client`) : surcharge de méthodes `setLesNoms(...)` et `addition()` vs `addition(double reduc)`.
> - **`BTS-BLANC`** : architecture complète à 4 classes liées (`Atelier` → `Vehicule` → `Entretien` → `EntretienType`).

---

## 7. Points de vigilance

> [!warning] Point de vigilance
> 1. **Encapsulation brisée dans `DevoirC#/ClDevoir/ClDevoir/ClDevoir.cs`** : les attributs y avaient été laissés en `public` au lieu de `private`. Un attribut `public` peut être corrompu de n'importe où (`devoir.note = -50;`). Passe **toujours** les champs en `private` et expose des méthodes ou des propriétés contrôlées.
> 2. **Ne jamais renvoyer une référence mutable sans réfléchir** : `GetVendeurs()` renvoie la `List<Vendeur>` interne. Si l'appelant fait `.Clear()` dessus, il vide la concession ! Pour protéger la collection, on peut renvoyer `IReadOnlyList<Vendeur>` (ou `lesVendeurs.AsReadOnly()`).
> 3. **Initialiser toutes les listes dans le constructeur** : déclare `private List<Vendeur> lesVendeurs = new List<Vendeur>();` ou initialise-la dans le constructeur pour éviter les `NullReferenceException`.

---

## 🔗 Liens connexes
- [[00 - Index C♯|Index C♯]]
- [[00 - Accueil]]
- [[C♯ - Héritage, Polymorphisme et Interfaces]]
- [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]]
- [[C++ - POO (Classes, Surcharge et Héritage)]]
- [[Python - POO en Python]]

> [!nav] Continuer la lecture
> [[C♯ - Tableaux, Listes et LINQ|← Tableaux, Listes & LINQ]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[C♯ - Héritage, Polymorphisme et Interfaces|Héritage & Polymorphisme →]]
