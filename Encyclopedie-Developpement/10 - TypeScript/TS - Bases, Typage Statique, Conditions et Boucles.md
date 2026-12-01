---
langage: TypeScript
categorie: Fondamentaux
niveau: Fondamental
tags:
  - typescript
  - bases
  - typage
  - tsconfig
  - fonctions
  - boucles
projets_bts:
  - Passerelle BTS (JavaScript, C#)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index TypeScript|← Index TypeScript]] [[TS - Interfaces, Types, Classes et POO|Interfaces & POO →]]

# 🔷 TS - Bases, Typage Statique, Conditions et Boucles

> [!info] Pourquoi du comment
> En [[00 - Index JavaScript|JavaScript]], une variable peut contenir un nombre, puis une chaîne, puis `undefined` sans que rien ne t'avertisse avant le crash en production (`Cannot read properties of undefined`). **TypeScript** vérifie tous tes types **avant** l'exécution grâce au compilateur `tsc`, puis retire les annotations de types pour produire du JavaScript pur.

> [!example] Passerelle avec tes acquis BTS
> Si tu as apprécié la rigueur de [[00 - Index C♯|Index C♯]] (où `int age = "20";` refuse de compiler) et la souplesse de [[JS - Bases, Variables, Conditions, Boucles et Fonctions]] (dans ton `site_portfolio`), TypeScript combine le meilleur des deux mondes : **la syntaxe JavaScript + la sécurité statique de C#**.

---

## 1. Démarrer un projet et configurer `tsconfig.json`

TypeScript n'est pas exécuté directement par les navigateurs. Tu écris des fichiers `.ts`, puis le compilateur `tsc` (ou un outil moderne comme Vite / `tsx`) vérifie les types et génère les fichiers `.js`.

```bash
# Initialiser un projet Node + TypeScript
npm init -y
npm install --save-dev typescript @types/node tsx

# Générer un fichier tsconfig.json de base
npx tsc --init

# Vérifier les types sans émettre de fichiers JS
npx tsc --noEmit

# Exécuter directement un script TS en développement
npx tsx src/index.ts
```

Le cœur d'un projet TypeScript est son fichier `tsconfig.json`. L'option la plus importante de tout l'écosystème est `"strict": true`.

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "outDir": "./dist",
    "rootDir": "./src",

    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitOverride": true,
    "exactOptionalPropertyTypes": true,
    "skipLibCheck": true
  },
  "include": ["src/**/*"]
}
```

> [!tip] Bonne pratique
> Active **toujours** `"strict": true` et `"noUncheckedIndexedAccess": true` dès le premier jour. Sans `"strict": true`, TypeScript tolère les `null`/`undefined` implicites et les `any` silencieux, ce qui annule la moitié de son intérêt. Avec `noUncheckedIndexedAccess`, lire `tableau[5]` renvoie `T | undefined`, ce qui t'évite les oublis d'index hors limites.

---

## 2. Inférence de type et types primitifs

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

## 3. Les types spéciaux : `any`, `unknown`, `void` et `never`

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
> Mettre `any` pour « faire taire une erreur rouge » dans VS Code revient à débrancher l'alarme incendie. Remplace toujours `any` par `unknown` puis vérifie le type (voir [[TS - Génériques, Type Narrowing et Types Utilitaires]]).

---

## 4. Tableaux, Tuples, Unions et Types Littéraux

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

## 5. Conditions et Boucles en TypeScript

Les structures de contrôle sont identiques à [[JS - Bases, Variables, Conditions, Boucles et Fonctions]], mais TypeScript vérifie la cohérence des types dans chaque branche.

### `if / else`, ternaire, `??` et `?.`

```typescript
function obtenirMention(note: number): string {
  if (note < 0 || note > 20) {
    return "Note invalide";
  } else if (note >= 16) {
    return "Très Bien";
  } else if (note >= 14) {
    return "Bien";
  } else if (note >= 12) {
    return "Assez Bien";
  } else if (note >= 10) {
    return "Admis";
  }
  return "Ajourné";
}

// Opérateur ternaire
const estMajeur = (age: number): string => (age >= 18 ? "Majeur" : "Mineur");

// Nullish coalescing (??) et Optional chaining (?.)
type Profil = { pseudo?: string; stats?: { scoreMax: number } };
const profil: Profil = {};

