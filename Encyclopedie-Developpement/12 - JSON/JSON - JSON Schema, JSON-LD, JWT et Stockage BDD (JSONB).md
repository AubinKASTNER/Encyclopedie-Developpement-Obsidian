---
langage: JSON
categorie: Avancé & Architecture
niveau: Avancé
tags:
  - json
  - json-schema
  - json-ld
  - jwt
  - ndjson
  - jsonpath
  - jsonb
  - postgresql
  - securite
projets_bts:
  - AgendaCoachSportif
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JSON|Index JSON]] [[00 - Index par Catégorie|Catégories]] · [[JSON - Sérialisation Multi-Langages et API REST|← Sérialisation & API REST]] [[00 - Index YAML|YAML →]]

# 🚀 JSON — JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)

> [!info] Pourquoi du comment
> Au-delà du simple transfert de données, tout un écosystème professionnel s'est bâti sur JSON : **valider** des contrats de données (JSON Schema), **authentifier** sans état (JWT), **enrichir le SEO** (JSON-LD), **traiter des milliards de logs** en flux continu (NDJSON) et **interroger du semi-structuré** à la vitesse d'un index SQL (`JSONB` PostgreSQL).

---

## 1. JSON Schema : valider automatiquement un document

JSON n'impose aucun typage de structure par défaut. **JSON Schema** (lui-même écrit en JSON) permet de définir un **contrat strict** : champs obligatoires, types, formats (`email`, `date`), intervalles numériques, expressions régulières et valeurs autorisées (`enum`).

Il est utilisé partout : validation d'API, spécifications **OpenAPI 3.1**, autocomplétion dans VS Code (`composer.json`, `package.json`, `compose.yaml`).

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "RendezVous",
  "type": "object",
  "required": ["nom", "email", "date", "heure"],
  "additionalProperties": false,
  "properties": {
    "nom": {
      "type": "string",
      "minLength": 2,
      "maxLength": 80
    },
    "email": {
      "type": "string",
      "format": "email"
    },
    "date": {
      "type": "string",
      "format": "date"
    },
    "heure": {
      "type": "string",
      "pattern": "^([01]\\d|2[0-3]):[0-5]\\d$"
    },
    "dureeMinutes": {
      "type": "integer",
      "minimum": 15,
      "maximum": 180,
      "default": 60
    },
    "statut": {
      "type": "string",
      "enum": ["planifie", "confirme", "annule"]
    }
  }
}
```

> [!tip] Bonne pratique : `additionalProperties: false`
> Ajouter `"additionalProperties": false` empêche un attaquant (ou une faute de frappe du client comme `"emial"`) d'injecter des champs inattendus dans ton payload JSON.

---

## 2. JSON-LD (Linked Data) : le web sémantique et le SEO

**JSON-LD** ajoute un contexte sémantique (`@context`, `@type`) à un objet JSON standard afin que les moteurs de recherche (Google) et les API hypermédia (Symfony **API Platform** / Hydra) comprennent le **sens** des données.

Dans une page HTML, il s'intègre via une balise `<script type="application/ld+json">` pour générer des résultats enrichis (*rich snippets*) :

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Coach Sportif Strasbourg",
  "email": "contact@coachsportif.fr",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Strasbourg",
    "postalCode": "67000",
    "addressCountry": "FR"
  }
}
```

---

## 3. JWT (JSON Web Token) : authentification stateless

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

## 4. NDJSON (JSON Lines) & JSONPath

### NDJSON / JSON Lines (`.ndjson`, `.jsonl`)
Un fichier JSON classique de 5 Go oblige souvent à charger tout l'arbre en mémoire pour le parser. **NDJSON** (*Newline Delimited JSON*) contourne ce problème : **chaque ligne est un objet JSON indépendant**, sans tableau englobant ni virgule finale.

```json
{"ts":"2026-11-30T21:00:01Z","level":"INFO","route":"/api/rdv","status":200}
{"ts":"2026-11-30T21:00:02Z","level":"WARN","route":"/api/login","status":401}
{"ts":"2026-11-30T21:00:05Z","level":"ERROR","route":"/api/pay","status":500}
```

C'est le format roi pour les **logs structurés**, les pipelines Big Data et les exports/imports en streaming ligne par ligne (compatible `grep`, `tail -f`, Elasticsearch et `jq`).

### JSONPath : interroger un document JSON
À l'image de XPath pour XML (voir [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)]]), **JSONPath** (RFC 9535) extrait précisément des valeurs dans une arborescence JSON :

| Expression JSONPath | Signification |
| :--- | :--- |
| `$.clients[*].email` | Tous les e-mails de tous les clients |
| `$.clients[0].nom` | Le nom du premier client |
| `$..email` | Tous les champs `email` à n'importe quelle profondeur |
| `$.produits[?(@.prix < 50)].nom` | Les noms des produits coûtant moins de 50 € |

---

## 5. Stockage en Base de Données : `JSON` vs `JSONB` (PostgreSQL)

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

## Liens connexes

- [[JSON - Sérialisation Multi-Langages et API REST]] — Sérialisation multi-langages et API REST
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]] — Bonnes pratiques de sécurité applicative
- [[00 - Index SQL|Index SQL]] — Modélisation relationnelle, index et requêtes SQL
- [[00 - Index YAML|Index YAML]] — Découvrir YAML, sur-ensemble de JSON

> [!nav] Continuer la lecture
> [[JSON - Sérialisation Multi-Langages et API REST|← Sérialisation & API REST]] [[00 - Index JSON|Index JSON]] [[00 - Accueil|Accueil]] [[00 - Index YAML|YAML →]]
