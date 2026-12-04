---
langage: TypeScript
categorie: Index
niveau: Fondamental
tags:
  - typescript
  - index
  - typage-statique
  - web
  - fullstack
  - node
projets_bts:
  - Passerelle BTS (JavaScript, C#, eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🔷 Index TypeScript

> [!info] Pourquoi du comment
> **TypeScript (TS)** est un sur-ensemble typé de [[00 - Index JavaScript|JavaScript]], créé par Microsoft (par Anders Hejlsberg, le créateur de [[00 - Index C♯|C#]] !). Il ajoute un **système de typage statique** par-dessus JavaScript, puis se compile (`tsc`) en JavaScript standard exécutable dans n'importe quel navigateur ou sur **Node.js**.

> [!example] Passerelle avec tes acquis BTS
> Même si tu n'as pas encore codé de projet complet en TypeScript pendant ton BTS, tu connais déjà **80 % de ses fondations** grâce à deux langages que tu maîtrises :
> - De [[00 - Index JavaScript|Index JavaScript]] (`site_portfolio`, `JAVASCRIPT_KASTNER_AUBIN_1SIO2`), tu retrouves toute la syntaxe moderne (`const`, fonctions fléchées, DOM, `async`/`await`, `fetch`).
> - De [[00 - Index C♯|Index C♯]], tu retrouves la rigueur du typage statique, les `interface`, `class`, `private`/`protected`, les génériques `<T>` et l'autocomplétion de haut niveau.
> - De ton projet **eduQuiz** (`AP-PHP`) et de [[00 - Index SQL|Index SQL]], tu réinvestis tes connaissances en API REST et en modélisation relationnelle avec **Express**, **PostgreSQL** et **Prisma**.

---

## 🗺️ Carte des fiches TypeScript

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| 1 | [[01 - TS - Bases]] | Fondamental | Rôle de `tsc`, `tsconfig.json` strict, conditions (`??`, `?.`, `switch`), boucles et fonctions typées (surcharges) |
| 2 | [[02 - TS - Typage]] | Fondamental | Inférence et primitifs, `any` vs `unknown` vs `void` vs `never`, tableaux, tuples, unions `\|` et types littéraux |
| 3 | [[03 - TS - Interfaces et Types]] | Fondamental | Typage structurel, `interface` vs `type`, `?` et `readonly`, signatures d'index, intersections `&`, `enum` vs `as const` |
| 4 | [[04 - TS - Classes]] | Fondamental | Classes POO (`public`/`private`/`protected`/`#champ`), promotion de propriétés, getters/setters, `abstract`, `extends` et `implements` |
| 5 | [[05 - TS - Génériques]] | Intermédiaire | Génériques `<T>`, contraintes `extends`, `keyof T`, `T[K]` et Types Utilitaires (`Partial`, `Pick`, `Omit`, `Record`, `Awaited`) |
| 6 | [[06 - TS - Narrowing]] | Intermédiaire | Type Narrowing (`typeof`, `instanceof`, `in`, nullité), prédicats `x is Type`, assertions `as` vs `satisfies` |
| 7 | [[07 - TS - Async et Fetch]] | Intermédiaire | `Promise<T>`, `async`/`await`, `Promise.all` / `allSettled`, piège de `fetch()` et validation runtime avec **Zod** |
| 8 | [[08 - TS - Express et Zod]] | Intermédiaire | API REST typée sous **Node.js + Express**, DTOs **Zod**, `HttpError` et middleware centralisé d'erreurs |
| 9 | [[09 - TS - Prisma]] | Intermédiaire | SQL paramétré avec `pg` (`Pool`, `$1`), ORM **Prisma** (`schema.prisma` façon eduQuiz), migrations, CRUD typé et transactions |
| 10 | [[10 - TS - Types Avancés]] | Avancé | Unions discriminées + exhaustivité `never`, types conditionnels & `infer`, Mapped Types et Template Literal Types |
| 11 | [[11 - TS - Tests]] | Avancé | Modules ES (`import type`), déclarations `.d.ts`, décorateurs TS 5 et tests unitaires typés avec **Vitest** |

---

## 🎯 Feuille de route recommandée

1. Pose des bases béton et configure un projet en mode strict avec [[01 - TS - Bases]] et [[02 - TS - Typage]].
2. Fais le pont direct avec ta POO C# et structure tes modèles métier dans [[03 - TS - Interfaces et Types]] et [[04 - TS - Classes]].
3. Débloque la vraie puissance du système de types avec [[05 - TS - Génériques]] et [[06 - TS - Narrowing]].
4. Construis des échanges client/serveur fiables sans crash `undefined` grâce à [[07 - TS - Async et Fetch]] et [[08 - TS - Express et Zod]].
5. Connecte ton backend à PostgreSQL en SQL brut ou avec un ORM typé dans [[09 - TS - Prisma]].
6. Passe au niveau professionnel (typage avancé, architecture et tests automatisés) avec [[10 - TS - Types Avancés]] et [[11 - TS - Tests]].

---

## 💡 Pourquoi TypeScript est devenu incontournable ?

- **Détection des bugs avant exécution** : une faute de frappe sur une propriété ou un `null` non géré est bloqué à la compilation, pas chez l'utilisateur.
- **Documentation vivante** : les signatures de fonctions et interfaces indiquent immédiatement la forme exacte des données attendues.
- **Refactoring serein** : renommer un champ dans un modèle met automatiquement à jour ou signale tous les fichiers impactés.
- **Un seul langage Fullstack** : tu peux partager les mêmes types entre ton frontend (React, Vue, Angular, Vanilla) et ton backend (Node.js / Express / NestJS).
