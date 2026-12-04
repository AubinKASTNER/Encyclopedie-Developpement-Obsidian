---
langage: Python
categorie: Persistance, Réseau & Système
niveau: Intermédiaire
tags:
  - python
  - datetime
  - smtp
projets_bts:
  - AgendaCoachSportif
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[12 - Python - Fichiers et JSON|← Fichiers et JSON]] [[14 - Python - SQLite|SQLite →]]

# Python — Dates (`datetime`) et E-mails SMTP

> [!info] Pourquoi du comment
> La bibliothèque standard Python permet de valider, formater et calculer des **dates** de façon fiable avec `datetime`/`timedelta`, ainsi que d'envoyer des **e-mails chiffrés** via le protocole **SMTP** (`smtplib` et `EmailMessage`).

---

## 1. Dates et durées (`datetime`, `date`, `timedelta`)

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

## 2. Envoi d'e-mails via SMTP (`smtplib` & `EmailMessage`)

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

> [!nav] Continuer la lecture
> [[12 - Python - Fichiers et JSON|← Fichiers et JSON]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[14 - Python - SQLite|SQLite →]]
