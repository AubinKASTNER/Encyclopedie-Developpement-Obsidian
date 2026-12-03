---
langage: TypeScript
categorie: Base de Données
niveau: Intermédiaire
tags:
  - typescript
  - postgresql
  - prisma
  - orm
  - sql
  - securite
projets_bts:
  - Passerelle BTS (SQL, PHP PDO, eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)|← Async, Fetch & API]] [[TS - Concepts Avancés, Décorateurs, Architecture et Tests|Concepts Avancés & Tests →]]

# 🔷 TS - Connexion Base de Données (Prisma et PostgreSQL)

> [!info] Pourquoi du comment
> Une API backend a besoin de persister ses données de façon fiable et sécurisée. En TypeScript avec **PostgreSQL**, tu disposes de deux approches complémentaires : le **SQL brut paramétré** avec le pilote `pg` (contrôle total et performances maximales) et l'**ORM moderne Prisma** (client 100 % typé généré directement depuis ton schéma de base de données).

> [!example] Passerelle avec tes acquis BTS
> Si tu as déjà pratiqué les requêtes préparées dans [[PHP - Connexion Base de Données (PDO et mysqli)]] et modélisé des relations 1-N / N-N dans [[00 - Index SQL|Index SQL]] pour **eduQuiz**, tu vas immédiatement te sentir chez toi. Les placeholders `$1, $2` de `pg` remplacent les `?` / `:param` de PDO, et Prisma automatise tout le mapping objet-relationnel avec une autocomplétion bluffante.

---

## 1. Approche SQL brute avec `pg` (`node-postgres`)

Le pilote `pg` gère un **pool de connexions** (`Pool`) réutilisables : on évite ainsi d'ouvrir et fermer une connexion TCP à chaque requête HTTP.

```bash
npm install pg
npm install --save-dev @types/pg
```

```typescript
import { Pool, type QueryResultRow } from "pg";

// Pool unique partagé par toute l'application (URL lue depuis .env)
export const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  max: 10,
});

// Interface miroir exacte des colonnes retournées par PostgreSQL
interface UtilisateurRow extends QueryResultRow {
  id: number;
  pseudo: string;
  email: string;
  role: "admin" | "etudiant";
  cree_le: Date;
}

// Requête paramétrée sécurisée ($1, $2...) : protection totale contre l'injection SQL
export async function trouverUtilisateurParEmail(
  email: string
): Promise<UtilisateurRow | null> {
  const sql = `
    SELECT id, pseudo, email, role, cree_le
    FROM utilisateurs
    WHERE email = $1
  `;

  const result = await pool.query<UtilisateurRow>(sql, [email]);
  return result.rows[0] ?? null;
}

// INSERT avec RETURNING pour récupérer immédiatement la ligne créée
export async function creerUtilisateur(
  pseudo: string,
  email: string,
  role: "admin" | "etudiant"
): Promise<UtilisateurRow> {
  const sql = `
    INSERT INTO utilisateurs (pseudo, email, role)
    VALUES ($1, $2, $3)
    RETURNING id, pseudo, email, role, cree_le
  `;

  const result = await pool.query<UtilisateurRow>(sql, [pseudo, email, role]);
  const cree = result.rows[0];
  if (!cree) {
    throw new Error("Échec de l'insertion utilisateur");
  }
  return cree;
}
```

> [!warning] Point de vigilance
> Ne construis **jamais** une requête SQL par interpolation de chaîne (`` `WHERE email = '${email}'` ``) : c'est une faille d'**injection SQL** critique. Utilise toujours le tableau de paramètres `[email]` avec `$1, $2`. De plus, note que `pool.query<UtilisateurRow>` est une promesse de développeur : si tu renommes une colonne en SQL sans mettre à jour l'interface TS, `pg` ne le détecte pas tout seul.

---

## 2. Approche ORM moderne : Prisma

**Prisma** résout ce problème de désynchronisation entre la BDD et TypeScript. Tu décris tes tables une seule fois dans `prisma/schema.prisma`, et Prisma génère à la fois :
- les **migrations SQL** versionnées ;
- un **client TypeScript 100 % typé** où chaque table, colonne et relation est vérifiée à la compilation !

```bash
npm install prisma --save-dev
npm install @prisma/client
npx prisma init
```

### Modélisation `prisma/schema.prisma` (inspirée d'eduQuiz)

Cet exemple modélise un **utilisateur** qui crée des **quiz** (relation **1-N**), chaque quiz contenant des **questions** (relation **1-N**) et pouvant être associé à plusieurs **tags** (relation **N-N**).

