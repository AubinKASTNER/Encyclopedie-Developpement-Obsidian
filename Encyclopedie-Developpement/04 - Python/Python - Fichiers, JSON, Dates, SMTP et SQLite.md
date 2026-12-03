---
langage: Python
categorie: Persistance, Réseau & Système
niveau: Intermédiaire
tags:
  - python
  - fichiers
  - json
  - datetime
  - smtp
  - sqlite
  - pathlib
  - csv
projets_bts:
  - AgendaCoachSportif
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[Python - POO en Python|← POO]] [[Python - Web Scraping et Interfaces Graphiques (PySide6)|Scraping & PySide6 →]]

# Python — Fichiers, JSON, Dates, SMTP et SQLite

> [!info] Pourquoi du comment
> Sans persistance, toutes les données d'un programme disparaissent dès qu'il se ferme.
> La bibliothèque standard Python permet, sans aucune dépendance externe, de lire/écrire des fichiers texte, sérialiser en **JSON** ou **CSV**, manipuler des **dates**, charger des secrets depuis un **`.env`**, envoyer des **e-mails via SMTP** et même gérer une véritable base de données relationnelle locale avec **`sqlite3`**.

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

## 4. Dates et durées (`datetime`, `date`, `timedelta`)

- **`strptime`** (*parse*) : convertit une chaîne `"2026-12-15"` en objet `datetime` (lève `ValueError` si le format ou la date — comme le 31 février — est invalide !).
- **`strftime`** (*format*) : formate un objet date/heure en chaîne.
- **`timedelta`** : permet d'ajouter ou soustraire des jours/heures/minutes.

> [!example] Dans tes projets BTS
> - Validation d'une date future (`agenda_coach.py`) :
>   ```python
>   def valider_date(date_str):
>       try:
>           date_saisie = datetime.strptime(date_str, "%Y-%m-%d").date()
>       except ValueError:
>           return False
>       return date_saisie >= date.today()
>   ```
> - Calcul de dates relatives pour des tests indépendants du jour d'exécution (`test_agenda.py`) :
>   ```python
>   date_demain = (date.today() + timedelta(days=1)).strftime("%Y-%m-%d")
>   date_hier = (date.today() - timedelta(days=1)).strftime("%Y-%m-%d")
>   ```

---

## 5. Envoi d'e-mails via SMTP (`smtplib` & `EmailMessage`)

Le protocole **SMTP** s'utilise en deux modes chiffrés standards :
- **Port 465 (SMTPS)** : connexion TLS implicite dès l'ouverture via `smtplib.SMTP_SSL`.
- **Port 587 (Submission)** : connexion puis chiffrement via `serveur.starttls()`.

> [!example] Dans tes projets BTS
> Dans `AgendaCoachSportif/agenda_coach.py`, tu gères proprement les deux ports, un `timeout=10` (pour ne jamais bloquer le programme) et un mode simulation si les identifiants manquent :
> ```python
> message = EmailMessage()
> message["Subject"] = f"Confirmation de votre séance - {NOM_COACH}"
> message["From"] = smtp_user
> message["To"] = email_destinataire
> message.set_content(f"Bonjour {nom},\nVotre séance du {date_str} à {heure_str} est confirmée.")
>
> if smtp_port == 465:
>     with smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=10) as serveur:
>         serveur.login(smtp_user, smtp_password)
>         serveur.send_message(message)
> else:
>     with smtplib.SMTP(smtp_host, smtp_port, timeout=10) as serveur:
>         serveur.starttls()
>         serveur.login(smtp_user, smtp_password)
>         serveur.send_message(message)
> ```

---

## 6. Compléments indispensables : CSV et SQLite (`sqlite3`)

### Lire et écrire des fichiers CSV (`csv.DictReader` / `csv.DictWriter`)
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

### Base de données relationnelle locale avec `sqlite3`
Dès qu'une application dépasse quelques centaines d'enregistrements ou nécessite des relations/filtres complexes, **`sqlite3`** (inclus dans Python, zéro serveur à installer) surpasse largement un fichier JSON !

```python
import sqlite3

# Le bloc `with` commit automatiquement si tout va bien, sinon rollback !
with sqlite3.connect("agenda.db") as conn:
    conn.row_factory = sqlite3.Row  # Permet d'accéder aux colonnes par nom : row["nom"]
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS rendez_vous (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            email TEXT NOT NULL,
            date_rdv TEXT NOT NULL,
            heure_rdv TEXT NOT NULL,
            UNIQUE(date_rdv, heure_rdv)
        )
    """)

    # ⚠️ TOUJOURS des requêtes paramétrées avec ? (jamais de f-string -> anti-injection SQL !)
    cur.execute(
        "INSERT INTO rendez_vous (nom, email, date_rdv, heure_rdv) VALUES (?, ?, ?, ?)",
        ("Lucas Martin", "lucas@example.com", "2026-12-01", "10:00")
    )

    cur.execute("SELECT * FROM rendez_vous WHERE date_rdv = ?", ("2026-12-01",))
    for row in cur.fetchall():
        print(row["nom"], row["heure_rdv"])
```

> [!warning] Point de vigilance — Anti-injection SQL
> En Python (`sqlite3`, `psycopg2`, `mysql-connector`), comme en PHP (`PDO`) ou C# (`SqlCommand`), **ne concatène jamais** une saisie utilisateur dans une requête SQL (`f"WHERE nom = '{nom}'"`). Passe toujours les paramètres en second argument de `cur.execute(sql, (param1, param2))` (n'oublie pas la virgule pour un tuple à 1 seul élément : `(date_str,)` !).

---

## 🔗 Liens connexes
- [[00 - Index Python|Index Python]]
- [[00 - Accueil]]
- [[Python - Tests Unitaires et Mocking (unittest)]]
- [[SQL - DML, Transactions, Administration et Sécurité]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[C♯ - Connexion Base de Données (ADO.NET)]]

> [!nav] Continuer la lecture
> [[Python - POO en Python|← POO]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[Python - Web Scraping et Interfaces Graphiques (PySide6)|Scraping & PySide6 →]]
