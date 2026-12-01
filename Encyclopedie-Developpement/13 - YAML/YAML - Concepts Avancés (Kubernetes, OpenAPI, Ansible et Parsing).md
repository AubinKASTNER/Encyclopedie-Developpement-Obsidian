---
langage: YAML
categorie: Avancé & Sécurité
niveau: Avancé
tags:
  - yaml
  - kubernetes
  - openapi
  - ansible
  - securite
  - rce
  - parsing
projets_bts:
  - SymfonyProject
  - AP-PHP
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index YAML|Index YAML]] [[00 - Index par Catégorie|Catégories]] · [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)|← Ancres & Cas Réels]] [[00 - Index XML|XML →]]

# 🛡️ YAML — Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)

> [!info] Pourquoi du comment
> Au-delà de Docker Compose et Symfony, YAML est le socle déclaratif de l'infrastructure cloud moderne (**Infrastructure as Code**) : on y décrit l'état désiré d'un cluster **Kubernetes**, le contrat complet d'une API **OpenAPI** ou le déploiement automatisé de serveurs avec **Ansible**. Mais attention : parser du YAML non fiable comporte un **risque critique d'exécution de code arbitraire (RCE)** si l'on utilise la mauvaise fonction !

---

## 1. Kubernetes : orchestrer des conteneurs en YAML

Dans **Kubernetes (K8s)**, chaque ressource est un objet YAML possédant 4 champs racines obligatoires : `apiVersion`, `kind`, `metadata` et `spec`. Un même fichier regroupe souvent le **`Deployment`** (les réplicas applicatifs) et le **`Service`** (l'exposition réseau), séparés par `---`.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-coach-sportif
  labels:
    app: coach-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: coach-api
  template:
    metadata:
      labels:
        app: coach-api
    spec:
      containers:
        - name: api
          image: ghcr.io/aubin/coach-api:1.2.0
          ports:
            - containerPort: 8080
          resources:
            requests:
              cpu: "100m"
              memory: "128Mi"
            limits:
              cpu: "500m"
              memory: "256Mi"
---
apiVersion: v1
kind: Service
metadata:
  name: api-coach-service
spec:
  type: ClusterIP
  selector:
    app: coach-api
  ports:
    - port: 80
      targetPort: 8080
```

---

## 2. OpenAPI 3.1 (Swagger) : documenter et générer une API

**OpenAPI** décrit en YAML (ou JSON) chaque route, paramètre, corps de requête et code de réponse d'une API REST. À partir de ce fichier unique, tu peux générer automatiquement une documentation interactive **Swagger UI**, des tests et même des clients TypeScript/C#/Go !

```yaml
openapi: 3.1.0
info:
  title: API Agenda Coach Sportif
  version: "1.0.0"
paths:
  /api/v1/rendez-vous:
    get:
      summary: Lister les rendez-vous
      responses:
        "200":
          description: Liste des rendez-vous au format JSON
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: "#/components/schemas/RendezVous"
components:
  schemas:
    RendezVous:
      type: object
      required: [nom, email, date, heure]
      properties:
        nom: { type: string }
        email: { type: string, format: email }
        date: { type: string, format: date }
        heure: { type: string, example: "09:00" }
```

---

## 3. Ansible : automatiser l'administration système

Un **playbook Ansible** décrit en YAML une suite de tâches **idempotentes** (exécuter le playbook 1 fois ou 10 fois aboutit exactement au même état serveur) déployées en SSH sans agent :

```yaml
- name: Configurer les serveurs web Debian
  hosts: webservers
  become: true
  tasks:
    - name: Installer Nginx et PHP 8.4
      ansible.builtin.apt:
        name: [nginx, php8.4-fpm]
        state: present
        update_cache: true

    - name: Vérifier que Nginx est démarré et activé au boot
      ansible.builtin.service:
        name: nginx
        state: started
        enabled: true
```

---

## 4. Validation et qualité : `yamllint` et JSON Schema

Une simple erreur de 2 espaces dans un workflow CI ou un manifeste K8s peut bloquer un déploiement. Deux outils garantissent la fiabilité de tes fichiers YAML :

1. **`yamllint`** (en CLI et dans la CI) : détecte l'indentation incohérente, les clés dupliquées, les tabulations, les lignes trop longues et les booléens ambigus (`truthy` : `yes`/`no`/`on`/`off`).
2. **Extension VS Code *YAML* (Red Hat)** : associe automatiquement chaque fichier (`compose.yaml`, `.github/workflows/*.yml`, OpenAPI) à son **JSON Schema** (via SchemaStore) pour offrir autocomplétion et validation en direct. Tu peux aussi lier manuellement un schéma en tête de fichier :

```yaml
# yaml-language-server: $schema=https://json.schemastore.org/github-workflow.json
name: CI
```

```bash
# Valider tous les fichiers YAML d'un dépôt en une commande
yamllint .github/workflows/ compose.yaml config/packages/
```

---

## 5. Sécurité critique : la faille RCE de `yaml.load()`

> [!warning] Vulnérabilité critique (CWE-502 — Désérialisation non sécurisée)
> Contrairement à JSON, YAML autorise des **balises de type** (`!!tag`) permettant d'instancier des classes arbitraires du langage hôte. En Python (`PyYAML`), appeler `yaml.load(contenu, Loader=yaml.UnsafeLoader)` (ou l'ancien `yaml.load(contenu)` sans `Loader`) sur un texte contrôlé par un utilisateur permet une **RCE (*Remote Code Execution*) immédiate** !

Voici un payload malveillant qui exécute une commande système à la simple lecture du fichier :

```yaml
# Payload malveillant exploitant PyYAML non sécurisé
!!python/object/apply:os.system
args: ["id > /tmp/pwned.txt"]
```

### Parsing sécurisé en Python (`PyYAML`)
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

### Parsing sécurisé en Go (`gopkg.in/yaml.v3`)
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

### Parsing sécurisé en JavaScript / Node.js (`js-yaml` v4+)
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

## Liens connexes

- [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)]] — Ancres DRY et fichiers réels BTS
- [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)]] — Valider YAML et JSON via JSON Schema
- [[XML - Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)]] — Comparer la faille `yaml.load` avec la faille XXE en XML
- [[00 - Index XML|Index XML]] · [[00 - Index Python|Index Python]] · [[00 - Index Go|Index Go]]

> [!nav] Continuer la lecture
> [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)|← Ancres & Cas Réels]] [[00 - Index YAML|Index YAML]] [[00 - Accueil|Accueil]] [[00 - Index XML|XML →]]
