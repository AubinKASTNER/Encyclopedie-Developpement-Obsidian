---
langage: TypeScript
categorie: POO
niveau: Fondamental
tags:
  - typescript
  - interface
  - type
  - enum
  - as-const
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[02 - TS - Typage|← Typage]] [[04 - TS - Classes|Classes →]]

# 🔷 TS — Interfaces, Types et Énumérations (`as const`)

> [!info] Pourquoi du comment
> Dès qu'un projet dépasse quelques dizaines de lignes, manipuler des objets anonymes sans contrat devient source d'erreurs. TypeScript propose les **`interface`** et les alias **`type`** pour modéliser tes entités métier (utilisateurs, quiz, commandes) avec une rigueur équivalente à celle de C#.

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

## 3. `enum` vs objets `as const` : la bonne pratique moderne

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

> [!nav] Continuer la lecture
> [[02 - TS - Typage|← Typage]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[04 - TS - Classes|Classes →]]
