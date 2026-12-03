---
langage: TypeScript
categorie: POO
niveau: Fondamental
tags:
  - typescript
  - interface
  - type
  - classes
  - poo
  - enum
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[TS - Bases, Typage Statique, Conditions et Boucles|← Bases & Typage]] [[TS - Génériques, Type Narrowing et Types Utilitaires|Génériques & Narrowing →]]

# 🔷 TS - Interfaces, Types, Classes et POO

> [!info] Pourquoi du comment
> Dès qu'un projet dépasse quelques dizaines de lignes, manipuler des objets anonymes sans contrat devient source d'erreurs. TypeScript propose les **`interface`**, les alias **`type`** et les **`class`** pour modéliser tes entités métier (utilisateurs, quiz, commandes) avec une rigueur équivalente à celle de C#.

> [!example] Passerelle avec tes acquis BTS
> Tout ce que tu as pratiqué dans [[C♯ - POO - Classes, Encapsulation et Composition]] et [[C♯ - Héritage, Polymorphisme et Interfaces]] se transpose presque mot pour mot en TypeScript : `class`, `constructor`, `public`, `private`, `protected`, `readonly`, `extends`, `abstract` et `implements`.

---

## 1. Typage structurel : la grande différence avec C#

En **C#**, le typage est **nominal** : un objet n'est un `Utilisateur` que s'il a été instancié avec `new Utilisateur()`. En **TypeScript**, le typage est **structurel** (*duck typing* vérifié à la compilation) : si un objet possède toutes les propriétés attendues, il est compatible !

```typescript
interface Point2D {
  x: number;
  y: number;
}

function afficherPoint(p: Point2D): void {
  console.log(`(${p.x}, ${p.y})`);
}

// Aucun mot-clé "new" nécessaire : la structure correspond !
const origine = { x: 0, y: 0, etiquette: "Centre" };
afficherPoint(origine); // ✅ Valide car origine possède bien x: number et y: number
```

---

## 2. `interface` vs `type` : quand choisir l'un ou l'autre ?

Les deux permettent de décrire la forme d'un objet, avec quelques nuances clés.

| Critère | `interface` | `type` (alias de type) |
| :--- | :--- | :--- |
| Décrire la forme d'un objet / contrat de classe | ✅ Idéal (`implements`) | ✅ Possible |
| Unions (`"admin" \| "user"`), tuples, primitifs | ❌ Impossible | ✅ Indispensable |
| Héritage / combinaison | `extends` | Intersection `&` |
| Fusion de déclaration (*Declaration Merging*) | ✅ Oui (deux `interface` de même nom fusionnent) | ❌ Erreur de doublon |

### Propriétés optionnelles (`?`), `readonly` et signature d'index

```typescript
interface QuestionQuiz {
  readonly id: number;          // Non modifiable après création
  enonce: string;
  points: number;
  explication?: string;         // Propriété optionnelle (string | undefined)
}

interface QuestionQCM extends QuestionQuiz {
  choix: readonly string[];
  indexBonneReponse: number;
}

// Signature d'index : dictionnaire clé -> valeur
interface ScoresParMatiere {
  [matiere: string]: number;
}

const bulletin: ScoresParMatiere = {
  SLAM: 17.5,
  SQL: 16,
  Cyber: 15,
};
```

### Alias `type` et intersections (`&`)

```typescript
type Horodatage = {
  creeLe: Date;
  modifieLe: Date;
};

type UtilisateurBase = {
  readonly id: number;
  email: string;
  role: "admin" | "etudiant";
};

// Intersection (&) : combine toutes les propriétés des deux types
type UtilisateurPersiste = UtilisateurBase & Horodatage;
```

> [!tip] Bonne pratique
> Utilise **`interface`** pour les contrats d'objets extensibles et les classes (`implements`), et **`type`** pour tout le reste : unions, littéraux, tuples, fonctions et transformations de types.

---

## 3. Classes et POO complète (parallèle direct avec C#)

TypeScript reprend le modèle objet classique et ajoute un raccourci très apprécié : la **promotion de propriétés dans le constructeur** (*Parameter Properties*).

### Visibilité, `readonly` et champs privés natifs `#`

