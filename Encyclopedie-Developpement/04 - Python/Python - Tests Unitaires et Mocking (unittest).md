---
langage: Python
categorie: Qualité Logicielle & Tests
niveau: Intermédiaire
tags:
  - python
  - tests-unitaires
  - unittest
  - mock
  - pytest
  - venv
projets_bts:
  - AgendaCoachSportif
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[Python - Web Scraping et Interfaces Graphiques (PySide6)|← Scraping & PySide6]]

# Python — Tests Unitaires et Mocking (`unittest`)

> [!info] Pourquoi du comment
> Tester à la main dans la console après chaque modification est long et source d'oubli. Les **tests unitaires automatisés** vérifient en quelques millisecondes que chaque fonction métier respecte son contrat (cas nominaux ET cas d'erreur) et préviennent les **régressions** quand tu fais évoluer ton code.
> Le **mocking** (*simulation*) permet d'isoler ton code des dépendances externes (serveur SMTP, API réseau, base de données, horloge système) pour obtenir des tests rapides, déterministes et sans effet de bord.

---

## 1. Anatomie d'une suite de tests avec `unittest`

`unittest` est inclus nativement dans Python (inspiré de JUnit / PHPUnit).
Les règles de nommage et de cycle de vie :
- Ta classe de test hérite de `unittest.TestCase`.
- Chaque méthode de test **doit commencer par `test_`**.
- **`setUp(self)`** s'exécute **avant chaque** test (préparation d'un état propre).
- **`tearDown(self)`** s'exécute **après chaque** test (nettoyage des fichiers temporaires).

### Pattern **AAA** (*Arrange — Act — Assert*)
1. **Arrange** : préparer les données et l'environnement (ex. dossier temporaire `tempfile.TemporaryDirectory()`).
2. **Act** : appeler la fonction à tester.
3. **Assert** : vérifier le résultat attendu.

> [!example] Dans tes projets BTS
> Dans `MATH/Projet/AgendaCoachSportif/test_agenda.py`, tu as écrit une suite de tests exemplaire avec isolation complète sur disque grâce à `tempfile.TemporaryDirectory()` :
> ```python
> import os
> import tempfile
> import unittest
> from datetime import date, timedelta
> import agenda_coach as agenda
>
> class TestAgendaCoachSportif(unittest.TestCase):
>     def setUp(self):
>         """Crée un fichier JSON temporaire isolé avant chaque test."""
>         self.dossier_temp = tempfile.TemporaryDirectory()
>         self.fichier_test = os.path.join(self.dossier_temp.name, "rdv_test.json")
>         self.date_demain = (date.today() + timedelta(days=1)).strftime("%Y-%m-%d")
>
>     def tearDown(self):
>         """Nettoie le dossier temporaire après chaque test."""
>         self.dossier_temp.cleanup()
>
>     def test_reservation_valide_et_persistance_json(self):
>         succes, message = agenda.reserver_rendez_vous(
>             nom="Lucas Martin",
>             email="lucas.martin@example.com",
>             date_str=self.date_demain,
>             heure_str="10:00",
>             fichier=self.fichier_test,
>             envoyer_mail=False,
>         )
>         self.assertTrue(succes)
>         self.assertIn("confirmé", message)
>
>         rdvs = agenda.charger_rendez_vous(self.fichier_test)
>         self.assertEqual(len(rdvs), 1)
>         self.assertEqual(rdvs[0]["nom"], "Lucas Martin")
> ```

### Principales assertions `unittest`

| Méthode | Vérifie que... |
| :--- | :--- |
| `self.assertEqual(a, b)` | `a == b` |
| `self.assertNotEqual(a, b)` | `a != b` |
| `self.assertTrue(x)` / `self.assertFalse(x)` | `bool(x)` est `True` / `False` |
| `self.assertIsNone(x)` / `self.assertIsNotNone(x)` | `x is None` / `x is not None` |
| `self.assertIn(a, b)` / `self.assertNotIn(a, b)` | `a in b` / `a not in b` |
| `self.assertAlmostEqual(a, b, places=5)` | Comparaison de `float` à $10^{-5}$ près |
| `self.assertRaises(ValueError)` | Une exception précise est bien levée |

