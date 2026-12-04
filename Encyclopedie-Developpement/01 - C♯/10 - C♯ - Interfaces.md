---
langage: C#
aliases:
  - "C# - Interfaces"
categorie: POO
niveau: Intermédiaire
tags:
  - csharp
  - interfaces
  - abstract
  - poo
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[09 - C♯ - Héritage|← Héritage]] [[11 - C♯ - DLL|DLL →]]

# C# — Classes abstraites et Interfaces

> [!info] Pourquoi du comment
> Les **classes abstraites (`abstract`)** factorisent du code commun tout en imposant l'implémentation de certaines méthodes aux classes filles, tandis que les **interfaces (`interface`)** définissent un **contrat de comportement pur** indépendant de la hiérarchie d'héritage.

---

## 1. Classe abstraite (`abstract`)

Une classe `abstract` **ne peut pas être instanciée** (`new Forme()` est interdit). Elle factorise du code commun (attributs, méthodes concrètes) ET impose aux classes filles d'implémenter ses méthodes `abstract`.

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

---

## 2. Interface (`interface`)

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

---

## 3. Classe `abstract` vs `interface`

| Critère | Classe `abstract` | `interface` |
| :--- | :--- | :--- |
| Relation | **"est un"** (`Cercle` est une `Forme`) | **"sait faire / peut être"** (`Entretien` est `IFacturable`) |
| Héritage multiple | ❌ Une seule classe mère | ✅ Plusieurs interfaces simultanément |
| Champs / constructeurs | ✅ Oui | ❌ Non (contrat pur) |

---

> [!nav] Continuer la lecture
> [[09 - C♯ - Héritage|← Héritage]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[11 - C♯ - DLL|DLL →]]
