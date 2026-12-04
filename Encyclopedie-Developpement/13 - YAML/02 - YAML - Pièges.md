---
langage: YAML
aliases:
  - "YML - Pièges"
categorie: Configuration
niveau: Fondamental
tags:
  - yaml
  - yml
  - norway-problem
  - pieges
  - bts-sio
projets_bts:
  - AP-PHP
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index YAML|Index YAML]] [[00 - Index par Catégorie|Catégories]] · [[01 - YAML - Syntaxe|← Syntaxe]] [[03 - YAML - Ancres et Alias|Ancres et Alias →]]

# ⚠️ YAML — Les Pièges Célèbres

> [!info] Pourquoi du comment
> Parce que YAML devine automatiquement les types des valeurs non entourées de guillemets, sa spécification **YAML 1.1** (encore utilisée par de nombreux parseurs comme PyYAML, Docker Compose v2 ou certains outils anciens) recèle des pièges devenus légendaires. Les connaître évite des bugs silencieux en production.

---

## 1. Piège n°1 : Le *Norway Problem* (`NO`, `yes`, `on`, `off`)

En YAML 1.1, les mots non quotés `y`, `yes`, `on`, `n`, `no`, `off` (quelle que soit leur casse !) sont convertis en **booléens** `true` ou `false`. Une liste de codes pays ISO comme `[FR, DE, NO, SE]` devient `["FR", "DE", false, "SE"]` : la Norvège disparaît !

De même, dans GitHub Actions, la clé `on:` (déclencheur du workflow) est parfois interprétée comme la clé booléenne `true` par des parseurs YAML 1.1 !

---

## 2. Piège n°2 : Les numéros de version transformés en flottants

Sans guillemets, `python_version: 3.10` est interprété comme le nombre décimal **`3.1`** ! Ton pipeline CI installe alors Python 3.1 au lieu de Python 3.10.

---

## 3. Piège n°3 : Les codes postaux et permissions en octal

En YAML 1.1, un entier commençant par `0` (comme `06000` pour Nice ou `0755` pour `chmod`) est lu en **base 8 (octal)** : `06000` devient `3072` en décimal ! En YAML 1.2, la notation octale explicite est `0o755`, mais beaucoup d'outils restent en 1.1.

---

## 4. Piège n°4 : Les deux-points et caractères spéciaux dans une chaîne

Une chaîne contenant `: ` (deux-points + espace) ou commençant par `%`, `@`, `{`, `[`, `*`, `&` casse le parseur si elle n'est pas entourée de guillemets. Regarde comment Symfony écrit ses variables d'environnement dans `doctrine.yaml` : `url: '%env(resolve:DATABASE_URL)%'` (guillemets simples obligatoires à cause du `%` initial !).

```yaml
# ❌ DANGEREUX (pièges de typage implicite en YAML 1.1)
pays: [FR, NO, SE]            # NO -> false !
version_python: 3.10          # 3.10 -> 3.1 (float) !
code_postal: 06000            # 06000 -> 3072 (octal) !
message: Erreur: fichier vide # Erreur de syntaxe (": ") !
url: %env(DATABASE_URL)%      # Erreur de syntaxe ("%" réservé) !

# ✅ SÛR : mets des guillemets autour de toute chaîne ambiguë
pays: ["FR", "NO", "SE"]
version_python: "3.10"
code_postal: "06000"
message: "Erreur: fichier vide"
url: '%env(resolve:DATABASE_URL)%'
```

> [!tip] Bonne pratique : guillemets simples vs guillemets doubles
> - **Guillemets simples `'...'`** : texte brut, aucun caractère d'échappement (`\n` reste littéralement `\n`). Idéal pour les regex et les expressions Symfony (`'%kernel.debug%'`).
> - **Guillemets doubles `"..."`** : interprètent les séquences d'échappement (`\n`, `\t`, `\"`, `\u00E9`). Indispensables pour les ports Docker (`"5432"`, sinon `22:22` en base 60 sexagésimale en YAML 1.1 !).

---

> [!nav] Continuer la lecture
> [[01 - YAML - Syntaxe|← Syntaxe]] [[00 - Index YAML|Index YAML]] [[00 - Accueil|Accueil]] [[03 - YAML - Ancres et Alias|Ancres et Alias →]]