#### Tester qu'une exception est bien levée (`assertRaises`)
Indispensable par exemple pour tester `inverse(A)` dans `calcul_matriciel/main.py` sur une matrice de déterminant nul :
```python
def test_matrice_non_inversible_leve_erreur(self):
    matrice_singuliere = [[1, 2, 3], [2, 4, 6], [0, 0, 1]]
    with self.assertRaises(ValueError):
        inverse(matrice_singuliere)
```

---

## 2. Le Mocking avec `unittest.mock` (`patch` & `MagicMock`)

Dans un test unitaire, tu ne veux **surtout pas** envoyer un vrai e-mail sur Internet ni dépendre des variables d'environnement de ta machine !
`unittest.mock` permet de remplacer temporairement une variable (`patch.dict`) ou une classe/fonction (`patch`) par un faux objet (`MagicMock`) qui enregistre tous les appels reçus.

> [!example] Dans tes projets BTS
> Dans `AgendaCoachSportif/test_agenda.py`, tu testes l'envoi SMTP **sans aucun trafic réseau**, en simulant le gestionnaire de contexte `with smtplib.SMTP(...) as serveur:` :
> ```python
> from unittest.mock import MagicMock, patch
>
> env_smtp = {
>     "SMTP_HOST": "smtp.example.com",
>     "SMTP_PORT": "587",
>     "SMTP_USER": "coach@example.com",
>     "SMTP_PASSWORD": "secret",
> }
> with patch.dict(os.environ, env_smtp, clear=True):
>     with patch("agenda_coach.smtplib.SMTP") as mock_smtp:
>         instance = MagicMock()
>         # Simule la valeur retournée par `with smtplib.SMTP(...) as serveur:`
>         mock_smtp.return_value.__enter__.return_value = instance
>
>         envoye, msg = agenda.envoyer_email_confirmation(
>             "Julie", "julie@example.com", self.date_demain, "11:00"
>         )
>         self.assertTrue(envoye)
>         instance.starttls.assert_called_once()
>         instance.login.assert_called_once_with("coach@example.com", "secret")
>         instance.send_message.assert_called_once()
> ```

> [!warning] Point de vigilance — Où poser le `patch(...)` ?
> On patche toujours **là où l'objet est utilisé/importé**, pas là où il est défini !
> Exemple : dans `agenda_coach.py`, on fait `import smtplib`, donc on patche `"agenda_coach.smtplib.SMTP"`.

---

## 3. Aller plus loin : `pytest`, environnements virtuels (`venv`) et `requirements.txt`

### Introduction à `pytest` (le standard de l'industrie Python)
`pytest` exécute aussi bien tes tests `unittest` existants que des fonctions de test beaucoup plus concises avec un simple `assert` :
```python
import pytest
import agenda_coach as agenda

def test_email_valide():
    assert agenda.valider_email("lucas@example.com") is True
    assert agenda.valider_email("invalide") is False

@pytest.mark.parametrize("date_invalide", ["31/12/2026", "2026-02-30", "abc"])
def test_dates_invalides(date_invalide):
    assert agenda.valider_date(date_invalide) is False
```

### Isoler les dépendances d'un projet : `venv` et `requirements.txt`
Chaque projet Python (comme `Agenda` avec `PySide6` ou `Scrapper` avec `requests`/`beautifulsoup4`) doit avoir son propre **environnement virtuel** (`.venv/`, à exclure dans `.gitignore` !) :
```bash
# 1. Créer l'environnement virtuel
python3 -m venv .venv

# 2. L'activer (Linux/macOS vs Windows PowerShell)
source .venv/bin/activate
# .venv\Scripts\Activate.ps1

# 3. Installer et figer les dépendances
pip install requests beautifulsoup4 pytest
pip freeze > requirements.txt

# 4. Réinstaller sur une autre machine et lancer les tests
pip install -r requirements.txt
python3 -m unittest discover -v   # ou : pytest -v
```

---

## 🔗 Liens connexes
- [[00 - Index Python|Index Python]]
- [[00 - Accueil]]
- [[Python - Fichiers, JSON, Dates, SMTP et SQLite]]
- [[Python - POO en Python]]
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]]

> [!nav] Continuer la lecture
> [[Python - Web Scraping et Interfaces Graphiques (PySide6)|← Scraping & PySide6]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]]