```text
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

enum Role {
  ADMIN
  ETUDIANT
}

model User {
  id        Int      @id @default(autoincrement())
  pseudo    String   @unique
  email     String   @unique
  role      Role     @default(ETUDIANT)
  createdAt DateTime @default(now())

  // Relation 1-N : un utilisateur peut créer plusieurs quiz
  quizzes   Quiz[]
}

model Quiz {
  id        Int        @id @default(autoincrement())
  titre     String
  publie    Boolean    @default(false)
  auteurId  Int
  auteur    User       @relation(fields: [auteurId], references: [id], onDelete: Cascade)

  // Relation 1-N : un quiz contient plusieurs questions
  questions Question[]

  // Relation N-N implicite : un quiz a plusieurs tags et inversement
  tags      Tag[]
}

model Question {
  id           Int    @id @default(autoincrement())
  enonce       String
  bonneReponse String
  points       Int    @default(1)
  quizId       Int
  quiz         Quiz   @relation(fields: [quizId], references: [id], onDelete: Cascade)
}

model Tag {
  id      Int    @id @default(autoincrement())
  nom     String @unique
  quizzes Quiz[]
}
```

### Appliquer les migrations et générer le client

```bash
# Crée le fichier de migration SQL, l'applique à PostgreSQL et génère @prisma/client
npx prisma migrate dev --name init_eduquiz

# Ouvrir l'interface graphique Prisma Studio pour explorer tes données
npx prisma studio
```

---

## 3. CRUD 100 % typé, `include`, `select` et Transactions avec Prisma

Chaque requête Prisma infère automatiquement le **type exact** de l'objet retourné, en incluant uniquement les champs ou relations demandés !

```typescript
import { PrismaClient, Role } from "@prisma/client";

// Instance singleton pour éviter d'épuiser les connexions
export const prisma = new PrismaClient();

// 1. CREATE : créer un utilisateur + un quiz + ses questions + tags en une seule requête !
async function creerQuizComplet() {
  const quiz = await prisma.quiz.create({
    data: {
      titre: "TypeScript & SQL",
      publie: true,
      auteur: {
        create: {
          pseudo: "aubin",
          email: "aubin@eduquiz.fr",
          role: Role.ADMIN,
        },
      },
      questions: {
        create: [
          { enonce: "Quel mot-clé évite le type any ?", bonneReponse: "unknown", points: 2 },
          { enonce: "Quelle clause SQL filtre les groupes ?", bonneReponse: "HAVING", points: 2 },
        ],
      },
      tags: {
        connectOrCreate: [
          { where: { nom: "TypeScript" }, create: { nom: "TypeScript" } },
          { where: { nom: "SQL" }, create: { nom: "SQL" } },
        ],
      },
    },
    include: {
      questions: true,
      tags: true,
    },
  });

  // TypeScript connaît quiz.questions[0].enonce et quiz.tags[0].nom !
  return quiz;
}

// 2. READ : findMany avec filtres, tri et select (ne ramène que les colonnes utiles)
async function listerQuizPublies() {
  return prisma.quiz.findMany({
    where: { publie: true },
    orderBy: { id: "desc" },
    select: {
      id: true,
      titre: true,
      auteur: {
        select: { pseudo: true },
      },
      _count: {
        select: { questions: true },
      },
    },
  });
}

// 3. UPDATE et DELETE
async function publierQuiz(quizId: number) {
  return prisma.quiz.update({
    where: { id: quizId },
    data: { publie: true },
  });
}

async function supprimerQuiz(quizId: number) {
  return prisma.quiz.delete({
    where: { id: quizId },
  });
}

// 4. TRANSACTION ATOMIQUE : tout passe ou tout est annulé (ROLLBACK)
async function transfererEtArchiverQuiz(ancienAuteurId: number, nouvelAuteurId: number) {
  const [nbMisAJour, nouvelAuteur] = await prisma.$transaction([
    prisma.quiz.updateMany({
      where: { auteurId: ancienAuteurId },
      data: { auteurId: nouvelAuteurId, publie: false },
    }),
    prisma.user.update({
      where: { id: nouvelAuteurId },
      data: { role: Role.ADMIN },
    }),
  ]);

  return { nbQuizTransferes: nbMisAJour.count, nouveauResponsable: nouvelAuteur.pseudo };
}
```

> [!tip] Bonne pratique
> Préfère **`select`** à `include` sur les tables sensibles (comme `User`) afin de ne jamais renvoyer accidentellement un hash de mot de passe ou un email privé dans ta réponse JSON. Et utilise **Prisma** pour 95 % du CRUD quotidien, tout en gardant la possibilité d'exécuter une requête SQL complexe optimisée (`prisma.$queryRaw` ou `pg`) quand c'est nécessaire.

---

## 🔗 Liens connexes

- [[00 - Index TypeScript|Index TypeScript]]
- [[00 - Index SQL|Index SQL]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]]
- [[TS - Concepts Avancés, Décorateurs, Architecture et Tests]]

> [!nav] Continuer la lecture
> [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)|← Async, Fetch & API]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[TS - Concepts Avancés, Décorateurs, Architecture et Tests|Concepts Avancés & Tests →]]
