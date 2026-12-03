---
langage: TypeScript
categorie: Backend & Réseau
niveau: Intermédiaire
tags:
  - typescript
  - async
  - fetch
  - zod
  - nodejs
  - express
  - api-rest
projets_bts:
  - Passerelle BTS (JavaScript, eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[TS - Génériques, Type Narrowing et Types Utilitaires|← Génériques & Narrowing]] [[TS - Connexion Base de Données (Prisma et PostgreSQL)|BDD (Prisma & PG) →]]

# 🔷 TS - Asynchrone, Fetch Typé et API Backend (Node et Express)

> [!info] Pourquoi du comment
> TypeScript s'efface complètement au moment où ton code s'exécute : le navigateur et Node.js n'exécutent que du JavaScript. Dès que des données traversent le réseau (appel `fetch()`, requête HTTP entrante), les types statiques ne suffisent plus : il faut combiner **`Promise<T>`** pour l'asynchrone et une **validation à l'exécution** (comme **Zod**) pour garantir des échanges 100 % fiables.

> [!example] Passerelle avec tes acquis BTS
> Cette fiche prolonge directement [[JS - JavaScript Moderne, Asynchrone et Fetch]] et [[00 - Index JSON|Index JSON]]. Côté serveur, **Node.js + Express** joue le même rôle que ton backend PHP sur **eduQuiz**, mais en gardant un seul langage typé du front au back.

---

## 1. `Promise<T>`, `async`/`await`, `Promise.all` et `Promise.allSettled`

