---
langage: TypeScript
categorie: Backend & Réseau
niveau: Intermédiaire
tags:
  - typescript
  - nodejs
  - express
  - zod
  - api-rest
projets_bts:
  - Passerelle BTS (JavaScript, eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[07 - TS - Async et Fetch|← Async et Fetch]] [[09 - TS - Prisma|Prisma →]]

# 🔷 TS — API REST Backend avec Node.js, Express et Zod

> [!example] Passerelle avec tes acquis BTS
> Côté serveur, **Node.js + Express** joue le même rôle que ton backend PHP sur **eduQuiz**, mais en gardant un seul langage typé du front au back.

---

## 1. Installation des dépendances et types `@types/*`

Pour exposer un backend TypeScript avec Express, on installe les paquets ainsi que leurs définitions de types `@types/*`.

```bash
npm install express zod
npm install --save-dev typescript @types/node @types/express tsx
```

---

## 2. Structuration propre : DTOs, contrôleur typé et middleware d'erreurs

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

> [!nav] Continuer la lecture
> [[07 - TS - Async et Fetch|← Async et Fetch]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[09 - TS - Prisma|Prisma →]]