// Valeur par défaut uniquement si null ou undefined (préserve 0 et "")
const pseudoAffiche: string = profil.pseudo ?? "Anonyme";
const meilleurScore: number = profil.stats?.scoreMax ?? 0;
```

### `switch` typé sur une union littérale

```typescript
type ActionQuiz = "demarrer" | "valider" | "quitter";

function decrireAction(action: ActionQuiz): string {
  switch (action) {
    case "demarrer":
      return "Le quiz commence !";
    case "valider":
      return "Réponse enregistrée.";
    case "quitter":
      return "Retour au menu principal.";
  }
}
```

### Toutes les boucles (`for`, `for...of`, `while`, `do...while`)

```typescript
const scores: number[] = [12, 15, 18, 9];

// 1. Boucle for classique (avec noUncheckedIndexedAccess, scores[i] peut être undefined)
let total = 0;
for (let i = 0; i < scores.length; i++) {
  const valeur = scores[i];
  if (valeur !== undefined) {
    total += valeur;
  }
}

// 2. Boucle for...of (la plus propre : valeur est directement de type number)
let sommePropre = 0;
for (const valeur of scores) {
  sommePropre += valeur;
}

// 3. Boucle while (nombre d'itérations inconnu)
let essaisRestants = 3;
while (essaisRestants > 0) {
  console.log(`Essai restant : ${essaisRestants}`);
  essaisRestants--;
}

// 4. Boucle do...while (s'exécute au moins une fois)
let tentative = 0;
do {
  tentative++;
} while (tentative < 1);

// 5. Méthodes fonctionnelles typées automatiquement
const notesValidees: number[] = scores.filter((n) => n >= 10);
const pourcentages: string[] = scores.map((n) => `${(n / 20) * 100}%`);
```

---

## 6. Fonctions typées

En TypeScript, on type **toujours** les paramètres d'une fonction. Annoter explicitement le type de retour est aussi une excellente habitude pour documenter le contrat et éviter des retours accidentels.

```typescript
// Fonction nommée avec paramètres obligatoires et retour explicite
function calculerMoyenne(notes: readonly number[]): number {
  if (notes.length === 0) return 0;
  const somme = notes.reduce((acc, n) => acc + n, 0);
  return Math.round((somme / notes.length) * 100) / 100;
}

// Paramètre optionnel (?) et valeur par défaut
function formaterMessage(
  texte: string,
  auteur: string = "Système",
  horodatage?: Date
): string {
  const dateStr = horodatage ? `[${horodatage.toISOString()}] ` : "";
  return `${dateStr}${auteur} : ${texte}`;
}

// Fonction fléchée + paramètre rest (...valeurs)
const sommer = (...valeurs: number[]): number => {
  return valeurs.reduce((acc, val) => acc + val, 0);
};

// Typer une fonction callback (comme Action<T> / Func<T> en C#)
type PredicatNombre = (valeur: number) => boolean;

function filtrerNombres(liste: number[], predicat: PredicatNombre): number[] {
  return liste.filter(predicat);
}
```

### Surcharges de fonctions (*Function Overloads*)

Comme en C#, une fonction peut accepter plusieurs combinaisons d'arguments avec des types de retour distincts :

```typescript
// Signatures de surcharge (visibles par l'appelant)
function parserIdentifiant(id: number): string;
function parserIdentifiant(id: string): number;

// Signature d'implémentation (doit couvrir toutes les surcharges)
function parserIdentifiant(id: number | string): string | number {
  if (typeof id === "number") {
    return `ID-${id}`;
  }
  return Number(id.replace("ID-", ""));
}

const code = parserIdentifiant(42);       // type inféré : string ("ID-42")
const numero = parserIdentifiant("ID-42"); // type inféré : number (42)
```

---

## 🔗 Liens connexes

- [[00 - Index TypeScript|Index TypeScript]]
- [[JS - Bases, Variables, Conditions, Boucles et Fonctions]]
- [[00 - Index C♯|Index C♯]]
- [[TS - Interfaces, Types, Classes et POO]]

> [!nav] Continuer la lecture
> [[00 - Index TypeScript|← Index TypeScript]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[TS - Interfaces, Types, Classes et POO|Interfaces & POO →]]