Une fonction marquée `async` retourne **toujours** une `Promise<T>`, exactement comme `async Task<T>` en [[00 - Index C♯|C#]].

```typescript
interface QuizResume {
  id: number;
  titre: string;
}

function attendre(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function chargerQuiz(id: number): Promise<QuizResume> {
  await attendre(150);
  if (id <= 0) {
    throw new Error("Identifiant de quiz invalide");
  }
  return { id, titre: `Quiz #${id}` };
}

// Exécution parallèle : tout réussit ou tout échoue (fail-fast)
async function chargerTableauDeBord(): Promise<void> {
  const [quiz1, quiz2] = await Promise.all([chargerQuiz(1), chargerQuiz(2)]);
  console.log(quiz1.titre, quiz2.titre);
}

// Exécution parallèle tolérante aux pannes : récupère chaque résultat séparément
async function chargerLotSecurise(ids: number[]): Promise<QuizResume[]> {
  const resultats = await Promise.allSettled(ids.map((id) => chargerQuiz(id)));

  const reussis: QuizResume[] = [];
  for (const res of resultats) {
    if (res.status === "fulfilled") {
      reussis.push(res.value);
    } else {
      console.warn("Échec sur un élément :", res.reason);
    }
  }
  return reussis;
}
```

---

## 2. Le piège de `fetch()` et la validation à l'exécution avec Zod

En TypeScript, `await response.json()` renvoie **`Promise<any>`** (et non `unknown`). Si tu écris naïvement `const quiz: Quiz = await res.json();`, TypeScript te fait confiance aveuglément : si le serveur renvoie un champ renommé ou `null`, ton code plante plus tard sans prévenir.

La solution professionnelle consiste à valider les données entrantes avec **Zod** (`npm install zod`) : un seul schéma sert à la fois de **validateur runtime** et de **générateur de type TypeScript** (`z.infer`).

```typescript
import { z } from "zod";

// 1. Définition du schéma de validation (source unique de vérité)
const QuizSchema = z.object({
  id: z.number().int().positive(),
  titre: z.string().min(3),
  difficulte: z.enum(["FACILE", "MOYEN", "DIFFICILE"]),
  publie: z.boolean(),
});

// 2. Extraction automatique du type TS depuis le schéma Zod !
type Quiz = z.infer<typeof QuizSchema>;

// 3. Helper générique fetch + validation Zod
async function fetchJsonValide<T>(
  url: string,
  schema: z.ZodType<T>,
  options?: RequestInit
): Promise<T> {
  const response = await fetch(url, options);

  if (!response.ok) {
    throw new Error(`Erreur HTTP ${response.status} sur ${url}`);
  }

  const brut: unknown = await response.json();

  // parse() lève une ZodError détaillée si le JSON ne respecte pas le contrat
  return schema.parse(brut);
}

// Utilisation 100 % sûre (statiquement ET à l'exécution)
async function afficherQuiz(id: number): Promise<void> {
  const quiz: Quiz = await fetchJsonValide(
    `https://api.eduquiz.local/api/quizzes/${id}`,
    QuizSchema
  );
  console.log(`${quiz.titre} (${quiz.difficulte})`);
}
```

> [!warning] Point de vigilance
> `fetch()` ne rejette pas sa promesse sur une erreur HTTP `404` ou `500` ! Il faut **toujours** tester `if (!response.ok)` avant d'appeler `response.json()`.

---

## 3. Créer une API REST typée avec Node.js et Express

Pour exposer un backend TypeScript avec Express, on installe les paquets ainsi que leurs définitions de types `@types/*`.

```bash
npm install express zod
npm install --save-dev typescript @types/node @types/express tsx
```

### Structuration propre : DTOs, contrôleur typé et middleware d'erreurs

Express fournit les types génériques `Request<Params, ResBody, ReqBody, Query>`, `Response` et `NextFunction`. En les combinant avec **Zod**, chaque route vérifie strictement ce qu'elle reçoit.

```typescript
import express, {
  type Request,
  type Response,
  type NextFunction,
} from "express";
import { z, ZodError } from "zod";

const app = express();
app.use(express.json());

// DTO validé pour la création d'un quiz
const CreateQuizDtoSchema = z.object({
  titre: z.string().min(3, "Le titre doit contenir au moins 3 caractères"),
  categorie: z.string().min(2),
});

type CreateQuizDto = z.infer<typeof CreateQuizDtoSchema>;

interface QuizEntite extends CreateQuizDto {
  id: number;
  creeLe: string;
}

// Classe d'erreur HTTP personnalisée
class HttpError extends Error {
  constructor(
    public readonly statusCode: number,
    message: string
  ) {
    super(message);
  }
}

// Stockage en mémoire pour l'exemple (remplacé par PostgreSQL / Prisma fiche suivante)
const quizzes: QuizEntite[] = [
  { id: 1, titre: "Bases SQL", categorie: "BDD", creeLe: new Date().toISOString() },
];

// GET /api/quizzes : liste tous les quiz
app.get("/api/quizzes", (_req: Request, res: Response<QuizEntite[]>) => {
  res.json(quizzes);
});

// GET /api/quizzes/:id : récupère un quiz précis
app.get(
  "/api/quizzes/:id",
  (req: Request<{ id: string }>, res: Response<QuizEntite>, next: NextFunction) => {
    const id = Number(req.params.id);
    if (!Number.isInteger(id)) {
      return next(new HttpError(400, "L'identifiant doit être un entier"));
    }

    const quiz = quizzes.find((q) => q.id === id);
    if (!quiz) {
      return next(new HttpError(404, "Quiz introuvable"));
    }

    res.json(quiz);
  }
);

// POST /api/quizzes : crée un quiz après validation du corps JSON
app.post(
  "/api/quizzes",
  (req: Request, res: Response<QuizEntite>, next: NextFunction) => {
    try {
      const dto: CreateQuizDto = CreateQuizDtoSchema.parse(req.body);
      const nouveau: QuizEntite = {
        id: quizzes.length + 1,
        ...dto,
        creeLe: new Date().toISOString(),
      };
      quizzes.push(nouveau);
      res.status(201).json(nouveau);
    } catch (err) {
      next(err); // Délègue au middleware centralisé d'erreurs
    }
  }
);

// Middleware centralisé de gestion des erreurs (signature à 4 paramètres obligatoire !)
app.use((err: unknown, _req: Request, res: Response, _next: NextFunction) => {
  if (err instanceof ZodError) {
    res.status(400).json({
      erreur: "Données invalides",
      details: err.issues,
    });
    return;
  }

  if (err instanceof HttpError) {
    res.status(err.statusCode).json({ erreur: err.message });
    return;
  }

  console.error("Erreur interne non gérée :", err);
  res.status(500).json({ erreur: "Erreur interne du serveur" });
});

app.listen(3000, () => {
  console.log("API eduQuiz TypeScript prête sur http://localhost:3000");
});
```

> [!tip] Bonne pratique
> Ne fais **jamais** confiance à `req.body` en le typant directement sans validation : en Express, `Request<{}, {}, CreateQuizDto>` n'exécute aucune vérification à l'exécution. Valide toujours `req.body`, `req.params` et `req.query` avec Zod (ou équivalent) avant d'entrer dans ta logique métier.

---

## 🔗 Liens connexes

- [[00 - Index TypeScript|Index TypeScript]]
- [[JS - JavaScript Moderne, Asynchrone et Fetch]]
- [[00 - Index JSON|Index JSON]]
- [[TS - Connexion Base de Données (Prisma et PostgreSQL)]]

> [!nav] Continuer la lecture
> [[TS - Génériques, Type Narrowing et Types Utilitaires|← Génériques & Narrowing]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[TS - Connexion Base de Données (Prisma et PostgreSQL)|BDD (Prisma & PG) →]]
