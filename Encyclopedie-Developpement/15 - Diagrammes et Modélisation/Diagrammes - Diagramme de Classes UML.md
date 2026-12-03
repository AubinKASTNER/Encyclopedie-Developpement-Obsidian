---
langage: Diagrammes & Modélisation
categorie: Modélisation UML
niveau: Intermédiaire
tags:
  - uml
  - diagramme-classes
  - poo
  - heritage
  - composition
  - agregation
  - interface
  - csharp
  - php
  - bts-sio
projets_bts:
  - BTS-BLANC Atelier
  - eduQuiz
  - Crédit Céleste
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[Diagrammes - Cas d'Utilisation (Use Case UML)|← Cas d'Utilisation]] [[Diagrammes - Séquence, Activité et États-Transitions|Séquence & États →]]

# Diagrammes — Diagramme de Classes UML

> [!info] Pourquoi du comment
> Le **diagramme de classes** est la pierre angulaire de la conception orientée objet. C'est une **vue statique** qui décrit la structure interne du code : les classes, leurs attributs, leurs méthodes et les relations qui les unissent. Bien conçu, il se traduit presque ligne pour ligne en **C#**, **PHP**, **Java**, **Python** ou **TypeScript**.

---

## 1. Anatomie d'une classe UML

Une classe est représentée par un rectangle divisé en **trois compartiments** :
1. **Nom de la classe** (en *PascalCase*, centré, en **gras** ; en *italique* si la classe est `abstract`, précédé de `<<interface>>` si c'est une interface).
2. **Attributs** : `<visibilité> <nom> : <type> [= valeurParDéfaut]`.
3. **Méthodes (opérations)** : `<visibilité> <nom>(<param> : <type>) : <typeRetour>`.

### Les symboles de visibilité et modificateurs

| Symbole / Style | Signification | Traduction C# / PHP |
| :--- | :--- | :--- |
| `+` | **Public** : accessible partout | `public` |
| `-` | **Private** : accessible uniquement dans la classe | `private` |
| `#` | **Protected** : accessible dans la classe et ses classes filles | `protected` |
| `~` | **Package / Internal** : accessible dans le même namespace / assembly | `internal` (C#) |
| <u>Souligné</u> | **Statique** : appartient à la classe, pas aux instances | `static` |
| *Italique* | **Abstrait** : non instanciable / doit être redéfini | `abstract` |

---

## 2. Toutes les relations UML et leur traduction en code

Maîtriser la différence entre **association**, **agrégation**, **composition**, **héritage**, **implémentation** et **dépendance** est essentiel en BTS SIO.

| Relation | Flèche UML | Sens et cycle de vie | Traduction en code (C# / PHP) |
| :--- | :--- | :--- | :--- |
| **Association** | `A ───> B` | A connaît et utilise B (lien structurel durable). | Attribut `private EntretienType leType;` |
| **Agrégation** | `A ◇─── B` | « A contient des B », mais **B peut exister sans A** (cycle de vie indépendant). | `List<Vehicule>` passée/ajoutée depuis l'extérieur. |
| **Composition** | `A ◆─── B` | « A est composé de B », **si A est détruit, B disparaît aussi** (cycle de vie lié). | A instancie lui-même `new Entretien(...)` dans sa propre méthode/constructeur. |
| **Héritage** | `Fille ──▷ Mère` | Relation **« est un »** (*is-a*) : spécialisation. | C# : `class VehiculeSousGarantie : Vehicule`<br/>PHP : `class Admin extends Utilisateur` |
| **Implémentation** | `Classe ╌╌▷ Interface` | La classe respecte le **contrat** défini par l'interface. | C# : `class A : IMonInterface`<br/>PHP : `class CsrfMiddleware implements MiddlewareInterface` |
| **Dépendance** | `A ╌╌> B` | Lien ponctuel (B est reçu en paramètre ou créé localement, sans être attribut). | `public bool nécessiteEntretien(Vehicule v)` |

### Multiplicités UML : lecture exacte

En UML, la multiplicité se place **du côté de la classe cible** (à l'opposé de Merise !).

| Multiplicité UML | Signification |
| :--- | :--- |
| `1` | Exactement 1 |
| `0..1` | Zéro ou 1 (optionnel / nullable) |
| `0..*` ou `*` | Zéro ou plusieurs (collection pouvant être vide) |
| `1..*` | Au moins 1 (collection non vide) |
| `2..5` | Entre 2 et 5 inclus |

> [!tip] Astuce pour distinguer Agrégation (`◇`) vs Composition (`◆`)
> Pose-toi la question de la destruction :
> - Si je supprime un `Atelier`, est-ce que les `Vehicule` des clients disparaissent de la planète ? **Non** → **Agrégation** (`Atelier ◇── Vehicule`).
> - Si je détruis un `Qcm`, est-ce que ses `Question` propres (ou un `Vehicule` et son carnet d'`Entretien`) ont encore un sens sans lui ? **Non** → **Composition** (`Vehicule ◆── Entretien`).

---

## 3. Étude de cas complète : ton projet C# BTS-BLANC (Atelier)

> [!example] Dans tes projets BTS
> Dans `TP/****/C#/BTS-BLANC/`, tu as codé 5 classes métier dans le namespace `BTSBLANC` : `Atelier.cs`, `Vehicule.cs`, `VehiculeSousGarantie.cs`, `Entretien.cs` et `EntretienType.cs`. Elles illustrent en un seul projet l'agrégation, la composition, l'association et l'héritage !

```mermaid
classDiagram
    class Atelier {
        -List~Vehicule~ lesVehicules
        -List~EntretienType~ lesTypesExistants
        +Atelier()
        +nécessiteEntretien(unVehicule : Vehicule) bool
        +véhiculesAEntretenir() List~Vehicule~
    }

    class Vehicule {
        -string numImma
        -int nbKmActuel
        -List~Entretien~ mesEntretiens
        +Vehicule(numImma : string, nbKmActuel : int)
        +getNbKmActuel() int
        +getUnEntretien(index : int) Entretien
        +getNbEntretiens() int
        +ajouteEntretien(uneDate : DateTime, unCommentaire : string, unType : EntretienType) void
    }

    class VehiculeSousGarantie {
        -string nomGarantie
        -DateTime date
        +VehiculeSousGarantie(numImma : string, nbKmActuel : int)
        +setGarantie(nomGarantie : string) void
        +afficheGarantie() void
        +setDate(date : DateTime) void
    }

    class Entretien {
        -DateTime dateEntretien
        -int nbKmCompteur
        -string commentaire
        -EntretienType leType
        +Entretien(uneDate : DateTime, unCommentaire : string, unNbKm : int, unType : EntretienType)
        +Entretien()
        +getNbKmCompteur() int
    }

    class EntretienType {
        -int code
        -int nbKm
        -int nbKmTolere
        +EntretienType(code : int, nbKm : int, nbKmTolere : int)
        +getNbKm() int
        +getNbKmTolere() int
    }

    Atelier "1" o-- "0..*" Vehicule : "gère"
    Atelier "1" o-- "0..*" EntretienType : "référence"
    Vehicule <|-- VehiculeSousGarantie
    Vehicule "1" *-- "0..*" Entretien : "possède"
    Entretien "0..*" --> "1" EntretienType : "correspond à"
```

### Traduction directe du diagramme vers ton code C#

Regarde comment chaque flèche du diagramme correspond exactement à tes classes C# :

1. **Composition (`Vehicule ◆── Entretien`)** — dans `Vehicule.cs`, la méthode `ajouteEntretien` crée directement l'instance `Entretien` qui ne vit que dans `mesEntretiens` :

```csharp
public class Vehicule
{
    private string numImma;
    private int nbKmActuel;
    private List<Entretien> mesEntretiens;

    public Vehicule(string numImma, int nbKmActuel)
    {
        this.numImma = numImma;
        this.nbKmActuel = nbKmActuel;
        this.mesEntretiens = new List<Entretien>();
    }

    public void ajouteEntretien(DateTime uneDate, string unCommentaire, EntretienType unType)
    {
        // Composition : Vehicule instancie lui-même son Entretien
        Entretien unEntretien = new Entretien(uneDate, unCommentaire, nbKmActuel, unType);
        mesEntretiens.Add(unEntretien);
    }
}
```

2. **Héritage (`VehiculeSousGarantie ──▷ Vehicule`)** — dans `VehiculeSousGarantie.cs`, le mot-clé `: Vehicule` et l'appel `: base(...)` traduisent directement la flèche de généralisation :

```csharp
public class VehiculeSousGarantie : Vehicule
{
    private string nomGarantie;
    private DateTime date;

    public VehiculeSousGarantie(string numImma, int nbKmActuel)
        : base(numImma, nbKmActuel)
    {
    }
}
```

3. **Association simple (`Entretien ──> EntretienType`)** — dans `Entretien.cs`, un attribut typé porte la référence vers le type d'entretien :

```csharp
public class Entretien
{
    private DateTime dateEntretien;
    private int nbKmCompteur;
    private string commentaire;
    private EntretienType leType; // Association navigable vers EntretienType
}
```

> [!warning] Point de vigilance — Bug réel repéré dans `Atelier.cs` (ligne 29)
> Dans ta méthode `nécessiteEntretien(Vehicule unVéhicule)`, tu as écrit :
> `int nbKmDernierEntretien = unVéhicule.getUnEntretien(nbEntretiens - 1).getNbKmCompteur();`
>
> **Piège** : la multiplicité UML entre `Vehicule` et `Entretien` est `0..*` ! Si un véhicule neuf possède `0` entretien, `nbEntretiens - 1` vaut `-1`, `getUnEntretien(-1)` retourne `null`, et `.getNbKmCompteur()` provoque une **`NullReferenceException`** !

Voici la version sécurisée qui respecte la multiplicité `0..*` :

```csharp
int nbEntretiens = unVéhicule.getNbEntretiens();
int nbKmDernierEntretien = 0;

if (nbEntretiens > 0)
{
    nbKmDernierEntretien = unVéhicule.getUnEntretien(nbEntretiens - 1).getNbKmCompteur();
}

int nbKmParcouru = unVéhicule.getNbKmActuel() - nbKmDernierEntretien;
```

---

## 4. Implémentation d'interfaces : exemple PHP d'eduQuiz

> [!example] Dans tes projets BTS
> Dans `eduQuiz/app/Middleware/`, l'architecture repose sur une interface commune `MiddlewareInterface` implémentée par `AuthMiddleware`, `AuthorizationMiddleware` et `CsrfMiddleware`. En UML, cela se modélise par une flèche pointillée à triangle creux (`<|..`).

```mermaid
classDiagram
    class MiddlewareInterface {
        <<interface>>
        +handle(request : array, next : callable) mixed
    }

    class AuthMiddleware {
        +handle(request : array, next : callable) mixed
    }

    class AuthorizationMiddleware {
        -array allowedRoles
        +__construct(allowedRoles : array)
        +handle(request : array, next : callable) mixed
    }

    class CsrfMiddleware {
        +handle(request : array, next : callable) mixed
    }

    MiddlewareInterface <|.. AuthMiddleware
    MiddlewareInterface <|.. AuthorizationMiddleware
    MiddlewareInterface <|.. CsrfMiddleware
```

Traduction PHP correspondante :

```php
<?php
interface MiddlewareInterface
{
    public function handle(array $request, callable $next): mixed;
}

class CsrfMiddleware implements MiddlewareInterface
{
    public function handle(array $request, callable $next): mixed
    {
        // Vérification du jeton CSRF avant de poursuivre
        return $next($request);
    }
}
```

---

## 5. Erreurs classiques en examen BTS SIO

1. **Dupliquer les attributs de liaison** : si tu traces une association `Entretien --> EntretienType` nommée `leType`, tu n'as pas besoin d'ajouter en plus un attribut `idEntretienType` (c'est une clé étrangère de MLD, pas de la POO !).
2. **Inverser le sens des multiplicités** : en UML, la multiplicité se lit en partant de la classe source vers la classe cible (contrairement à Merise). Par exemple : un `Vehicule` possède `0..*` `Entretien`, donc `0..*` se place côté `Entretien`.
3. **Mettre le losange du mauvais côté** : le losange (`◇` ou `◆`) est **toujours du côté du TOUT** (le contenant, ex. `Vehicule`), jamais du côté de la partie (`Entretien`).
4. **Confondre héritage et implémentation** : trait plein (`──▷`) pour `extends` / classe mère ; trait pointillé (`╌╌▷`) pour `implements` / interface.

---

## 🔗 Liens connexes

- [[00 - Index Diagrammes|Index Diagrammes]]
- [[Diagrammes - Cas d'Utilisation (Use Case UML)]]
- [[Diagrammes - Séquence, Activité et États-Transitions]]
- [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]] — Comparaison multiplicités UML vs cardinalités Merise
- [[00 - Index SQL|Index SQL]] — Index SQL & Bases de Données
- [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)]] — Passer des classes métier aux tables relationnelles
- [[SQL - DDL - Création de Tables, Types et Contraintes]] — Traduire les classes persistantes en tables SQL
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[C♯ - Héritage, Polymorphisme et Interfaces]]
- [[PHP - Architecture MVC et Routage]]
- [[00 - Accueil]]

> [!nav] Continuer la lecture
> [[Diagrammes - Cas d'Utilisation (Use Case UML)|← Cas d'Utilisation]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[Diagrammes - Séquence, Activité et États-Transitions|Séquence & États →]]
