---
langage: TypeScript
categorie: Typage Avancé
niveau: Intermédiaire
tags:
  - typescript
  - generiques
  - utility-types
  - keyof
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[04 - TS - Classes|← Classes]] [[06 - TS - Narrowing|Narrowing →]]

# 🔷 TS — Génériques et Types Utilitaires

> [!info] Pourquoi du comment
> C'est ici que TypeScript devient vraiment puissant. Les **génériques** permettent d'écrire du code réutilisable sans perdre le typage, et les **Types Utilitaires** dérivent automatiquement de nouveaux types sans jamais dupliquer tes interfaces.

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

## 2. Les Types Utilitaires natifs (*Utility Types*)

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

> [!nav] Continuer la lecture
> [[04 - TS - Classes|← Classes]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[06 - TS - Narrowing|Narrowing →]]
