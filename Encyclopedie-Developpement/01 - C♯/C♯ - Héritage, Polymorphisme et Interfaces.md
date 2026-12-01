---
langage: C#
aliases:
  - "C# - Héritage, Polymorphisme et Interfaces"
categorie: POO
niveau: Intermédiaire
tags:
  - csharp
  - heritage
  - polymorphisme
  - interfaces
  - abstract
  - virtual
  - override
projets_bts:
  - MereFille
  - Restaurant2
  - BTS-BLANC
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - POO - Classes, Encapsulation et Composition|← POO : Classes & Composition]] [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET|DLL & Interop VB.NET →]]

# C# — Héritage, Polymorphisme et Interfaces

> [!info] Pourquoi du comment
> - **Héritage** : modélise une relation *« est un »* (`VehiculeSousGarantie` est un `Vehicule`, `ClientFidele` est un `Client`) pour factoriser le code commun et spécialiser certains comportements.
> - **Polymorphisme** : permet de manipuler uniformément des objets de sous-classes différentes dans une même `List<ClasseMere>` tout en exécutant automatiquement le bon comportement à l'exécution.
> - **Interfaces** : définissent un **contrat de comportement** indépendant de la hiérarchie d'héritage.

---

## 1. Héritage simple (`:`) et mot-clé `base`

En C#, une classe ne peut hériter que d'**une seule** classe mère (héritage simple), mais peut implémenter **plusieurs interfaces**.

```csharp
public class Vehicule
{
    protected string numImma;    // protected : accessible aussi aux classes filles !
    protected int nbKmActuel;

    public Vehicule(string numImma, int nbKmActuel)
    {
        this.numImma = numImma;
        this.nbKmActuel = nbKmActuel;
    }

    public virtual string Decrire()
    {
        return $"Véhicule {numImma} ({nbKmActuel} km)";
    }
}

public class VehiculeSousGarantie : Vehicule
{
    private string nomGarantie;
    private DateTime dateFinGarantie;

    // ": base(...)" appelle explicitement le constructeur de la classe mère
    public VehiculeSousGarantie(string numImma, int nbKmActuel, string nomGarantie, DateTime dateFin)
        : base(numImma, nbKmActuel)
    {
        this.nomGarantie = nomGarantie;
        this.dateFinGarantie = dateFin;
    }

    // "override" redéfinit proprement la méthode virtuelle de la mère
    public override string Decrire()
    {
        return $"{base.Decrire()} — Garantie : {nomGarantie} jusqu'au {dateFinGarantie:dd/MM/yyyy}";
    }
}
```

- **`: base(...)`** : délègue l'initialisation des attributs hérités au constructeur parent (exécuté **avant** le corps du constructeur enfant).
- **`base.Methode()`** : appelle la version de la classe mère depuis la classe fille (comme `base.methodeUn()` dans `MereFille` ou `base.addition(reduction)` dans `Restaurant2`).
- **`protected`** : visibilité intermédiaire idéale pour l'héritage — invisible de l'extérieur, mais accessible directement dans toutes les classes filles.

---

## 2. Masquage (`new`) vs Polymorphisme dynamique (`virtual` / `override`)

C'est une **distinction fondamentale** en C# (et un classique d'examen BTS SIO SLAM) !

