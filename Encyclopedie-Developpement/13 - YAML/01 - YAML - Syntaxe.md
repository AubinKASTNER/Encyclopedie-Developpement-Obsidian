---
langage: YAML
aliases:
  - "YML - Syntaxe"
categorie: Configuration
niveau: Fondamental
tags:
  - yaml
  - yml
  - syntaxe
  - configuration
  - bts-sio
projets_bts:
  - AP-PHP
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index YAML|Index YAML]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index YAML|← Index YAML]] [[02 - YAML - Pièges|Pièges →]]

# ⚙️ YAML — Syntaxe, Types, Listes et Blocs

> [!info] Pourquoi du comment
> **YAML** (*YAML Ain't Markup Language*) a été conçu pour écrire des fichiers de configuration confortables à lire et à modifier par un humain — contrairement à JSON (sans commentaires) ou XML (très verbeux). Depuis **YAML 1.2**, tout document JSON valide est aussi un document YAML valide : YAML est donc un **sur-ensemble de JSON**.

> [!tip] `.yaml` ou `.yml` : quelle différence ?
> **Aucune !** Ce sont exactement les deux extensions du **même langage YAML**.
> - `.yaml` est l'extension officielle recommandée par la spécification YAML (utilisée par exemple dans Symfony `doctrine.yaml` ou `compose.yaml`).
> - `.yml` est la variante raccourcie à 3 lettres (héritage des anciens systèmes Windows 8.3), très fréquente dans GitHub Actions (`.github/workflows/doxygen.yml`), GitLab CI (`.gitlab-ci.yml`) et `docker-compose.yml`. Tous les outils acceptent les deux.

---

## 1. Règles d'or : indentation et commentaires

En YAML, la hiérarchie est définie par l'**indentation**, exactement comme en Python.

- Utilise uniquement des **espaces** (convention universelle : **2 espaces** en DevOps/Docker/CI, parfois **4 espaces** dans Symfony).
- **Les tabulations (`\t`) sont strictement interdites** pour l'indentation et déclenchent une erreur de syntaxe immédiate.
- L'espace après les deux-points (`clé: valeur`) et après le tiret d'une liste (`- élément`) est **obligatoire**.
- Les commentaires commencent par `#` et vont jusqu'à la fin de la ligne.

```yaml
# Exemple de configuration applicative claire
application:
  nom: "Agenda Coach Sportif"
  version: "1.2.0"
  debug: false
  port: 8080
  ratio: 0.75
  proxy: null # ou ~ (équivalent de null)
```

---

## 2. Scalaires, listes et dictionnaires

YAML reconnaît automatiquement les chaînes, entiers, flottants, booléens (`true`/`false`) et valeurs nulles (`null` ou `~`). Il autorise deux styles d'écriture pour les collections : le **style bloc** (recommandé, multi-lignes) et le **style flux** (compact, proche de JSON).

```yaml
# Style bloc (le plus lisible)
serveur:
  hote: localhost
  ports:
    - 80
    - 443
  administrateurs:
    - nom: Aubin
      role: ROLE_ADMIN
    - nom: Alihan
      role: ROLE_DEV

# Style flux (utile pour les petites listes ou objets courts)
branches_autorisees: [main, dev, dev-ali, dev-aubin]
provider_memoire: { memory: null }
```

> [!example] Dans tes projets BTS
> Tu retrouves exactement ces deux styles côte à côte dans tes fichiers réels : `branches: [main, dev, dev-ali, dev-aubin]` dans `AP-PHP/.github/workflows/doxygen.yml` (style flux) et `users_in_memory: { memory: null }` dans `SymfonyProject/my_project/config/packages/security.yaml`.

---

## 3. Blocs de texte multi-lignes (`|`, `>`, `|-`, `|+`)

Pour écrire des scripts shell dans GitHub Actions, des requêtes SQL ou des certificats TLS sans échapper chaque `\n`, YAML propose deux opérateurs de bloc très puissants :

| Opérateur | Nom | Comportement sur les retours à la ligne |
| :--- | :--- | :--- |
| **`\|`** | Littéral (*literal*) | **Conserve** chaque retour à la ligne tel quel (idéal pour les scripts shell) |
| **`>`** | Plié (*folded*) | **Transforme** les retours simples en espaces (idéal pour les longs paragraphes) |
| **`\|-`** ou **`>-`** | *Strip* (recommandé) | Supprime le retour à la ligne final |
| **`\|+`** ou **`>+`** | *Keep* | Conserve tous les retours à la ligne finaux |

```yaml
# Style littéral (|) : conserve chaque commande sur sa propre ligne
etape_build:
  run: |
    sudo apt-get update
    sudo apt-get install -y doxygen graphviz
    doxygen Doxyfile

# Style littéral sans saut de ligne final (|-)
requete_sql: |-
  SELECT id, nom
  FROM clients
  WHERE actif = true;

# Style plié (>) : produit une seule phrase sur une ligne
description: >
  Ce fichier décrit le déploiement de l'application
  Symfony avec une base de données PostgreSQL 16
  et un serveur SMTP de test Mailpit.
```

---

> [!nav] Continuer la lecture
> [[00 - Index YAML|← Index YAML]] [[00 - Index YAML|Index YAML]] [[00 - Accueil|Accueil]] [[02 - YAML - Pièges|Pièges →]]
