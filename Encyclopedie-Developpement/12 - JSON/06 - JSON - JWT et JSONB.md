---
langage: JSON
categorie: Avancé & Architecture
niveau: Avancé
tags:
  - json
  - jwt
  - jsonb
  - postgresql
  - securite
projets_bts:
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JSON|Index JSON]] [[00 - Index par Catégorie|Catégories]] · [[05 - JSON - JSON Schema|← JSON Schema]] [[00 - Index YAML|YAML →]]

# 🔐 JSON — JWT et Stockage BDD (JSONB)

> [!info] Pourquoi du comment
> JSON est aussi au cœur de deux piliers des architectures modernes : **l'authentification sans état** via les jetons signés **JWT** et le **stockage hybride relationnel/semi-structuré** à haute performance avec **`JSONB`** dans PostgreSQL.

---

## 1. JWT (JSON Web Token) : authentification stateless

Un **JWT** (RFC 7519) est un jeton compact transmis dans l'en-tête HTTP `Authorization: Bearer <token>` pour prouver l'identité d'un utilisateur sans consulter de session serveur à chaque requête.

Il se compose de **3 parties séparées par un point (`.`)**, encodées en **Base64URL** :

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI0MiIsInJvbGVzIjpbIlJPTEVfVVNFUiJdLCJleHAiOjE3OTYxMjQwMDB9.SignatureCryptographiqueHMAC
\______________ Header ______________/ \_________________________ Payload _________________________/ \__________ Signature __________/
```

1. **Header** : algorithme de signature (`HS256`, `RS256`, `EdDSA`) et type (`JWT`).
2. **Payload** (*claims*) : identifiant utilisateur (`sub`), rôles, date d'émission (`iat`) et d'expiration (`exp`).
3. **Signature** : empreinte cryptographique calculée avec une clé secrète (HMAC) ou privée (RSA/ECDSA) sur `Header.Payload`, garantissant que le jeton n'a pas été altéré.

```json
// Payload décodé (LISIBLE PAR N'IMPORTE QUI !)
{
  "sub": "42",
  "email": "aubin@example.com",
  "roles": ["ROLE_USER"],
  "iat": 1796120400,
  "exp": 1796124000
}
```

> [!warning] Point de vigilance critique : Base64URL n'est PAS du chiffrement !
> Un JWT est **signé** (infalsifiable), mais **pas chiffré** : n'importe qui peut décoder le *Payload* en une seconde (sur `jwt.io` ou via `base64 -d`).
> - **Ne stocke JAMAIS** de mot de passe, numéro de carte bancaire ou donnée secrète dans le payload.
> - Vérifie toujours la signature et l'algorithme côté serveur (refuse `alg: "none"` !).
> - Donne une durée de vie courte (`exp` de 15 minutes) couplée à un *refresh token* sécurisé.

---

## 2. Stockage en Base de Données : `JSON` vs `JSONB` (PostgreSQL)

Les SGBD relationnels modernes permettent de combiner la rigueur des tables SQL avec la souplesse de JSON pour des colonnes semi-structurées (préférences utilisateur, métadonnées d'événement, caractéristiques variables d'un catalogue).

| Critère | `JSON` (MySQL / PostgreSQL) | **`JSONB`** (PostgreSQL — recommandé) |
| :--- | :--- | :--- |
| **Stockage interne** | Texte brut (conserve espaces et doublons de clés) | **Binaire décomposé** (clés dédupliquées, triées) |
| **Vitesse d'écriture** | Légèrement plus rapide | Très rapide (conversion binaire à l'insertion) |
| **Vitesse de lecture** | Doit re-parser le texte à chaque requête | **Instantanée** (déjà parsé) |
| **Indexation** | Colonnes générées nécessaires | **Index GIN natif** sur toute la structure |

> [!example] Dans tes projets BTS
> Dans `SymfonyProject/my_project/compose.yaml`, ton environnement tourne justement sur **PostgreSQL 16** (`postgres:16-alpine`). Avec Doctrine ORM, un champ `#[ORM\Column(type: 'json', options: ['jsonb' => true])]` exploite directement la puissance de `JSONB` !

```sql
-- Création d'une table avec colonne JSONB
CREATE TABLE evenements (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(120) NOT NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb
);

-- Index GIN pour accélérer les recherches d'inclusion (@>)
CREATE INDEX idx_evenements_metadata ON evenements USING GIN (metadata);

-- Insertion d'un document JSONB
INSERT INTO evenements (nom, metadata) VALUES
('Séance Coaching', '{"coach": "Aubin", "niveau": "intermediaire", "tags": ["cardio", "force"], "tarif": 45}');

-- -> renvoie du JSONB ; ->> renvoie du TEXTE utilisable en SQL
SELECT
    nom,
    metadata->>'coach' AS coach,
    (metadata->>'tarif')::INT AS tarif
FROM evenements
WHERE metadata @> '{"tags": ["cardio"]}'::jsonb; -- utilise l'index GIN !
```

> [!warning] Ne tombe pas dans l'anti-pattern « tout en JSONB »
> Stocke toujours dans de vraies **colonnes SQL typées** (avec clés étrangères et contraintes `NOT NULL`/`UNIQUE`) tes données métier centrales (utilisateurs, commandes, montants, dates clés). Réserve `JSONB` aux attributs réellement dynamiques ou polymorphes.

---

> [!nav] Continuer la lecture
> [[05 - JSON - JSON Schema|← JSON Schema]] [[00 - Index JSON|Index JSON]] [[00 - Accueil|Accueil]] [[00 - Index YAML|YAML →]]
