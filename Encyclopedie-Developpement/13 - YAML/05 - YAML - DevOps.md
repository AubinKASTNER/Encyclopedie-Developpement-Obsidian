---
langage: YAML
categorie: Avancé & Sécurité
niveau: Avancé
tags:
  - yaml
  - kubernetes
  - openapi
  - ansible
  - yamllint
  - devops
projets_bts:
  - SymfonyProject
  - AP-PHP
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index YAML|Index YAML]] [[00 - Index par Catégorie|Catégories]] · [[04 - YAML - Cas Réels|← Cas Réels]] [[06 - YAML - Parsing et Sécurité|Parsing et Sécurité →]]

# 🚀 YAML — DevOps (Kubernetes, OpenAPI, Ansible et Linting)

> [!info] Pourquoi du comment
> Au-delà de Docker Compose et Symfony, YAML est le socle déclaratif de l'infrastructure cloud moderne (**Infrastructure as Code**) : on y décrit l'état désiré d'un cluster **Kubernetes**, le contrat complet d'une API **OpenAPI** ou le déploiement automatisé de serveurs avec **Ansible**.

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

> [!nav] Continuer la lecture
> [[04 - YAML - Cas Réels|← Cas Réels]] [[00 - Index YAML|Index YAML]] [[00 - Accueil|Accueil]] [[06 - YAML - Parsing et Sécurité|Parsing et Sécurité →]]
