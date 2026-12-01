---
langage: TypeScript
categorie: Typage Avancé
niveau: Intermédiaire
tags:
  - typescript
  - generiques
  - narrowing
  - utility-types
  - satisfies
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[TS - Interfaces, Types, Classes et POO|← Interfaces & POO]] [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)|Async, Fetch & API →]]

# 🔷 TS - Génériques, Type Narrowing et Types Utilitaires

> [!info] Pourquoi du comment
> C'est ici que TypeScript devient vraiment puissant. Les **génériques** permettent d'écrire du code réutilisable sans perdre le typage, le **Type Narrowing** permet de prouver au compilateur le type réel d'une variable à un endroit précis, et les **Types Utilitaires** dérivent automatiquement de nouveaux types sans jamais dupliquer tes interfaces.

> [!example] Passerelle avec tes acquis BTS
> En [[00 - Index C♯|Index C♯]], tu connais déjà les génériques à travers `List<T>` ou `Dictionary<TKey, TValue>`. TypeScript reprend cette syntaxe `<T>`, mais l'intègre à un système de types encore plus expressif capable de transformer des structures entières en une ligne.

---

## 1. Les Génériques (`<T>`)

Un générique est un **paramètre de type** : au lieu de figer une fonction pour `number[]` ou `string[]` (ou pire, de mettre `any[]`), on laisse le type `T` s'adapter à l'appelant.

```typescript
// Fonction générique : T est inféré automatiquement selon le tableau passé
function premier<T>(tableau: readonly T[]): T | undefined {
  return tableau[0];
}

const premierNombre = premier([10, 20, 30]);       // type : number | undefined
const premierMot = premier(["TS", "JS", "C#"]);    // type : string | undefined

// Interface générique : parfait pour envelopper les réponses d'une API REST
interface ApiResponse<T> {
  succes: boolean;
  donnees: T;
  horodatage: string;
}

interface Quiz {
  id: number;
  titre: string;
}

const reponseQuiz: ApiResponse<Quiz[]> = {
  succes: true,
  donnees: [{ id: 1, titre: "BTS SIO - SQL" }],
  horodatage: "2026-05-10T10:00:00Z",
};
```

### Contraintes génériques (`extends`), `keyof T` et accès indexé `T[K]`

Parfois, une fonction générique a besoin de garantir qu'un type `T` possède au moins une propriété précise (par exemple `id`).

```typescript
// Contrainte : T doit au minimum contenir une propriété id: number
function trouverParId<T extends { id: number }>(
  elements: readonly T[],
  idRecherche: number
): T | undefined {
  return elements.find((el) => el.id === idRecherche);
}

// keyof T = union de toutes les clés valides de T
// T[K] = type exact de la propriété K dans T
function lirePropriete<T, K extends keyof T>(objet: T, cle: K): T[K] {
  return objet[cle];
}

const quiz: Quiz = { id: 7, titre: "Réseaux TCP/IP" };
const titre = lirePropriete(quiz, "titre"); // type inféré : string
// lirePropriete(quiz, "inexistant");       // ❌ Erreur à la compilation !
```

---

## 2. Type Narrowing (Affinage de type)

Quand une variable a un type large (ex. `string | number | null` ou `unknown`), TypeScript analyse tes conditions (`if`, `switch`, `return`) pour **réduire** automatiquement son type dans chaque bloc.

### Les 4 gardes de type natifs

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

### Prédicats de type personnalisés (`x is Type`)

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
> Évite autant que possible les assertions `donnee as Utilisateur` (et surtout le contournement `x as unknown as Y`). Une assertion ne valide **rien** à l'exécution : si le JSON serveur change, ton application plantera en silence. Préfère le narrowing ou une validation avec **Zod** (voir fiche suivante).

---

## 4. Les Types Utilitaires natifs (*Utility Types*)

TypeScript embarque des transformateurs de types prêts à l'emploi. Ils t'évitent de recopier tes interfaces pour chaque opération CRUD (création, mise à jour partielle, affichage public).

```typescript
interface UtilisateurComplet {
  id: number;
  pseudo: string;
  email: string;
  motDePasseHash: string;
  role: "admin" | "etudiant";
}

// 1. Partial<T> : toutes les propriétés deviennent optionnelles (idéal pour PATCH)
type MiseAJourUtilisateur = Partial<UtilisateurComplet>;

// 2. Required<T> : toutes les propriétés deviennent obligatoires
type ConfigStrict = Required<{ host?: string; port?: number }>;

// 3. Readonly<T> : rend toutes les propriétés immuables
type UtilisateurFige = Readonly<UtilisateurComplet>;

// 4. Pick<T, K> : ne garde que certaines propriétés (ex. vue publique)
type UtilisateurPublic = Pick<UtilisateurComplet, "id" | "pseudo" | "role">;

// 5. Omit<T, K> : exclut certaines propriétés (ex. DTO de création sans id)
type CreationUtilisateur = Omit<UtilisateurComplet, "id">;

// 6. Record<K, V> : crée un objet associant chaque clé K à une valeur V
type PermissionsParRole = Record<"admin" | "etudiant", string[]>;

const permissions: PermissionsParRole = {
  admin: ["lire", "ecrire", "supprimer"],
  etudiant: ["lire"],
};

// 7. Exclude<Union, Exclus> et Extract<Union, Gardes>
type Statut = "en_attente" | "valide" | "refuse" | "archive";
type StatutActif = Exclude<Statut, "archive">;          // "en_attente" | "valide" | "refuse"
type StatutFinal = Extract<Statut, "valide" | "refuse">; // "valide" | "refuse"

// 8. ReturnType<F> et Awaited<P> : extraire le type de retour d'une fonction async
async function chargerProfil() {
  return { id: 1, pseudo: "Aubin", score: 95 };
}

type PromesseProfil = ReturnType<typeof chargerProfil>;  // Promise<{ id: number; ... }>
type ProfilResolu = Awaited<PromesseProfil>;             // { id: number; pseudo: string; score: number }
```

> [!tip] Bonne pratique
> Adopte la règle de la **source unique de vérité** : définis une interface principale (ex. `UtilisateurComplet`) puis dérive `UtilisateurPublic` avec `Pick`, `CreationUtilisateur` avec `Omit` et `MiseAJourUtilisateur` avec `Partial`. Si un champ change de nom, tous les types dérivés suivent instantanément.

---

## 🔗 Liens connexes

- [[00 - Index TypeScript|Index TypeScript]]
- [[TS - Interfaces, Types, Classes et POO]]
- [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]]
- [[TS - Concepts Avancés, Décorateurs, Architecture et Tests]]

> [!nav] Continuer la lecture
> [[TS - Interfaces, Types, Classes et POO|← Interfaces & POO]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)|Async, Fetch & API →]]
