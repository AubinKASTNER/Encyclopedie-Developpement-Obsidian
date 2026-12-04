---
langage: YAML
categorie: DevOps & Frameworks
niveau: Intermédiaire
tags:
  - yaml
  - ancres
  - alias
  - dry
  - multi-documents
  - bts-sio
projets_bts:
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index YAML|Index YAML]] [[00 - Index par Catégorie|Catégories]] · [[02 - YAML - Pièges|← Pièges]] [[04 - YAML - Cas Réels|Cas Réels →]]

# 🔗 YAML — Ancres, Alias, Fusion et Multi-Documents

> [!info] Pourquoi du comment
> Dans un vrai projet, les fichiers de configuration répètent souvent les mêmes blocs (variables d'environnement, options de logs, limites mémoire entre 5 services Docker). YAML intègre un mécanisme natif de **réutilisation DRY** (*Don't Repeat Yourself*) grâce aux **ancres**, **alias** et **clés de fusion**, ainsi que le support de **multi-documents** dans un seul fichier.

---

## 1. Ancres (`&`), Alias (`*`) et Fusion (`<<:`)

- **`&nom_ancre`** pose une étiquette sur un nœud (scalaire, liste ou dictionnaire).
- **`*nom_ancre`** réinjecte intégralement ce nœud ailleurs dans le fichier.
- **`<<: *nom_ancre`** fusionne les clés d'un dictionnaire ancré dans un autre dictionnaire, tout en te permettant de **surcharger** certaines clés localement.

Dans Docker Compose, on utilise souvent un bloc racine préfixé par `x-` (*extension field*), ignoré par Docker mais parfait pour héberger des ancres partagées :

```yaml
# Extension Docker Compose servant de modèle réutilisable
x-common-logging: &default-logging
  driver: "json-file"
  options:
    max-size: "10m"
    max-file: "3"

x-php-env: &php-env
  APP_ENV: dev
  TZ: Europe/Paris

services:
  app:
    image: php:8.4-fpm-alpine
    logging: *default-logging        # Alias direct : copie exacte du bloc
    environment:
      <<: *php-env                   # Fusion : récupère APP_ENV et TZ
      APP_DEBUG: "1"                 # Ajoute une clé spécifique

  worker:
    image: php:8.4-cli-alpine
    logging: *default-logging
    environment:
      <<: *php-env
      APP_ENV: prod                  # Surcharge APP_ENV localement !
```

---

## 2. Multi-documents dans un seul fichier (`---` et `...`)

Un même fichier `.yaml` peut contenir plusieurs documents indépendants séparés par **`---`** (début de document) et éventuellement clos par **`...`** (fin explicite). C'est la norme dans **Kubernetes** pour regrouper un `Deployment` et son `Service` dans un seul manifeste.

```yaml
---
# Premier document : configuration de développement
environnement: dev
debug: true
---
# Second document : configuration de production
environnement: prod
debug: false
...
```

---

> [!nav] Continuer la lecture
> [[02 - YAML - Pièges|← Pièges]] [[00 - Index YAML|Index YAML]] [[00 - Accueil|Accueil]] [[04 - YAML - Cas Réels|Cas Réels →]]
