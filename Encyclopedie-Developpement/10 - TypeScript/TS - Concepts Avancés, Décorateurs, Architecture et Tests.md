---
langage: TypeScript
categorie: Architecture & Avancé
niveau: Avancé
tags:
  - typescript
  - discriminated-unions
  - mapped-types
  - decorateurs
  - vitest
  - architecture
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[TS - Connexion Base de Données (Prisma et PostgreSQL)|← BDD (Prisma & PG)]] [[00 - Index TypeScript|Index TypeScript →]]

# 🔷 TS - Concepts Avancés, Décorateurs, Architecture et Tests

> [!info] Pourquoi du comment
> Au-delà du typage de variables et de classes, TypeScript dispose d'un véritable **langage de programmation au niveau des types**. Combiné à une architecture modulaire propre et à des tests unitaires automatisés (**Vitest**), il permet de rendre des catégories entières de bugs littéralement impossibles à compiler.

> [!example] Passerelle avec tes acquis BTS
> Si tu découvres aussi [[00 - Index Rust|Index Rust]], les **unions discriminées** de TypeScript sont l'équivalent direct des `enum` algébriques de Rust (`Result`, `Option`). Quant aux **décorateurs**, ils jouent un rôle très proche des attributs `[Authorize]` ou `[HttpGet]` de [[00 - Index C♯|C#]].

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

## 3. Modules ES (`import type`) et fichiers de déclaration `.d.ts`

### Importer uniquement des types (`import type`)

Lors de la compilation vers JavaScript, les types disparaissent. Écrire `import type` clarifie l'intention, évite les imports circulaires inutiles et accélère les bundlers (Vite, esbuild).

```typescript
// Import purement statique : complètement supprimé du JS final
import type { Quiz, Difficulte } from "./models/quiz.js";

// Import mélangé (valeur + type)
import { creerQuiz, type CreateQuizDto } from "./services/quiz.service.js";
```

### Fichiers de déclaration `.d.ts`

Quand tu utilises une vieille bibliothèque JavaScript sans types officiels (ni `@types/...`), ou pour typer des variables d'environnement globales, tu crées un fichier `.d.ts` (ex. `src/types/env.d.ts`).

```typescript
// src/types/env.d.ts : enrichit process.env avec tes propres variables
declare namespace NodeJS {
  interface ProcessEnv {
    DATABASE_URL: string;
    JWT_SECRET: string;
    PORT?: string;
  }
}
```

---

## 4. Décorateurs TypeScript 5 (standard ECMAScript)

Depuis TypeScript 5, les **décorateurs** suivent le standard ECMAScript sans nécessiter `experimentalDecorators`. Ils permettent d'enrichir une classe ou une méthode (logging, mesure de temps, validation) sans polluer le code métier.

```typescript
// Décorateur de méthode : mesure automatiquement le temps d'exécution
function Chronometrer<This, Args extends unknown[], Return>(
  methodeOriginale: (this: This, ...args: Args) => Return,
  contexte: ClassMethodDecoratorContext<This, (this: This, ...args: Args) => Return>
) {
  const nomMethode = String(contexte.name);

  return function (this: This, ...args: Args): Return {
    const debut = performance.now();
    const resultat = methodeOriginale.apply(this, args);
    const duree = (performance.now() - debut).toFixed(2);
    console.log(`[PERF] ${nomMethode} exécutée en ${duree} ms`);
    return resultat;
  };
}

class ServiceCalcul {
  @Chronometrer
  calculerScoreTotal(points: number[]): number {
    return points.reduce((acc, p) => acc + p, 0);
  }
}
```

---

## 5. Tests unitaires typés avec Vitest

Le typage statique empêche les erreurs de structure, mais seuls les **tests automatisés** vérifient que ta logique métier donne les bons résultats. **Vitest** est le runner de tests moderne de référence en TypeScript (rapide, natif ESM et TS, compatible avec la syntaxe Jest).

```bash
npm install --save-dev vitest
npx vitest run
```

```typescript
// src/services/notation.ts
export function calculerNotePourcentage(bonnesReponses: number, total: number): number {
  if (total <= 0) {
    throw new Error("Le nombre total de questions doit être positif");
  }
  return Math.round((bonnesReponses / total) * 100);
}
```

```typescript
// src/services/notation.test.ts
import { describe, it, expect, vi } from "vitest";
import { calculerNotePourcentage } from "./notation.js";

describe("calculerNotePourcentage", () => {
  it("calcule correctement un pourcentage arrondi", () => {
    expect(calculerNotePourcentage(15, 20)).toBe(75);
    expect(calculerNotePourcentage(2, 3)).toBe(67);
  });

  it("lève une erreur si le total est nul ou négatif", () => {
    expect(() => calculerNotePourcentage(0, 0)).toThrow(
      "Le nombre total de questions doit être positif"
    );
  });

  it("permet de simuler une dépendance avec un mock typé vi.fn()", () => {
    // Mock typé d'une fonction de notification
    const notifier = vi.fn<(score: number) => void>();

    const score = calculerNotePourcentage(18, 20);
    notifier(score);

    expect(notifier).toHaveBeenCalledOnce();
    expect(notifier).toHaveBeenCalledWith(90);
  });
});
```

> [!warning] Point de vigilance
> Ne te repose jamais **uniquement** sur le compilateur TypeScript pour valider tes règles métier : un calcul de moyenne faux (`a + b / 2` au lieu de `(a + b) / 2`) reste parfaitement valide côté types (`number`). Combine **TypeScript strict + validation Zod + tests Vitest** pour une fiabilité de niveau production.

---

## 🔗 Liens connexes

- [[00 - Index TypeScript|Index TypeScript]]
- [[TS - Génériques, Type Narrowing et Types Utilitaires]]
- [[00 - Index Rust|Index Rust]]
- [[00 - Index C♯|Index C♯]]
- [[00 - Index Go|Index Go]]

> [!nav] Continuer la lecture
> [[TS - Connexion Base de Données (Prisma et PostgreSQL)|← BDD (Prisma & PG)]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript →]]
