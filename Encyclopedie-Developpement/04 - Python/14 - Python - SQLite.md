---
langage: Python
categorie: Persistance, Réseau & Système
niveau: Intermédiaire
tags:
  - python
  - sqlite
  - sql
  - securite
projets_bts:
  - AgendaCoachSportif
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[13 - Python - Dates et SMTP|← Dates et SMTP]] [[15 - Python - Web Scraping|Web Scraping →]]

# Python — Base de Données Locale (`sqlite3`)

> [!info] Pourquoi du comment
> Dès qu'une application dépasse quelques centaines d'enregistrements ou nécessite des relations/filtres complexes, **`sqlite3`** (inclus nativement dans Python, zéro serveur à installer) surpasse largement un fichier JSON tout en offrant des transactions ACID et la puissance du SQL.

---

## 1. Connexion, création de table et requêtes paramétrées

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

---

## 2. Point de vigilance

> [!warning] Point de vigilance — Anti-injection SQL
> En Python (`sqlite3`, `psycopg2`, `mysql-connector`), comme en PHP (`PDO`) ou C# (`SqlCommand`), **ne concatène jamais** une saisie utilisateur dans une requête SQL (`f"WHERE nom = '{nom}'"`). Passe toujours les paramètres en second argument de `cur.execute(sql, (param1, param2))` (n'oublie pas la virgule pour un tuple à 1 seul élément : `(date_str,)` !).

> [!nav] Continuer la lecture
> [[13 - Python - Dates et SMTP|← Dates et SMTP]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[15 - Python - Web Scraping|Web Scraping →]]
