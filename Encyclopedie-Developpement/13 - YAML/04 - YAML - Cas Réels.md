---
langage: YAML
categorie: DevOps & Frameworks
niveau: Intermédiaire
tags:
  - yaml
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
> [[00 - Accueil|Accueil]] [[00 - Index YAML|Index YAML]] [[00 - Index par Catégorie|Catégories]] · [[03 - YAML - Ancres et Alias|← Ancres et Alias]] [[05 - YAML - DevOps|DevOps →]]

# 📂 YAML — Cas Réels BTS (Docker, CI/CD, Symfony)

> [!example] Dans tes projets BTS
> Tu as déjà mis en œuvre YAML dans trois cas d'usage professionnels réels : un **pipeline CI/CD GitHub Actions**, une **stack Docker Compose multi-fichiers** et une **configuration Symfony 8.1**.

---

## 1. Cas réel n°1 : Pipeline CI/CD GitHub Actions (`AP-PHP`)

Extrait de ton fichier `AP-PHP/.github/workflows/doxygen.yml` (voir aussi [[00 - Index PHP|Index PHP]]) :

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

---

## 2. Cas réel n°2 : Docker Compose + Override (`SymfonyProject`)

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

---

## 3. Cas réel n°3 : Configuration Symfony (`doctrine.yaml` & `security.yaml`)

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

> [!nav] Continuer la lecture
> [[03 - YAML - Ancres et Alias|← Ancres et Alias]] [[00 - Index YAML|Index YAML]] [[00 - Accueil|Accueil]] [[05 - YAML - DevOps|DevOps →]]
