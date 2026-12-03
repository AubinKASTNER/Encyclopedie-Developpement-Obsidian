---
langage: YAML
categorie: DevOps & Frameworks
niveau: Intermédiaire
tags:
  - yaml
  - ancres
  - docker-compose
  - github-actions
  - symfony
  - ci-cd
  - bts-sio
projets_bts:
  - AP-PHP
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index YAML|Index YAML]] [[00 - Index par Catégorie|Catégories]] · [[YAML - Syntaxe, Types, Listes, Blocs et Pièges|← Syntaxe & Pièges]] [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)|Kubernetes, OpenAPI & Parsing →]]

# 🔗 YAML — Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)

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

## 3. Analyse de tes vrais fichiers YAML de BTS

> [!example] Dans tes projets BTS
> Tu as déjà mis en œuvre YAML dans trois cas d'usage professionnels réels : un **pipeline CI/CD GitHub Actions**, une **stack Docker Compose multi-fichiers** et une **configuration Symfony 8.1**.

### Cas réel n°1 : Pipeline CI/CD GitHub Actions (`AP-PHP`)
Extrait de ton fichier `AP-PHP/.github/workflows/doxygen.yml` (voir aussi [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]]) :

```yaml
name: Documentation Doxygen

on:
  push:
    branches: [main, dev, dev-ali, dev-aubin]
  pull_request:
    branches: [main, dev]
  workflow_dispatch:

permissions:
  contents: read

jobs:
  documentation:
    name: Générer la documentation HTML
    runs-on: ubuntu-24.04
    timeout-minutes: 10

    steps:
      - name: Récupérer le dépôt
        uses: actions/checkout@v7
        with:
          persist-credentials: false

      - name: Installer Doxygen et Graphviz
        run: |
          sudo apt-get update
          sudo apt-get install --no-install-recommends -y doxygen graphviz

      - name: Générer la documentation
        run: |
          doxygen Doxyfile
          test -s build/doxygen/html/index.html
```

Points remarquables de ce fichier :
1. **Principe du moindre privilège** : `permissions: contents: read` et `persist-credentials: false` durcissent la sécurité du pipeline.
2. **Sécurité anti-blocage** : `timeout-minutes: 10` évite qu'un job bloqué ne consomme tes minutes GitHub Actions.
3. **Blocs littéraux `run: |`** : enchaînent plusieurs commandes bash proprement.

### Cas réel n°2 : Docker Compose + Override (`SymfonyProject`)
Dans `SymfonyProject/my_project/`, Docker Compose fusionne automatiquement **`compose.yaml`** (socle commun) et **`compose.override.yaml`** (ajout dev uniquement : ports exposés + Mailpit).

Extrait de `SymfonyProject/my_project/compose.yaml` :

```yaml
services:
  database:
    image: postgres:${POSTGRES_VERSION:-16}-alpine
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-app}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-!ChangeMe!}
      POSTGRES_USER: ${POSTGRES_USER:-app}
    healthcheck:
      test: ["CMD", "pg_isready", "-d", "${POSTGRES_DB:-app}", "-U", "${POSTGRES_USER:-app}"]
      timeout: 5s
      retries: 5
      start_period: 60s
    volumes:
      - database_data:/var/lib/postgresql/data:rw

volumes:
  database_data:
```

Et sa surcharge locale `SymfonyProject/my_project/compose.override.yaml` :

```yaml
services:
  database:
    ports:
      - "5432"

  mailer:
    image: axllent/mailpit
    ports:
      - "1025"
      - "8025"
    environment:
      MP_SMTP_AUTH_ACCEPT_ANY: 1
      MP_SMTP_AUTH_ALLOW_INSECURE: 1
```

Points remarquables :
- **`${VAR:-defaut}`** : interpolation de variable d'environnement avec valeur par défaut (ici PostgreSQL `16`).
- **`healthcheck`** : vérifie que PostgreSQL accepte réellement les connexions (`pg_isready`) avant qu'un service dépendant ne démarre.
- **`volumes`** : persiste les données dans le volume nommé `database_data` entre deux `docker compose down/up`.
- **Séparation `compose.yaml` / `compose.override.yaml`** : les ports et l'outil de debug `mailpit` ne sont jamais exposés par erreur en production !

### Cas réel n°3 : Configuration Symfony (`doctrine.yaml` & `security.yaml`)
Dans `SymfonyProject/my_project/config/packages/doctrine.yaml`, Symfony exploite la hiérarchie YAML et ses sections conditionnelles par environnement (`when@test:`, `when@prod:`) :

```yaml
doctrine:
    dbal:
        url: '%env(resolve:DATABASE_URL)%'
        profiling_collect_backtrace: '%kernel.debug%'
    orm:
        validate_xml_mapping: true
        auto_mapping: true
        mappings:
            App:
                type: attribute
                dir: '%kernel.project_dir%/src/Entity'
                prefix: 'App\Entity'

when@test:
    doctrine:
        dbal:
            dbname_suffix: '_test%env(default::TEST_TOKEN)%'

when@prod:
    doctrine:
        orm:
            query_cache_driver:
                type: pool
                pool: doctrine.system_cache_pool
```

Et dans `SymfonyProject/my_project/config/packages/security.yaml`, tu configures les *password hashers* (avec coût réduit en `when@test:` pour des tests PHPUnit rapides !), les pare-feux (`firewalls`) et le contrôle d'accès par rôle (`access_control`).

> [!warning] Point de vigilance : jamais de secrets en clair dans YAML versionné
> Ne commite jamais un vrai mot de passe de production ou une clé API dans `compose.yaml`, `doctrine.yaml` ou `.github/workflows/*.yml`. Passe toujours par des variables d'environnement (`${POSTGRES_PASSWORD}`, `%env(DATABASE_URL)%`, `${{ secrets.DEPLOY_KEY }}`) stockées dans `.env.local` (ignoré par Git) ou dans un gestionnaire de secrets.

---

## Liens connexes

- [[YAML - Syntaxe, Types, Listes, Blocs et Pièges]] — Règles d'indentation et pièges de typage
- [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)]] — Kubernetes, OpenAPI, Ansible et sécurité du parsing
- [[PHP - Introduction à Symfony]] — Fonctionnement global de ton projet Symfony
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] — CI/CD GitHub Actions dans `AP-PHP`

> [!nav] Continuer la lecture
> [[YAML - Syntaxe, Types, Listes, Blocs et Pièges|← Syntaxe & Pièges]] [[00 - Index YAML|Index YAML]] [[00 - Accueil|Accueil]] [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)|Kubernetes, OpenAPI & Parsing →]]
