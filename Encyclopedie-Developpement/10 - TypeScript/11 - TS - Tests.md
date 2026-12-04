---
langage: TypeScript
categorie: Architecture & Avancé
niveau: Avancé
tags:
  - typescript
  - architecture
  - decorateurs
  - vitest
  - tests
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[10 - TS - Types Avancés|← Types Avancés]]

# 🔷 TS — Architecture, Décorateurs et Tests (Vitest)

> [!info] Pourquoi du comment
> Une architecture modulaire propre (`import type`, fichiers `.d.ts`), des décorateurs standardisés (TS 5) et des tests unitaires automatisés (**Vitest**) complètent la puissance du compilateur TypeScript pour livrer des applications fiables en production.

> [!example] Passerelle avec tes acquis BTS
> Les **décorateurs** TypeScript jouent un rôle très proche des attributs `[Authorize]` ou `[HttpGet]` de [[00 - Index C♯|C#]].

---

## 1. Modules ES (`import type`) et fichiers de déclaration `.d.ts`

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

## 2. Décorateurs TypeScript 5 (standard ECMAScript)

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

## 3. Tests unitaires typés avec Vitest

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

> [!nav] Continuer la lecture
> [[10 - TS - Types Avancés|← Types Avancés]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]]
