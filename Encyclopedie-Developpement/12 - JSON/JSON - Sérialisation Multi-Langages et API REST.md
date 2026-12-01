---
langage: JSON
categorie: API & Sérialisation
niveau: Intermédiaire
tags:
  - json
  - serialisation
  - api-rest
  - http
  - multi-langages
  - bts-sio
projets_bts:
  - AgendaCoachSportif
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JSON|Index JSON]] [[00 - Index par Catégorie|Catégories]] · [[JSON - Syntaxe, Types, Bonnes Pratiques et Outils|← Syntaxe & Outils]] [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)|JSON Schema, JWT & JSONB →]]

# 🔌 JSON — Sérialisation Multi-Langages et API REST

> [!info] Pourquoi du comment
> **Sérialiser** consiste à transformer une structure mémoire (objet, dictionnaire, struct) en texte JSON pour la stocker ou l'envoyer sur le réseau. **Désérialiser** effectue l'opération inverse. C'est ce mécanisme qui permet à un front-end TypeScript, un back-end PHP/Symfony, un microservice Go et un script Python de dialoguer sans effort.

---

## 1. Lire et écrire du JSON dans 6 langages

### Python (`json`)
En Python, `load`/`dump` travaillent avec un **fichier**, tandis que `loads`/`dumps` (avec un **`s`** pour *string*) travaillent avec une **chaîne**. Pense toujours à `ensure_ascii=False` pour conserver les accents français lisibles.

```python
import json
from pathlib import Path

rdv = [
    {"nom": "KASTNER", "email": "aubin@example.com", "date": "2026-11-30", "heure": "09:00"}
]

# Écriture dans un fichier (UTF-8 + accents préservés + indenté)
chemin = Path("rendez_vous.json")
with chemin.open("w", encoding="utf-8") as f:
    json.dump(rdv, f, ensure_ascii=False, indent=2)

# Lecture sécurisée depuis un fichier
try:
    with chemin.open("r", encoding="utf-8") as f:
        donnees = json.load(f)
except (FileNotFoundError, json.JSONDecodeError) as e:
    print(f"Impossible de charger le JSON : {e}")
    donnees = []
```

### PHP (`json_encode` / `json_decode`)
Par défaut en PHP, `json_decode()` renvoie un objet `stdClass` et échoue **silencieusement** en retournant `null`. Utilise toujours le paramètre `associative: true` (pour obtenir un tableau associatif) et le drapeau **`JSON_THROW_ON_ERROR`**.

```php
<?php
declare(strict_types=1);

$payload = [
    'id' => 42,
    'nom' => 'Étudiant SIO',
    'modules' => ['SLAM', 'Cyber'],
];

// Encodage propre : accents conservés + exceptions en cas d'erreur
$json = json_encode(
    $payload,
    JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT
);

// Décodage en tableau associatif sécurisé
try {
    $data = json_decode($json, associative: true, flags: JSON_THROW_ON_ERROR);
    echo $data['nom']; // "Étudiant SIO"
} catch (JsonException $e) {
    error_log('JSON invalide : ' . $e->getMessage());
}
```

### JavaScript / TypeScript (`JSON.parse` / `JSON.stringify`)
En JS/TS, JSON est natif. Encadre systématiquement `JSON.parse()` d'un bloc `try/catch` dès que la donnée provient du réseau ou du `localStorage`.

```typescript
interface RendezVous {
  nom: string;
  email: string;
  date: string;
  heure: string;
}

const rdv: RendezVous = {
  nom: "KASTNER",
  email: "aubin@example.com",
  date: "2026-11-30",
  heure: "09:00",
};

// Sérialisation indentée sur 2 espaces
const texteJson: string = JSON.stringify(rdv, null, 2);

// Désérialisation protégée
try {
  const recu = JSON.parse(texteJson) as RendezVous;
  console.log(recu.nom);
} catch (err) {
  console.error("Payload JSON corrompu :", err);
}
```

### C# (`System.Text.Json`)
Depuis .NET Core 3 / .NET 8+, **`System.Text.Json`** remplace avantageusement `Newtonsoft.Json` : il est intégré au framework, rapide et économe en mémoire.

```csharp
using System.Text.Json;
using System.Text.Json.Serialization;

public record ClientDto(
    int Id,
    [property: JsonPropertyName("nom_complet")] string NomComplet,
    bool Actif
);

var options = new JsonSerializerOptions
{
    WriteIndented = true,
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase
};

var client = new ClientDto(1, "Aubin Kastner", true);
string json = JsonSerializer.Serialize(client, options);
// {"id": 1, "nom_complet": "Aubin Kastner", "actif": true}

ClientDto? deserialise = JsonSerializer.Deserialize<ClientDto>(json, options);
```

### Go (`encoding/json` et struct tags)
En Go, seuls les champs **exportés** (commençant par une majuscule) sont sérialisés. Les *struct tags* `json:"..."` contrôlent le nom exact en JSON, l'omission des valeurs vides (`omitempty`) ou l'exclusion totale (`-`, indispensable pour un mot de passe !).

```go
package main

import (
	"encoding/json"
	"fmt"
)

type Utilisateur struct {
	ID         int    `json:"id"`
	Nom        string `json:"nom"`
	Telephone  string `json:"telephone,omitempty"` // omis si chaîne vide
	MotDePasse string `json:"-"`                   // JAMAIS sérialisé !
}

func main() {
	u := Utilisateur{ID: 7, Nom: "Aubin", MotDePasse: "secret123"}
	bytes, err := json.MarshalIndent(u, "", "  ")
	if err != nil {
		panic(err)
	}
	fmt.Println(string(bytes))
}
```