- `public` : accessible partout (par défaut en TypeScript, contrairement à `private` par défaut en C# !).
- `private` : accessible uniquement dans la classe (vérifié à la compilation par TS).
- `protected` : accessible dans la classe et ses sous-classes.
- `#champ` : champ privé **natif JavaScript** (vérifié aussi à l'exécution, impossible à lire même depuis du JS externe).

```typescript
class CompteUtilisateur {
  // Champ privé natif JS (inaccessible même après compilation en JS)
  #motDePasseHash: string;

  // Promotion de propriétés : déclare + assigne automatiquement id, email et role !
  constructor(
    public readonly id: number,
    public email: string,
    protected role: "admin" | "etudiant",
    motDePasseHash: string
  ) {
    this.#motDePasseHash = motDePasseHash;
  }

  // Getter / Setter (comme les propriétés get/set en C#)
  get domaineEmail(): string {
    return this.email.split("@")[1] ?? "";
  }

  public verifierMotDePasse(hashTest: string): boolean {
    return this.#motDePasseHash === hashTest;
  }

  public decrire(): string {
    return `[#${this.id}] ${this.email} (${this.role})`;
  }
}

const aubin = new CompteUtilisateur(1, "aubin@eduquiz.fr", "etudiant", "sha256_abc");
console.log(aubin.domaineEmail); // "eduquiz.fr"
// aubin.id = 2;                 // ❌ Erreur : propriété readonly
// aubin.#motDePasseHash;        // ❌ Erreur : champ privé
```

---

## 4. Héritage, Classes Abstraites et Implémentation d'Interfaces

Exactement comme dans [[C♯ - Héritage, Polymorphisme et Interfaces]], tu peux définir des contrats (`interface`), factoriser du code dans une `abstract class` et redéfinir des méthodes avec `override`.

```typescript
interface Notifiable {
  envoyerNotification(message: string): void;
}

abstract class Personne {
  constructor(
    public readonly id: number,
    public nom: string
  ) {}

  // Méthode concrète partagée par toutes les sous-classes
  public saluer(): string {
    return `Bonjour, je suis ${this.nom}.`;
  }

  // Méthode abstraite : chaque sous-classe DOIT l'implémenter
  public abstract obtenirRole(): string;
}

class Etudiant extends Personne implements Notifiable {
  constructor(
    id: number,
    nom: string,
    public readonly classe: string
  ) {
    super(id, nom); // Appel obligatoire au constructeur parent
  }

  public override obtenirRole(): string {
    return `Étudiant en ${this.classe}`;
  }

  public envoyerNotification(message: string): void {
    console.log(`[Notif -> ${this.nom}] ${message}`);
  }
}

const eleve = new Etudiant(10, "Aubin", "BTS SIO2 SLAM");
console.log(eleve.saluer());      // "Bonjour, je suis Aubin."
console.log(eleve.obtenirRole()); // "Étudiant en BTS SIO2 SLAM"
```

> [!warning] Point de vigilance
> Contrairement à C# où la visibilité par défaut d'un membre de classe est `private`, en TypeScript elle est **`public`**. Pense à écrire explicitement `private` ou `#` pour préserver ton encapsulation !

---

## 5. `enum` vs objets `as const` : la bonne pratique moderne

TypeScript possède le mot-clé `enum` (inspiré de C#), mais les `enum` génèrent du code JavaScript supplémentaire à l'exécution et présentent des subtilités (les enums numériques autorisent parfois des nombres arbitraires).

Aujourd'hui, l'écosystème TypeScript moderne privilégie très souvent les **unions littérales** ou un **objet `as const`**.

```typescript
// Approche classique : enum (proche de C#, mais génère un objet JS spécifique)
enum NiveauDifficulteEnum {
  Facile = "FACILE",
  Moyen = "MOYEN",
  Difficile = "DIFFICILE",
}

// ✅ Approche moderne recommandée : objet immuable "as const" + type dérivé
export const Difficulte = {
  Facile: "FACILE",
  Moyen: "MOYEN",
  Difficile: "DIFFICILE",
} as const;

// Extrait automatiquement le type : "FACILE" | "MOYEN" | "DIFFICILE"
export type Difficulte = (typeof Difficulte)[keyof typeof Difficulte];

function demarrerQuiz(niveau: Difficulte): void {
  console.log(`Lancement du quiz niveau : ${niveau}`);
}

// Fonctionne aussi bien avec la constante qu'avec la chaîne typée !
demarrerQuiz(Difficulte.Moyen);
demarrerQuiz("DIFFICILE");
// demarrerQuiz("EXTREME"); // ❌ Erreur à la compilation
```

> [!tip] Bonne pratique
> L'idiome `as const` est 100 % compatible avec le JavaScript natif (y compris l'exécution directe sans compilation comme Node 22+ `--experimental-strip-types`), offre une excellente autocomplétion et ne produit aucun code superflu.

---

## 🔗 Liens connexes

- [[00 - Index TypeScript|Index TypeScript]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[C♯ - Héritage, Polymorphisme et Interfaces]]
- [[TS - Génériques, Type Narrowing et Types Utilitaires]]

> [!nav] Continuer la lecture
> [[TS - Bases, Typage Statique, Conditions et Boucles|← Bases & Typage]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[TS - Génériques, Type Narrowing et Types Utilitaires|Génériques & Narrowing →]]
