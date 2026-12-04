---
langage: TypeScript
categorie: Fondamentaux
niveau: Fondamental
tags:
  - typescript
  - typage
  - primitifs
  - unions
  - tuples
  - unknown
projets_bts:
  - Passerelle BTS (JavaScript, C#)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[01 - TS - Bases|← Bases]] [[03 - TS - Interfaces et Types|Interfaces et Types →]]

# 🔷 TS — Typage Statique, Types Spéciaux et Unions

> [!info] Pourquoi du comment
> Le système de types de TypeScript combine l'**inférence automatique** (inutile de répéter les types évidents), des **types spéciaux** (`unknown`, `void`, `never`) pour encadrer les cas limites, et des **unions / types littéraux** très expressifs pour modéliser précisément les valeurs autorisées.

---

## 1. Inférence de type et types primitifs

Comme le mot-clé `var` de C#, TypeScript pratique l'**inférence de type** : quand la valeur initiale est évidente, inutile d'écrire le type à la main.

```typescript
// Inférence automatique (recommandé pour les variables simples)
const prenom = "Aubin";      // inféré comme littéral "Aubin" (const)
let score = 18;              // inféré comme number
let estConnecte = true;      // inféré comme boolean

// Annotations explicites (utiles quand la variable n'est pas initialisée)
let nomUtilisateur: string;
let moyenne: number;
let estAdmin: boolean = false;

// Autres primitifs JavaScript / TypeScript
const rien: null = null;
const nonDefini: undefined = undefined;
const grandEntier: bigint = 9007199254740993n;
const identifiantUnique: symbol = Symbol("id");
```

Note que TypeScript utilise des types en **minuscules** (`string`, `number`, `boolean`) et jamais les constructeurs majuscules (`String`, `Number`, `Boolean`).

---

## 2. Les types spéciaux : `any`, `unknown`, `void` et `never`

C'est l'un des points qui distingue un débutant d'un développeur TypeScript rigoureux.

| Type | Signification | Quand l'utiliser ? |
| :--- | :--- | :--- |
| `any` | Désactive totalement la vérification de type | **À fuir !** Uniquement en migration temporaire de vieux JS |
| `unknown` | Valeur dont on ignore encore le type (ex. réponse JSON) | **À privilégier** : impose une vérification avant utilisation |
| `void` | Une fonction ne retourne aucune valeur utile | Fonctions d'affichage, callbacks, effets de bord |
| `never` | Code qui ne termine jamais (erreur levée, cas impossible) | Fonctions qui `throw`, contrôle d'exhaustivité |

```typescript
// ❌ DANGEREUX : any coupe toute sécurité (bug au runtime !)
let valeurDangereuse: any = 42;
valeurDangereuse.toUpperCase(); // TS ne dit rien -> Crash à l'exécution !

// ✅ SÛR : unknown oblige à vérifier le type avant d'agir
function afficherEnMajuscules(entree: unknown): void {
  if (typeof entree === "string") {
    // Ici, TS sait que entree est forcément une string
    console.log(entree.toUpperCase());
  } else {
    console.log("Entrée non textuelle :", entree);
  }
}

// never : cette fonction ne retourne jamais normalement
function leverErreurFatale(message: string): never {
  throw new Error(`[FATAL] ${message}`);
}
```

> [!warning] Point de vigilance
> Mettre `any` pour « faire taire une erreur rouge » dans VS Code revient à débrancher l'alarme incendie. Remplace toujours `any` par `unknown` puis vérifie le type (voir [[06 - TS - Narrowing]]).

---

## 3. Tableaux, Tuples, Unions et Types Littéraux

### Tableaux et Tuples

Un tableau contient un nombre variable d'éléments du même type. Un **tuple** fixe à la fois la longueur exacte et le type de chaque position.

```typescript
// Tableaux typés (deux syntaxes équivalentes, la première est privilégiée)
const notes: number[] = [14, 16.5, 19];
const matieres: Array<string> = ["SLAM", "SQL", "Cyber"];

// Tableau en lecture seule (interdit push, pop, affectation)
const joursSemaine: readonly string[] = ["Lun", "Mar", "Mer", "Jeu", "Ven"];

// Tuple : exactement [id, nom, actif]
const ligneEtudiant: [number, string, boolean] = [1, "Aubin", true];

// Tuple nommé (très lisible pour des coordonnées ou paires)
type Coordonnees = [latitude: number, longitude: number];
const paris: Coordonnees = [48.8566, 2.3522];
```

### Types Unions (`|`) et Types Littéraux

En C#, une variable n'a qu'un seul type. En TypeScript, une **union** permet d'autoriser plusieurs types précis ou plusieurs valeurs exactes (**types littéraux**).

```typescript
// Union de types
let identifiant: number | string = 1042;
identifiant = "USR-1042";

// Types littéraux : seules ces chaînes exactes sont acceptées !
type RoleUtilisateur = "admin" | "professeur" | "etudiant";
type StatutQuiz = "brouillon" | "publie" | "archive";

const roleActuel: RoleUtilisateur = "etudiant";
// const roleInvalide: RoleUtilisateur = "invite"; // ❌ Erreur à la compilation !

// Combinaison union + null (fréquent pour les recherches en BDD)
let utilisateurConnecte: string | null = null;
utilisateurConnecte = "aubin.kastner";
```

---

> [!nav] Continuer la lecture
> [[01 - TS - Bases|← Bases]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[03 - TS - Interfaces et Types|Interfaces et Types →]]
