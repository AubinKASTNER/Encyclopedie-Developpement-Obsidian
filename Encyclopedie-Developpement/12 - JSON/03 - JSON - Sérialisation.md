---
langage: JSON
categorie: API & Sérialisation
niveau: Intermédiaire
tags:
  - json
  - serialisation
  - multi-langages
  - bts-sio
projets_bts:
  - AgendaCoachSportif
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JSON|Index JSON]] [[00 - Index par Catégorie|Catégories]] · [[02 - JSON - Outils|← Outils]] [[04 - JSON - API REST|API REST →]]

# 🔄 JSON — Sérialisation Multi-Langages

> [!info] Pourquoi du comment
> **Sérialiser** consiste à transformer une structure mémoire (objet, dictionnaire, struct) en texte JSON pour la stocker ou l'envoyer sur le réseau. **Désérialiser** effectue l'opération inverse. C'est ce mécanisme qui permet à un front-end TypeScript, un back-end PHP/Symfony, un microservice Go et un script Python de dialoguer sans effort.

---

## 1. Python (`json`)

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

---

## 2. PHP (`json_encode` / `json_decode`)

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

---

## 3. JavaScript / TypeScript (`JSON.parse` / `JSON.stringify`)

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

---

## 4. C# (`System.Text.Json`)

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

---

## 5. Go (`encoding/json` et struct tags)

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

---

## 6. Rust (`serde` et `serde_json`)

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

> [!nav] Continuer la lecture
> [[02 - JSON - Outils|← Outils]] [[00 - Index JSON|Index JSON]] [[00 - Accueil|Accueil]] [[04 - JSON - API REST|API REST →]]
