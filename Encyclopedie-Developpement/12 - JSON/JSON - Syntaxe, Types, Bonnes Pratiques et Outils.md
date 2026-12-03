---
langage: JSON
categorie: Format de données
niveau: Fondamental
tags:
  - json
  - syntaxe
  - rfc8259
  - jq
  - iso8601
  - bts-sio
projets_bts:
  - AgendaCoachSportif
  - SymfonyProject
  - AP-PHP
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JSON|Index JSON]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index JSON|← Index JSON]] [[JSON - Sérialisation Multi-Langages et API REST|Sérialisation & API REST →]]

# 🧾 JSON — Syntaxe, Types, Bonnes Pratiques et Outils

> [!info] Pourquoi du comment
> **JSON** (*JavaScript Object Notation*), normalisé par la **RFC 8259**, a été popularisé par Douglas Crockford au début des années 2000 pour remplacer XML dans les échanges Web. Sa force tient en deux principes : une grammaire minuscule (seulement **6 types**) et une correspondance directe avec les structures natives (dictionnaires et tableaux) de quasiment tous les langages modernes.

---

## 1. Les 6 types de valeurs en JSON

Un document JSON valide contient une valeur racine — généralement un **objet `{}`** ou un **tableau `[]`** — composée récursivement de ces 6 types :

| Type | Syntaxe | Exemple | Remarque importante |
| :--- | :--- | :--- | :--- |
| **Objet** | `{ "clé": valeur }` | `{"nom": "KASTNER", "actif": true}` | Clés obligatoirement entre guillemets doubles |
| **Tableau** | `[val1, val2]` | `["PHP", "Python", "C#"]` | Ordonné, peut mélanger les types |
| **Chaîne** | `"texte"` | `"Bonjour\nBTS SIO"` | Guillemets doubles uniquement, encodage UTF-8 |
| **Nombre** | Entier ou flottant | `42`, `-3.14`, `1.5e6` | Pas de `NaN`, pas d'`Infinity`, pas d'octal (`060`) |
| **Booléen** | `true` / `false` | `true` | Toujours en minuscules (jamais `True` ou `TRUE`) |
| **Null** | `null` | `null` | Représente l'absence explicite de valeur |

Voici un exemple complet qui combine les 6 types dans un même document :

```json
{
  "id": 1042,
  "etudiant": "Aubin KASTNER",
  "diplome": "BTS SIO SLAM",
  "estActif": true,
  "moyenne": 16.75,
  "remarque": null,
  "langages": ["Python", "PHP", "C#", "SQL"],
  "adresse": {
    "ville": "Strasbourg",
    "codePostal": "67000"
  },
  "dateInscription": "2026-11-30T22:00:00Z"
}
```

---

## 2. Les règles strictes de la RFC 8259

Contrairement à un objet littéral JavaScript, JSON ne tolère **aucune souplesse syntaxique**. La moindre entorse déclenche une erreur de parsing immédiate.

> [!warning] Les 5 erreurs de syntaxe les plus fréquentes
> 1. **Guillemets simples interdits** : `'nom': 'Alice'` est invalide → utilise toujours `"nom": "Alice"`.
> 2. **Clés sans guillemets interdites** : `{ nom: "Alice" }` fonctionne en JS, mais plante en JSON.
> 3. **Virgule finale (*trailing comma*) interdite** : `["a", "b",]` provoque une erreur de parsing.
> 4. **Commentaires interdits** : ni `//`, ni `/* */`, ni `#` n'existent dans JSON standard (seuls des formats dérivés comme **JSONC** dans VS Code ou **JSON5** les acceptent).
> 5. **Fichier vide invalide** : un fichier totalement vide (0 octet) n'est **pas** du JSON valide ; il doit au minimum contenir `{}` ou `[]`.

### Comment représenter les dates et les codes postaux ?

JSON ne possède **pas de type `Date` natif**. La norme universelle consiste à sérialiser toute date en chaîne de caractères au format **ISO 8601**, de préférence en UTC (suffixe `Z`) ou avec décalage horaire explicite.

De même, un code postal (`"06000"`), un numéro de téléphone (`"+33612345678"`) ou un identifiant très long (au-delà de $2^{53} - 1$) doivent toujours être stockés en **chaîne de caractères** pour éviter toute perte de zéros initiaux ou d'arrondi flottant en JavaScript.

```json
{
  "dateSeule": "2026-11-30",
  "horodatageUtc": "2026-11-30T22:00:00Z",
  "horodatageParis": "2026-11-30T23:00:00+01:00",
  "codePostal": "06000",
  "telephone": "+33612345678"
}
```

---

## 3. Tes vrais fichiers JSON en BTS