### Rust (`serde` et `serde_json`)
En Rust, l'écosystème standard repose sur les macros `#[derive(Serialize, Deserialize)]` de **`serde`**, offrant une sérialisation à la fois ultra-rapide et vérifiée à la compilation.

```rust
use serde::{Deserialize, Serialize};

#[derive(Serialize, Deserialize, Debug)]
struct RendezVous {
    nom: String,
    email: String,
    #[serde(rename = "date_rdv")]
    date: String,
}

fn main() -> Result<(), serde_json::Error> {
    let rdv = RendezVous {
        nom: "KASTNER".into(),
        email: "aubin@example.com".into(),
        date: "2026-11-30".into(),
    };
    let json = serde_json::to_string_pretty(&rdv)?;
    let parse: RendezVous = serde_json::from_str(&json)?;
    println!("{json}\nParsed: {parse:?}");
    Ok(())
}
```

---

## 2. Concevoir une API REST JSON propre

Une **API REST** expose des **ressources** (des noms au pluriel : `/api/v1/clients`, `/api/v1/rendez-vous`) manipulées via les verbes HTTP standards.

### Verbes HTTP et codes de statut essentiels

| Verbe | Action sur la ressource | Idempotent ? | Codes de succès courants |
| :--- | :--- | :--- | :--- |
| **`GET`** | Lire une ressource ou une collection | Oui | `200 OK` |
| **`POST`** | Créer une nouvelle ressource | Non | `201 Created` (+ en-tête `Location`) |
| **`PUT`** | Remplacer intégralement une ressource | Oui | `200 OK` ou `204 No Content` |
| **`PATCH`** | Modifier partiellement une ressource | Non/Oui* | `200 OK` |
| **`DELETE`** | Supprimer une ressource | Oui | `204 No Content` |

Les codes d'erreur à maîtriser absolument :
- **`400 Bad Request`** : syntaxe JSON invalide ou requête mal formée.
- **`401 Unauthorized`** : authentification absente, expirée ou invalide.
- **`403 Forbidden`** : utilisateur authentifié, mais sans les droits suffisants (RBAC).
- **`404 Not Found`** : ressource introuvable.
- **`422 Unprocessable Entity`** : JSON syntaxiquement valide, mais erreur de validation métier (ex. e-mail mal formé, date dans le passé).
- **`500 Internal Server Error`** : bug imprévu côté serveur (ne jamais exposer la *stack trace* en production !).

### En-têtes HTTP obligatoires

```text
POST /api/v1/rendez-vous HTTP/1.1
Host: api.coachsportif.fr
Accept: application/json
Content-Type: application/json; charset=utf-8
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

### Pagination cohérente pour les listes

Ne renvoie jamais une table entière sans limite : encapsule tes collections avec des métadonnées de pagination claires.

```json
{
  "data": [
    {
      "id": 12,
      "nom": "KASTNER",
      "date": "2026-11-30T09:00:00Z"
    }
  ],
  "meta": {
    "page": 1,
    "perPage": 20,
    "total": 84,
    "totalPages": 5
  },
  "links": {
    "self": "/api/v1/rendez-vous?page=1&perPage=20",
    "next": "/api/v1/rendez-vous?page=2&perPage=20"
  }
}
```

### Format d'erreur homogène (RFC 9457 — Problem Details)

Une bonne API renvoie toujours le même format d'erreur JSON afin que le front-end puisse l'afficher proprement. La norme **RFC 9457** (`application/problem+json`) est utilisée nativement par Symfony et ASP.NET Core :

```json
{
  "type": "https://api.coachsportif.fr/errors/validation",
  "title": "Erreur de validation",
  "status": 422,
  "detail": "Un ou plusieurs champs sont invalides.",
  "errors": {
    "email": ["L'adresse e-mail n'est pas valide."],
    "date": ["La date doit être postérieure à aujourd'hui."]
  }
}
```

> [!tip] Bonne pratique : cohérence des noms de champs
> Choisis une convention unique pour toute ton API — généralement **`camelCase`** (`dateCreation`, `estActif`) en JS/C#/Java/Symfony API Platform, ou **`snake_case`** (`date_creation`, `est_actif`) en Python/Ruby — et ne les mélange jamais dans un même endpoint.

> [!warning] Point de vigilance : `POST` vs sécurité des données exposées
> Ne renvoie jamais directement une entité ORM brute (Doctrine, Entity Framework) en JSON : tu risques d'exposer par accident des champs sensibles (`passwordHash`, `resetToken`) ou de déclencher une boucle infinie de références circulaires. Utilise toujours un **DTO** ou des **groupes de sérialisation** (`#[Groups(['user:read'])]` dans Symfony).

---

## Liens connexes

- [[JSON - Syntaxe, Types, Bonnes Pratiques et Outils]] — Syntaxe RFC 8259 et manipulation avec `jq`
- [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)]] — Valider les payloads, sécuriser avec JWT et stocker en JSONB
- [[PHP - Introduction à Symfony]] — Sérialisation et contrôleurs JSON dans ton projet Symfony
- [[00 - Index Go|Index Go]] · [[00 - Index Rust|Index Rust]] · [[00 - Index TypeScript|Index TypeScript]]

> [!nav] Continuer la lecture
> [[JSON - Syntaxe, Types, Bonnes Pratiques et Outils|← Syntaxe & Outils]] [[00 - Index JSON|Index JSON]] [[00 - Accueil|Accueil]] [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)|JSON Schema, JWT & JSONB →]]
