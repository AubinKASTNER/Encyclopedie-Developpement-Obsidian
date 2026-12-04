---
langage: TypeScript
categorie: Typage Avancé
niveau: Intermédiaire
tags:
  - typescript
  - narrowing
  - type-guards
  - satisfies
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[05 - TS - Génériques|← Génériques]] [[07 - TS - Async et Fetch|Async et Fetch →]]

# 🔷 TS — Type Narrowing et `satisfies`

> [!info] Pourquoi du comment
> Quand une variable a un type large (ex. `string | number | null` ou `unknown`), le **Type Narrowing** (affinage de type) permet de prouver au compilateur le type réel de la variable dans chaque branche de ton code, sans jamais recourir à des casts dangereux.

---

## 1. Les 4 gardes de type natifs

TypeScript analyse automatiquement tes conditions (`if`, `switch`, `return`) pour réduire le type d'une variable dans chaque bloc.

```typescript
class ErreurMetier extends Error {
  constructor(public readonly code: number, message: string) {
    super(message);
  }
}

interface Chat {
  miauler(): void;
}
interface Chien {
  aboyer(): void;
}

function traiterValeur(valeur: string | number | null): string {
  // 1. Contrôle de nullité (truthiness / comparaison stricte)
  if (valeur === null) {
    return "Aucune valeur";
  }

  // 2. typeof (pour les primitifs : string, number, boolean, bigint, symbol)
  if (typeof valeur === "string") {
    return valeur.trim().toUpperCase();
  }

  // Ici, TS sait qu'il ne reste que number !
  return valeur.toFixed(2);
}

function gererErreur(err: unknown): string {
  // 3. instanceof (pour les instances de classes)
  if (err instanceof ErreurMetier) {
    return `Erreur ${err.code} : ${err.message}`;
  }
  if (err instanceof Error) {
    return err.message;
  }
  return "Erreur inconnue";
}

function faireParler(animal: Chat | Chien): void {
  // 4. Opérateur "in" (vérifie la présence d'une propriété sur un objet)
  if ("miauler" in animal) {
    animal.miauler();
  } else {
    animal.aboyer();
  }
}
```

---

## 2. Prédicats de type personnalisés (`x is Type`)

Lorsque tu reçois un objet brut (par exemple depuis `JSON.parse` ou une API), tu peux écrire ta propre fonction de garde (*Type Guard*).

```typescript
interface Utilisateur {
  id: number;
  pseudo: string;
}

// Le type de retour "valeur is Utilisateur" informe le compilateur TS
function estUtilisateur(valeur: unknown): valeur is Utilisateur {
  return (
    typeof valeur === "object" &&
    valeur !== null &&
    "id" in valeur &&
    "pseudo" in valeur &&
    typeof (valeur as Record<string, unknown>).id === "number" &&
    typeof (valeur as Record<string, unknown>).pseudo === "string"
  );
}

function saluerSiValide(donneeBrute: unknown): void {
  if (estUtilisateur(donneeBrute)) {
    // Ici, donneeBrute est automatiquement affiné en Utilisateur !
    console.log(`Bienvenue ${donneeBrute.pseudo} (#${donneeBrute.id})`);
  }
}
```

---

## 3. Assertions `as` vs opérateur moderne `satisfies`

L'assertion `as` **force** TypeScript à croire un type sans rien vérifier à l'exécution. À l'inverse, l'opérateur **`satisfies`** (TypeScript 4.9+) vérifie qu'une valeur respecte un contrat **tout en conservant son type précis inféré**.

```typescript
type Couleur = string | [number, number, number];

// Avec une annotation classique : on perd le détail (string vs tuple)
const paletteClassique: Record<string, Couleur> = {
  primaire: "#2563EB",
  accent: [16, 185, 129],
};
// paletteClassique.primaire.toUpperCase(); // ❌ Erreur : pourrait être un tuple

// ✅ Avec satisfies : TS vérifie la conformité ET garde les types exacts !
const paletteModerne = {
  primaire: "#2563EB",
  accent: [16, 185, 129],
} satisfies Record<string, Couleur>;

console.log(paletteModerne.primaire.toUpperCase()); // ✅ TS sait que c'est string
console.log(paletteModerne.accent[0]);              // ✅ TS sait que c'est un tuple
```

> [!warning] Point de vigilance
> Évite autant que possible les assertions `donnee as Utilisateur` (et surtout le contournement `x as unknown as Y`). Une assertion ne valide **rien** à l'exécution : si le JSON serveur change, ton application plantera en silence. Préfère le narrowing ou une validation avec **Zod** (voir [[07 - TS - Async et Fetch]]).

---

> [!nav] Continuer la lecture
> [[05 - TS - Génériques|← Génériques]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[07 - TS - Async et Fetch|Async et Fetch →]]