> [!example] Dans tes projets BTS
> Tu as utilisé JSON dans trois projets clés de ton parcours BTS SIO :
> - **`AgendaCoachSportif/rendez_vous.json`** : base de données légère sous forme de tableau JSON d'objets, manipulée avec le module `json` de Python (voir [[Python - Fichiers, JSON, Dates, SMTP et SQLite]]).
> - **`SymfonyProject/my_project/composer.json`** : manifeste PHP déclarant les paquets Symfony 8.1, Doctrine ORM 3.7 et le mapping d'autoloading `PSR-4`.
> - **`AP-PHP/package.json`** : manifeste prévu pour les outils Node/npm du projet.

Extrait réel de ton fichier `MATH/Projet/AgendaCoachSportif/rendez_vous.json` :

```json
[
  {
    "nom": "KASTNER",
    "email": "aubin.kastner12@gmail.com",
    "date": "2026-11-30",
    "heure": "09:00"
  }
]
```

Extrait réel de `SymfonyProject/my_project/composer.json` (sections principales) :

```json
{
  "type": "project",
  "license": "proprietary",
  "require": {
    "php": ">=8.4",
    "doctrine/orm": "^3.7",
    "symfony/framework-bundle": "8.1.*",
    "symfony/security-bundle": "8.1.*",
    "symfony/yaml": "8.1.*"
  },
  "autoload": {
    "psr-4": {
      "App\\": "src/"
    }
  }
}
```

> [!warning] Point de vigilance rencontré dans tes projets
> Dans `AP-PHP/`, les fichiers `package.json` et `composer.json` étaient présents mais vides (0 octet). Un parseur JSON strict (ou `npm install` / `composer install`) échoue immédiatement sur un fichier vide (`Unexpected end of JSON input`). Si tu crées un manifeste en avance, initialise-le toujours avec `{}` au minimum.

---

## 4. Manipuler JSON en ligne de commande avec `jq`

En administration système, DevOps et débogage d'API, **`jq`** est le couteau suisse indispensable pour formater, filtrer et transformer du JSON directement dans le terminal (un peu comme `sed`/`awk`, mais conscient de la structure JSON).

```bash
# 1. Formater (pretty-print) et colorer un fichier JSON
jq '.' rendez_vous.json

# 2. Extraire tous les emails (option -r = raw, sans guillemets)
jq -r '.[].email' rendez_vous.json

# 3. Filtrer les rendez-vous d'une date précise
jq '[.[] | select(.date == "2026-11-30")]' rendez_vous.json

# 4. Compter le nombre d'éléments du tableau
jq 'length' rendez_vous.json

# 5. Lister les dépendances Symfony dans composer.json
jq '.require | to_entries | map(select(.key | startswith("symfony/"))) | from_entries' composer.json

# 6. Combiner curl et jq pour interroger une API REST
curl -s https://api.github.com/repos/symfony/symfony | jq '{nom: .full_name, etoiles: .stargazers_count}'
```

> [!tip] Bonne pratique : minifié sur le réseau, indenté pour l'humain
> En développement et dans les dépôts Git (`composer.json`, `package.json`), indente toujours sur **2 ou 4 espaces** pour garder des `git diff` lisibles. Sur le réseau (réponses d'API HTTP), renvoie du JSON **compact/minifié** (sans espaces superflus) combiné à la compression HTTP (`gzip` ou `brotli`).

---

## 5. Comparatif rapide : JSON vs YAML vs XML

Choisir le bon format évite beaucoup de friction dans un projet :

| Critère | **JSON** | **YAML** | **XML** |
| :--- | :--- | :--- | :--- |
| **Usage principal** | API REST, échange de données, NoSQL | Configuration DevOps (Docker, CI/CD, K8s, Symfony) | Documents métiers, ERP, SOAP, SVG, `.csproj` |
| **Lisibilité humaine** | Très bonne | Excellente (très épuré) | Verbeuse (balises répétées) |
| **Commentaires** | Non | Oui (`#`) | Oui (`<!-- ... -->`) |
| **Types natifs** | 6 types simples | Riches (booléens, dates, ancres) | Texte par défaut (typé via XSD) |
| **Validation de schéma** | JSON Schema | JSON Schema | DTD / XSD (très strict) |
| **Risques majeurs** | Pas de commentaires, flottants JS | Indentation, pièges implicites (`NO`), `yaml.load` | Faille XXE, verbosité mémoire |

---

## Liens connexes

- [[JSON - Sérialisation Multi-Langages et API REST]] — Lire/écrire du JSON dans 6 langages et bâtir une API REST
- [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)]] — Validation, sécurité JWT et PostgreSQL `JSONB`
- [[Python - Fichiers, JSON, Dates, SMTP et SQLite]] — Ton implémentation Python de `rendez_vous.json`
- [[00 - Index YAML|Index YAML]] · [[00 - Index XML|Index XML]]

> [!nav] Continuer la lecture
> [[00 - Index JSON|← Index JSON]] [[00 - Index JSON|Index JSON]] [[00 - Accueil|Accueil]] [[JSON - Sérialisation Multi-Langages et API REST|Sérialisation & API REST →]]
