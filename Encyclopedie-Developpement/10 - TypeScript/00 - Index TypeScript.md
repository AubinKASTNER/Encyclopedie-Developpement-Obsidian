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
| 1 | [[TS - Bases, Typage Statique, Conditions et Boucles]] | Fondamental | Rôle de `tsc`, `tsconfig.json` strict, types primitifs, `any` vs `unknown` vs `never`, tableaux, tuples, unions, littéraux, boucles et fonctions typées |
| 2 | [[TS - Interfaces, Types, Classes et POO]] | Fondamental | `interface` vs `type`, `?` et `readonly`, signatures d'index, classes POO (`public`/`private`/`#secret`), promotion de propriétés, `abstract`, `enum` vs `as const` |
| 3 | [[TS - Génériques, Type Narrowing et Types Utilitaires]] | Intermédiaire | Génériques `<T>`, contraintes `extends` et `keyof`, Type Narrowing (`typeof`, `instanceof`, `in`, prédicats `is`), `satisfies`, `Partial`, `Pick`, `Omit`, `Record`, `Awaited` |
| 4 | [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]] | Intermédiaire | `Promise<T>`, `async`/`await`, `Promise.all` / `allSettled`, `fetch()` sécurisé avec **Zod**, API REST typée sous **Node.js + Express**, DTOs et gestion d'erreurs |
| 5 | [[TS - Connexion Base de Données (Prisma et PostgreSQL)]] | Intermédiaire | SQL paramétré avec `pg` (`Pool`, `$1`), ORM **Prisma** (`schema.prisma`, relations 1-N / N-N façon eduQuiz), migrations, CRUD 100 % typé, transactions |
| 6 | [[TS - Concepts Avancés, Décorateurs, Architecture et Tests]] | Avancé | Unions discriminées + exhaustivité `never`, types conditionnels & `infer`, Mapped Types, Template Literal Types, `import type`, `.d.ts`, décorateurs TS 5, tests **Vitest** |

---

## 🎯 Feuille de route recommandée

1. Pose des bases béton et configure un projet en mode strict avec [[TS - Bases, Typage Statique, Conditions et Boucles]].
2. Fais le pont direct avec ta POO C# et structure tes modèles métier dans [[TS - Interfaces, Types, Classes et POO]].
3. Débloque la vraie puissance du système de types (génériques, narrowing et types utilitaires) avec [[TS - Génériques, Type Narrowing et Types Utilitaires]].
4. Construis des échanges client/serveur fiables sans crash `undefined` grâce à [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]].
5. Connecte ton backend à PostgreSQL en SQL brut ou avec un ORM typé dans [[TS - Connexion Base de Données (Prisma et PostgreSQL)]].
6. Passe au niveau professionnel (patterns d'architecture, typage avancé et tests automatisés) avec [[TS - Concepts Avancés, Décorateurs, Architecture et Tests]].

---

## 💡 Pourquoi TypeScript est devenu incontournable ?

- **Détection des bugs avant exécution** : une faute de frappe sur une propriété ou un `null` non géré est bloqué à la compilation, pas chez l'utilisateur.
- **Documentation vivante** : les signatures de fonctions et interfaces indiquent immédiatement la forme exacte des données attendues.
- **Refactoring serein** : renommer un champ dans un modèle met automatiquement à jour ou signale tous les fichiers impactés.
- **Un seul langage Fullstack** : tu peux partager les mêmes types entre ton frontend (React, Vue, Angular, Vanilla) et ton backend (Node.js / Express / NestJS).

---

## 🔗 Liens connexes

- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[00 - Index JavaScript|Index JavaScript]]
- [[00 - Index C♯|Index C♯]]
- [[00 - Index SQL|Index SQL]]
- [[00 - Index JSON|Index JSON]]
