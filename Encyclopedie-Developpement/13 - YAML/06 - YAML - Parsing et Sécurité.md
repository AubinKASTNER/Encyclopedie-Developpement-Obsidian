---
langage: YAML
categorie: Avancé & Sécurité
niveau: Avancé
tags:
  - yaml
  - securite
  - rce
  - parsing
  - cwe-502
projets_bts:
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index YAML|Index YAML]] [[00 - Index par Catégorie|Catégories]] · [[05 - YAML - DevOps|← DevOps]] [[00 - Index XML|XML →]]

# 🛡️ YAML — Parsing et Sécurité (RCE)

> [!info] Pourquoi du comment
> Parser du YAML provenant d'une source non fiable comporte un **risque critique d'exécution de code arbitraire (RCE)** si l'on utilise la mauvaise fonction, ainsi qu'un risque de déni de service par explosion mémoire (bombe à alias).

---

## 1. Sécurité critique : la faille RCE de `yaml.load()`

> [!warning] Vulnérabilité critique (CWE-502 — Désérialisation non sécurisée)
> Contrairement à JSON, YAML autorise des **balises de type** (`!!tag`) permettant d'instancier des classes arbitraires du langage hôte. En Python (`PyYAML`), appeler `yaml.load(contenu, Loader=yaml.UnsafeLoader)` (ou l'ancien `yaml.load(contenu)` sans `Loader`) sur un texte contrôlé par un utilisateur permet une **RCE (*Remote Code Execution*) immédiate** !

Voici un payload malveillant qui exécute une commande système à la simple lecture du fichier :

```yaml
# Payload malveillant exploitant PyYAML non sécurisé
!!python/object/apply:os.system
args: ["id > /tmp/pwned.txt"]
```

---

## 2. Parsing sécurisé en Python (`PyYAML`)

Utilise **toujours** `yaml.safe_load()` (ou `yaml.safe_load_all()` pour les multi-documents), qui n'autorise que les types YAML standards et rejette toute balise `!!python/...`.

```python
import yaml
from pathlib import Path

# ❌ VULNÉRABLE : exécute du code arbitraire !
# data = yaml.load(texte_utilisateur, Loader=yaml.UnsafeLoader)

# ✅ SÉCURISÉ : n'accepte que les types de données simples
chemin = Path("compose.yaml")
try:
    with chemin.open("r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    print("Services :", list(config.get("services", {}).keys()))
except yaml.YAMLError as err:
    print(f"Erreur YAML : {err}")
```

---

## 3. Parsing sécurisé en Go (`gopkg.in/yaml.v3`)

Go désérialise dans des `struct` fortement typées, ce qui rend la lecture sûre et prévisible par conception :

```go
package main

import (
	"fmt"
	"gopkg.in/yaml.v3"
)

type ServiceConfig struct {
	Image string   `yaml:"image"`
	Ports []string `yaml:"ports"`
}

func main() {
	raw := []byte("image: postgres:16-alpine\nports:\n  - \"5432\"\n")
	var svc ServiceConfig
	if err := yaml.Unmarshal(raw, &svc); err != nil {
		panic(err)
	}
	fmt.Printf("Image=%s Ports=%v\n", svc.Image, svc.Ports)
}
```

---

## 4. Parsing sécurisé en JavaScript / Node.js (`js-yaml` v4+)

Depuis la version 4 de **`js-yaml`**, `yaml.load()` est **sécurisé par défaut** (il correspond à l'ancien `safeLoad` et bloque les fonctions JS). En revanche, ne passe jamais de schéma permissif permettant des types exécutables sur une entrée utilisateur.

```javascript
import fs from "node:fs";
import yaml from "js-yaml";

try {
  const contenu = fs.readFileSync("compose.yaml", "utf8");
  const doc = yaml.load(contenu); // Sécurisé par défaut dans js-yaml v4+
  console.log(Object.keys(doc.services));
} catch (err) {
  console.error("YAML invalide :", err.message);
}
```

> [!tip] Bonne pratique : attention aussi au *Billion Laughs* (bombe à alias)
> Comme en XML (entités), un attaquant peut abuser des ancres/alias YAML imbriqués pour faire exploser la RAM lors du parsing (DoS). Limite toujours la taille des fichiers YAML acceptés côté API et utilise des bibliothèques à jour qui plafonnent l'expansion d'alias.

---

> [!nav] Continuer la lecture
> [[05 - YAML - DevOps|← DevOps]] [[00 - Index YAML|Index YAML]] [[00 - Accueil|Accueil]] [[00 - Index XML|XML →]]