| Mécanisme | Mots-clés | Comportement sur `Mere obj = new Fille(); obj.Methode();` |
| :--- | :--- | :--- |
| **Masquage (hiding)** | `public new string methodeDeux()` (ou rien avec warning CS0108) | Appelle la méthode de **`Mere`** (dépend du type de la variable !) |
| **Polymorphisme dynamique** | `virtual` (mère) + `override` (fille) | Appelle la méthode de **`Fille`** (dépend du **type réel** de l'objet en mémoire !) |

```csharp
public class Mere
{
    public string MethodeMasquee() => "Mere (masquée)";
    public virtual string MethodePolymorphe() => "Mere (virtuelle)";
}

public class Fille : Mere
{
    public new string MethodeMasquee() => "Fille (masquée)";
    public override string MethodePolymorphe() => "Fille (redéfinie)";
}

// Démonstration :
Mere m = new Fille(); // Subsomption (upcast implicite)
Console.WriteLine(m.MethodeMasquee());    // Affiche : "Mere (masquée)" ⚠️
Console.WriteLine(m.MethodePolymorphe()); // Affiche : "Fille (redéfinie)" ✅
```

> [!tip] Bonne pratique
> Dans 99 % des cas en POO, tu veux du **polymorphisme dynamique** (`virtual` + `override`). Le mot-clé `new` sert uniquement à masquer volontairement une méthode non virtuelle d'une classe tierce qu'on ne peut pas modifier.

---

## 3. Subsomption, opérateur `is` et Downcast

Une collection `List<Mere>` peut stocker aussi bien des `Mere` que des `Fille` (c'est la **subsomption**). Si tu dois accéder à une méthode **spécifique** à `Fille` (absente de `Mere`), tu testes d'abord le type avec `is` :

```csharp
List<Mere> lesMeres = new List<Mere> { new Mere(), new Fille() };

foreach (Mere xMere in lesMeres)
{
    // Syntaxe classique (pratiquée dans MereFille)
    if (xMere is Fille)
    {
        Fille laFille = (Fille)xMere; // Downcast sécurisé par le "is"
        Console.WriteLine(laFille.methodeSpecifiqueFille());
    }

    // Syntaxe moderne (C# 7+ Pattern Matching : test + cast en une ligne !)
    if (xMere is Fille f)
    {
        Console.WriteLine(f.methodeSpecifiqueFille());
    }
}
```

---

## 4. Classes abstraites (`abstract`) et Interfaces (`interface`)

### Classe abstraite (`abstract`)
Une classe `abstract` **ne peut pas être instanciée** (`new Document()` est interdit). Elle factorise du code commun (attributs, méthodes concrètes) ET impose aux classes filles d'implémenter ses méthodes `abstract`.

```csharp
public abstract class Forme
{
    public string Couleur { get; set; }
    public abstract double CalculerAire(); // Pas de corps : obligatoire dans les filles !
}

public class Cercle : Forme
{
    public double Rayon { get; set; }
    public override double CalculerAire() => Math.PI * Rayon * Rayon;
}
```

### Interface (`interface`)
Une interface définit un **contrat pur** (uniquement des signatures de méthodes/propriétés, sans état). Par convention en C#, son nom commence toujours par **`I`** (`IComparable`, `IDisposable`, `IFacturable`).

```csharp
public interface IFacturable
{
    decimal CalculerMontantTTC();
    string GenererLibelleFacture();
}

// Une classe peut hériter d'une classe mère ET implémenter plusieurs interfaces
public class Entretien : IFacturable, IComparable<Entretien>
{
    public decimal PrixHT { get; set; }
    public DateTime DateEntretien { get; set; }

    public decimal CalculerMontantTTC() => PrixHT * 1.20m;
    public string GenererLibelleFacture() => $"Entretien du {DateEntretien:dd/MM/yyyy}";
    public int CompareTo(Entretien autre) => this.DateEntretien.CompareTo(autre.DateEntretien);
}
```

| Critère | Classe `abstract` | `interface` |
| :--- | :--- | :--- |
| Relation | **"est un"** (`Cercle` est une `Forme`) | **"sait faire / peut être"** (`Entretien` est `IFacturable`) |
| Héritage multiple | ❌ Une seule classe mère | ✅ Plusieurs interfaces simultanément |
| Champs / constructeurs | ✅ Oui | ❌ Non (contrat pur) |

---

## 5. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`MereFille`** (`C:\BTS\TP\****\C#\MereFille\`) :
>   - `Fille : Mere` avec constructeurs chaînés `: base()`, `: base(uneValeur)`, `: base(uneValeur, uneChaine)`.
>   - Redéfinition/masquage `public new string methodeDeux()` et surcharge `methodeDeux(string unString)`.
>   - Collection polymorphe `List<Mere> lesMeres`, ajout `lesMeres.Add(uneFille)`, test `if (xMere is Fille)` et downcast `(Fille)xMere`.
> - **`Restaurant2/Menu-Clien-Fidele`** : héritage `ClientFidele : Client` et réutilisation du calcul parent avec `base.addition(reduction)`.
> - **`BTS-BLANC/ClVehiculeSousGarantie/ClVehiculeSousGarantie/VehiculeSousGarantie.cs`** :
>
> ```csharp
> // Extrait réel de VehiculeSousGarantie.cs
> public class VehiculeSousGarantie : Vehicule
> {
>     private string nomGarantie;
>     private DateTime date;
>
>     public VehiculeSousGarantie(string numImma, int nbKmActuel) : base(numImma, nbKmActuel)
>     {
>     }
> }
> ```

---

## 6. Points de vigilance

> [!warning] Point de vigilance
> 1. **Downcast sans vérification** : écrire `(Fille)xMere` directement sur un objet qui est en réalité une `Mere` lève une `InvalidCastException` à l'exécution ! Utilise toujours `if (xMere is Fille f)` ou l'opérateur `as` (`Fille f = xMere as Fille; if (f != null) ...`).
> 2. **Ne pas confondre surcharge et redéfinition** :
>    - **Surcharge (*overload*)** = même nom, **paramètres différents** (possible dans la même classe ou entre mère et fille).
>    - **Redéfinition (*override*)** = même nom, **mêmes paramètres**, mot-clé `virtual` dans la mère et `override` dans la fille.
> 3. **Éviter les cascades de `if (x is ...)`** : si tu te retrouves à faire `if (v is VehiculeSousGarantie) ... else if (v is VehiculeUtilitaire) ...`, c'est le signe qu'il faut utiliser une méthode `virtual` / `override` !

---

## 🔗 Liens connexes
- [[00 - Index C♯|Index C♯]]
- [[00 - Accueil]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]]
- [[C++ - POO (Classes, Surcharge et Héritage)]]
- [[Python - POO en Python]]

> [!nav] Continuer la lecture
> [[C♯ - POO - Classes, Encapsulation et Composition|← POO : Classes & Composition]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET|DLL & Interop VB.NET →]]
