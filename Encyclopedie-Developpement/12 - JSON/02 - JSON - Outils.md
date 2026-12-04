---
langage: JSON
categorie: Format de données
niveau: Fondamental
tags:
  - json
  - jq
  - outils
  - bonnes-pratiques
  - bts-sio
projets_bts:
  - AgendaCoachSportif
  - SymfonyProject
  - AP-PHP
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JSON|Index JSON]] [[00 - Index par Catégorie|Catégories]] · [[01 - JSON - Syntaxe|← Syntaxe]] [[03 - JSON - Sérialisation|Sérialisation →]]

# 🛠️ JSON — Outils, Projets BTS et Comparatif

> [!info] Pourquoi du comment
> Au quotidien, on ne se contente pas d'écrire du JSON à la main : on l'inspecte dans des manifestes de projets (`composer.json`, `package.json`), on le filtre en ligne de commande avec **`jq`**, et on choisit judicieusement entre JSON, YAML et XML selon le besoin.

---

## 1. Tes vrais fichiers JSON en BTS

> [!example] Dans tes projets BTS
> Tu as utilisé JSON dans trois projets clés de ton parcours BTS SIO :
> - **`AgendaCoachSportif/rendez_vous.json`** : base de données légère sous forme de tableau JSON d'objets, manipulée avec le module `json` de Python (voir [[00 - Index Python|Index Python]]).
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

## 2. Manipuler JSON en ligne de commande avec `jq`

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

## 3. Comparatif rapide : JSON vs YAML vs XML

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

> [!nav] Continuer la lecture
> [[01 - JSON - Syntaxe|← Syntaxe]] [[00 - Index JSON|Index JSON]] [[00 - Accueil|Accueil]] [[03 - JSON - Sérialisation|Sérialisation →]]
