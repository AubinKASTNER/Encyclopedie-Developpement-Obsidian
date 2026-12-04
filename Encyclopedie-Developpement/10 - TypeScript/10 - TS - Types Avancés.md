---
langage: TypeScript
categorie: Architecture & Avancé
niveau: Avancé
tags:
  - typescript
  - discriminated-unions
  - conditional-types
  - mapped-types
  - template-literals
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[09 - TS - Prisma|← Prisma]] [[11 - TS - Tests|Tests →]]

# 🔷 TS — Types Avancés et Unions Discriminées

> [!info] Pourquoi du comment
> Au-delà du typage de variables et de classes, TypeScript dispose d'un véritable **langage de programmation au niveau des types**. Il permet de rendre des catégories entières de bugs littéralement impossibles à compiler.

> [!example] Passerelle avec tes acquis BTS
> Si tu découvres aussi [[00 - Index Rust|Index Rust]], les **unions discriminées** de TypeScript sont l'équivalent direct des `enum` algébriques de Rust (`Result`, `Option`).

---

## 1. Unions Discriminées et Exhaustivité `never` (le pattern phare de TS)

Au lieu d'avoir un objet plein de champs optionnels incohérents (`{ loading?: boolean; data?: T; error?: string }`), une **union discriminée** regroupe plusieurs états mutuellement exclusifs partageant un champ discriminant littéral (souvent `statut` ou `type`).

```typescript
type EtatRequete<T> =
  | { statut: "chargement" }
  | { statut: "succes"; donnees: T }
  | { statut: "erreur"; message: string; code: number };

// Fonction utilitaire de vérification d'exhaustivité
function affirmerExhaustif(valeurImpossible: never): never {
  throw new Error(`Cas non géré : ${JSON.stringify(valeurImpossible)}`);
}

function rendreInterface(etat: EtatRequete<string[]>): string {
  switch (etat.statut) {
    case "chargement":
      return "Chargement en cours...";
    case "succes":
      // TS garantit ici que etat.donnees existe et est string[]
      return `${etat.donnees.length} résultats trouvés.`;
    case "erreur":
      // TS garantit ici que etat.code et etat.message existent
      return `Erreur ${etat.code} : ${etat.message}`;
    default:
      // Si demain tu ajoutes un 4e état ("inactif") sans mettre à jour ce switch,
      // TypeScript refusera de compiler sur cette ligne !
      return affirmerExhaustif(etat);
  }
}
```

> [!tip] Bonne pratique
> Utilise les unions discriminées pour modéliser tes états d'interface, tes résultats métier (`Result<T, E>`) et tes événements. Grâce à `affirmerExhaustif(etat)`, le compilateur devient ton filet de sécurité à chaque évolution du projet.

---

## 2. Types Conditionnels, `infer`, Mapped Types et Template Literals

Ces 4 mécanismes sont les briques internes utilisées par TypeScript lui-même pour implémenter `Partial`, `ReturnType` ou les frameworks modernes.

### Types conditionnels (`T extends U ? A : B`) et `infer`

```typescript
// Type conditionnel simple
type EstTableau<T> = T extends readonly unknown[] ? true : false;

type Test1 = EstTableau<number[]>; // true
type Test2 = EstTableau<string>;   // false

// Extraction de type interne avec "infer"
type ElementTableau<T> = T extends readonly (infer Item)[] ? Item : T;

type TypeNote = ElementTableau<number[]>; // number
type TypeSimple = ElementTableau<boolean>; // boolean
```

### Mapped Types (`[K in keyof T]`)

Ils parcourent toutes les clés d'un type existant pour fabriquer un nouveau type transformé.

```typescript
// Recréer soi-même un type Nullable<T> où chaque propriété accepte null
type Nullable<T> = {
  [K in keyof T]: T[K] | null;
};

interface FiltresQuiz {
  categorie: string;
  difficulte: string;
  noteMin: number;
}

type FiltresOptionnels = Nullable<FiltresQuiz>;
// Équivalent à : { categorie: string | null; difficulte: string | null; noteMin: number | null }
```

### Template Literal Types

TypeScript permet même de composer des chaînes de caractères typées à la compilation !

```typescript
type NomEvenement = "click" | "submit" | "change";

// Génère automatiquement : "onClick" | "onSubmit" | "onChange"
type NomGestionnaire = `on${Capitalize<NomEvenement>}`;

type RouteApi = `/api/${"users" | "quizzes" | "scores"}`;
const endpoint: RouteApi = "/api/quizzes"; // ✅
// const mauvais: RouteApi = "/api/admin"; // ❌ Erreur !
```

---

> [!nav] Continuer la lecture
> [[09 - TS - Prisma|← Prisma]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[11 - TS - Tests|Tests →]]
