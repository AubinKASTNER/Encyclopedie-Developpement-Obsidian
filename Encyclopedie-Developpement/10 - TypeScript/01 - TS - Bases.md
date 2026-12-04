---
langage: TypeScript
categorie: Fondamentaux
niveau: Fondamental
tags:
  - typescript
  - bases
  - tsconfig
  - conditions
  - boucles
  - fonctions
projets_bts:
  - Passerelle BTS (JavaScript, C#)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[02 - TS - Typage|Typage →]]

# 🔷 TS — Bases, Configuration, Conditions, Boucles et Fonctions

> [!info] Pourquoi du comment
> En [[00 - Index JavaScript|JavaScript]], une variable peut contenir un nombre, puis une chaîne, puis `undefined` sans que rien ne t'avertisse avant le crash en production (`Cannot read properties of undefined`). **TypeScript** vérifie tous tes types **avant** l'exécution grâce au compilateur `tsc`, puis retire les annotations de types pour produire du JavaScript pur.

> [!example] Passerelle avec tes acquis BTS
> Si tu as apprécié la rigueur de [[00 - Index C♯|Index C♯]] (où `int age = "20";` refuse de compiler) et la souplesse de [[00 - Index JavaScript|Index JavaScript]] (dans ton `site_portfolio`), TypeScript combine le meilleur des deux mondes : **la syntaxe JavaScript + la sécurité statique de C#**.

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

## 2. Conditions et Boucles en TypeScript

Les structures de contrôle sont identiques à JavaScript, mais TypeScript vérifie la cohérence des types dans chaque branche.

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

## 3. Fonctions typées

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

> [!nav] Continuer la lecture
> [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[02 - TS - Typage|Typage →]]
