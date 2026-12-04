---
langage: TypeScript
categorie: Backend & Réseau
niveau: Intermédiaire
tags:
  - typescript
  - async
  - promise
  - fetch
  - zod
projets_bts:
  - Passerelle BTS (JavaScript, eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[06 - TS - Narrowing|← Narrowing]] [[08 - TS - Express et Zod|Express et Zod →]]

# 🔷 TS — Asynchrone, `Promise<T>` et Fetch Typé

> [!info] Pourquoi du comment
> TypeScript s'efface complètement au moment où ton code s'exécute : le navigateur et Node.js n'exécutent que du JavaScript. Dès que des données traversent le réseau (appel `fetch()`, requête HTTP entrante), les types statiques ne suffisent plus : il faut combiner **`Promise<T>`** pour l'asynchrone et une **validation à l'exécution** (comme **Zod**) pour garantir des échanges 100 % fiables.

> [!example] Passerelle avec tes acquis BTS
> Cette fiche prolonge directement [[00 - Index JavaScript|Index JavaScript]] et [[00 - Index JSON|Index JSON]].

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

> [!nav] Continuer la lecture
> [[06 - TS - Narrowing|← Narrowing]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[08 - TS - Express et Zod|Express et Zod →]]
