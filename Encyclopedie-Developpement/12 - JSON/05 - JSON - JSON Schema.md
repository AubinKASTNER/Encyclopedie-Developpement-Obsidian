---
langage: JSON
categorie: Avancé & Architecture
niveau: Avancé
tags:
  - json
  - json-schema
  - json-ld
  - ndjson
  - jsonpath
projets_bts:
  - AgendaCoachSportif
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JSON|Index JSON]] [[00 - Index par Catégorie|Catégories]] · [[04 - JSON - API REST|← API REST]] [[06 - JSON - JWT et JSONB|JWT et JSONB →]]

# 📐 JSON — JSON Schema, JSON-LD, NDJSON et JSONPath

> [!info] Pourquoi du comment
> Au-delà du simple transfert de données, JSON dispose de standards spécialisés pour **valider** des contrats stricts (JSON Schema), **enrichir le SEO** et le web sémantique (JSON-LD), **traiter des milliards de logs** en flux continu (NDJSON) et **interroger** des arborescences complexes (JSONPath).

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

## 3. NDJSON (JSON Lines) & JSONPath

### NDJSON / JSON Lines (`.ndjson`, `.jsonl`)
Un fichier JSON classique de 5 Go oblige souvent à charger tout l'arbre en mémoire pour le parser. **NDJSON** (*Newline Delimited JSON*) contourne ce problème : **chaque ligne est un objet JSON indépendant**, sans tableau englobant ni virgule finale.

```json
{"ts":"2026-11-30T21:00:01Z","level":"INFO","route":"/api/rdv","status":200}
{"ts":"2026-11-30T21:00:02Z","level":"WARN","route":"/api/login","status":401}
{"ts":"2026-11-30T21:00:05Z","level":"ERROR","route":"/api/pay","status":500}
```

C'est le format roi pour les **logs structurés**, les pipelines Big Data et les exports/imports en streaming ligne par ligne (compatible `grep`, `tail -f`, Elasticsearch et `jq`).

### JSONPath : interroger un document JSON
À l'image de XPath pour XML (voir [[04 - XML - XPath et XSLT]]), **JSONPath** (RFC 9535) extrait précisément des valeurs dans une arborescence JSON :

| Expression JSONPath | Signification |
| :--- | :--- |
| `$.clients[*].email` | Tous les e-mails de tous les clients |
| `$.clients[0].nom` | Le nom du premier client |
| `$..email` | Tous les champs `email` à n'importe quelle profondeur |
| `$.produits[?(@.prix < 50)].nom` | Les noms des produits coûtant moins de 50 € |

---

> [!nav] Continuer la lecture
> [[04 - JSON - API REST|← API REST]] [[00 - Index JSON|Index JSON]] [[00 - Accueil|Accueil]] [[06 - JSON - JWT et JSONB|JWT et JSONB →]]
