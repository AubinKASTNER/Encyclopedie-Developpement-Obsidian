---
langage: Python
categorie: Persistance, Réseau & Système
niveau: Intermédiaire
tags:
  - python
  - fichiers
  - json
  - pathlib
  - csv
  - env
projets_bts:
  - AgendaCoachSportif
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[11 - Python - POO|← POO]] [[13 - Python - Dates et SMTP|Dates et SMTP →]]

# Python — Fichiers, JSON, `.env` et CSV

> [!info] Pourquoi du comment
> Sans persistance, toutes les données d'un programme disparaissent dès qu'il se ferme.
> La bibliothèque standard Python permet, sans aucune dépendance externe, de lire/écrire des fichiers texte, sérialiser en **JSON** ou **CSV**, manipuler des chemins avec **`pathlib`** et charger des secrets depuis un **`.env`**.

---

## 1. Fichiers texte, encodage UTF-8 et `pathlib`

Utilise **toujours** le gestionnaire de contexte `with open(...)` : il garantit la fermeture automatique du fichier même si une exception survient. Précise toujours `encoding="utf-8"` (crucial sous Windows pour les accents !).

| Mode | Rôle |
| :--- | :--- |
| `"r"` | Lecture seule (erreur `FileNotFoundError` si absent) |
| `"w"` | Écriture (crée le fichier ou **écrase** son contenu) |
| `"a"` | Ajout en fin de fichier (*append*) |
| `"rb"` / `"wb"` | Lecture / écriture binaire (images, PDF...) |

### `pathlib.Path` : l'alternative moderne à `os.path`
Plutôt que `os.path.join(dossier, "fichier.json")` et `os.path.exists(...)`, `pathlib` propose une syntaxe orientée objet portable (Windows/Linux) :
```python
from pathlib import Path

chemin = Path("donnees") / "rendez_vous.json"
chemin.parent.mkdir(parents=True, exist_ok=True)  # Crée les dossiers si absents
if chemin.exists():
    contenu = chemin.read_text(encoding="utf-8")
```

---

## 2. Sérialisation JSON et sécurité des fichiers (RGPD)

Le format **JSON** est idéal pour stocker des listes de dictionnaires lisibles par un humain et échangeables avec des API web.

> [!example] Dans tes projets BTS
> Dans `MATH/Projet/AgendaCoachSportif/agenda_coach.py`, tu gères la lecture tolérante aux pannes et l'écriture propre (avec `indent=2`, `ensure_ascii=False` pour conserver les accents `é/à/ç`, et `os.chmod(..., 0o600)` pour restreindre l'accès au seul propriétaire conformément au RGPD) :
> ```python
> def charger_rendez_vous(fichier=FICHIER_DONNEES):
>     if not os.path.exists(fichier):
>         return []
>     try:
>         with open(fichier, "r", encoding="utf-8") as f:
>             donnees = json.load(f)
>             return donnees if isinstance(donnees, list) else []
>     except (json.JSONDecodeError, OSError):
>         return []
>
> def sauvegarder_rendez_vous(rendez_vous, fichier=FICHIER_DONNEES):
>     with open(fichier, "w", encoding="utf-8") as f:
>         json.dump(rendez_vous, f, indent=2, ensure_ascii=False)
>     try:
>         os.chmod(fichier, 0o600)  # Lecture/écriture uniquement pour l'utilisateur courant
>     except OSError:
>         pass
> ```

---

## 3. Variables d'environnement et fichier `.env`

**Règle d'or de sécurité** : ne jamais écrire de mot de passe ou de clé API en dur dans le code source (et toujours ajouter `.env` dans `.gitignore` !).

> [!example] Dans tes projets BTS
> Dans `AgendaCoachSportif/agenda_coach.py`, tu as codé ton propre chargeur `.env` en Python pur (`charger_env`) :
> ```python
> def charger_env(chemin=".env"):
>     if not os.path.exists(chemin):
>         return
>     with open(chemin, "r", encoding="utf-8") as fichier:
>         for ligne in fichier:
>             ligne = ligne.strip()
>             if not ligne or ligne.startswith("#") or "=" not in ligne:
>                 continue
>             cle, valeur = ligne.split("=", 1)  # maxsplit=1 au cas où la valeur contient '='
>             os.environ.setdefault(cle.strip(), valeur.strip())
> ```
> Ensuite tu récupères les valeurs avec une valeur par défaut : `os.environ.get("SMTP_PORT", "587")`.

---

## 4. Lire et écrire des fichiers CSV (`csv.DictReader` / `csv.DictWriter`)

```python
import csv

# Écriture
with open("clients.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["nom", "email"], delimiter=";")
    writer.writeheader()
    writer.writerow({"nom": "Lucas Martin", "email": "lucas@example.com"})

# Lecture
with open("clients.csv", "r", encoding="utf-8") as f:
    for ligne in csv.DictReader(f, delimiter=";"):
        print(ligne["nom"], "->", ligne["email"])
```

> [!nav] Continuer la lecture
> [[11 - Python - POO|← POO]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[13 - Python - Dates et SMTP|Dates et SMTP →]]
