---
langage: Python
categorie: Web & Interfaces Graphiques
niveau: Intermédiaire
tags:
  - python
  - web-scraping
  - requests
  - beautifulsoup
  - pyside6
  - qt
  - gui
projets_bts:
  - ScrapperFariah
  - Agenda (PySide6)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[Python - Fichiers, JSON, Dates, SMTP et SQLite|← Fichiers, JSON & SQLite]] [[Python - Tests Unitaires et Mocking (unittest)|Tests Unitaires →]]

# Python — Web Scraping et Interfaces Graphiques (PySide6)

> [!info] Pourquoi du comment
> Python ne se limite pas à la console : il excelle aussi pour **collecter automatiquement des données sur le Web** (web scraping avec `requests` + `BeautifulSoup`) et pour **construire des applications desktop multiplateformes** (Windows, Linux, macOS) avec **PySide6**, le binding officiel du framework professionnel Qt6.

---

## 1. Web Scraping : `requests` + `BeautifulSoup`

Le **web scraping** consiste à envoyer une requête HTTP GET vers une page web, récupérer son code HTML brut, puis parcourir son arbre DOM pour en extraire des données structurées.

### Fonctionnement en 3 étapes
1. **Télécharger la page** avec `requests.get(url)`.
2. **Parser le HTML** avec `BeautifulSoup(response.text, "html.parser")`.
3. **Extraire les éléments** via `.find()`, `.find_all()` ou les sélecteurs CSS `.select()` / `.select_one()`.

> [!example] Dans tes projets BTS
> Dans `MATH/Projet/Scrapper/ScrapperFariah/scraper.py`, tu scrapes la page d'entraînement `scrapethissite.com` pour extraire nom, capitale, population et superficie de chaque pays :
> ```python
> import requests
> from bs4 import BeautifulSoup
>
> def get_soup(url):
>     response = requests.get(url)
>     if response.status_code != 200:
>         print("Erreur lors de la récupération de la page :", response.status_code)
>         return None
>     return BeautifulSoup(response.text, "html.parser")
>
> def get_pays_info(div_pays):
>     info = {}
>     info["nom"] = div_pays.find("h3").text.strip()
>     info["capitale"] = div_pays.find("span", class_="country-capital").text.strip()
>     info["population"] = div_pays.find("span", class_="country-population").text.strip()
>     info["superficie"] = div_pays.find("span", class_="country-area").text.strip()
>     return info
> ```
> *(Note : `class_` prend un underscore final car `class` est un mot-clé réservé en Python !)*

### Rendre ton scraper robuste et respectueux (bonnes pratiques)
```python
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "EtudiantBTSSIO-Scraper/1.0 (usage pédagogique)"
}

def recuperer_soup(url: str) -> BeautifulSoup | None:
    try:
        # Toujours un timeout pour éviter un blocage infini !
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()  # Lève HTTPError si statut 4xx ou 5xx
        return BeautifulSoup(response.text, "html.parser")
    except requests.RequestException as err:
        print(f"Erreur réseau/HTTP : {err}")
        return None

# Utilisation des sélecteurs CSS (même syntaxe qu'en CSS / JS querySelectorAll !)
soup = recuperer_soup("https://www.scrapethissite.com/pages/simple/")
if soup:
    for bloc in soup.select("div.country"):
        titre = bloc.select_one("h3.country-name")
        nom = titre.get_text(strip=True) if titre else "Inconnu"
```

> [!warning] Point de vigilance — Éthique, légalité et limites du scraping
> - **Respecte `robots.txt`** (`https://site.com/robots.txt`) et les Conditions Générales d'Utilisation du site cible.
> - **Ne surcharge pas un serveur** : espace tes requêtes (`time.sleep(1)`) et vérifie d'abord s'il existe une **API officielle** (JSON), toujours plus fiable et propre que le scraping HTML.
> - **Protège les accès `.find()`** : si une balise manque sur une page, `div.find("h3")` renvoie `None` et `.text` lève `AttributeError`. Vérifie toujours que l'élément existe !
> - **Pages dynamiques JavaScript** : `requests` ne lance pas JavaScript. Si le contenu est injecté côté client (React/Vue), il faut soit interroger l'API JSON sous-jacente, soit utiliser **Playwright** / **Selenium**.

---

## 2. Interfaces Graphiques Desktop avec PySide6 (Qt6)

Une application graphique fonctionne sur une **boucle d'événements** (*event loop* : `app.exec()`) qui attend les actions de l'utilisateur (clics, saisies clavier, redimensionnement).
Qt repose sur trois concepts fondamentaux :
1. **Widgets** : composants visuels (`QWidget`, `QMainWindow`, `QLabel`, `QPushButton`, `QLineEdit`...).
2. **Layouts** : gestionnaires de placement automatique (`QVBoxLayout`, `QHBoxLayout`, `QGridLayout`, `QFormLayout`) pour que l'interface reste propre au redimensionnement.
3. **Signaux & Slots** : mécanisme événementiel où un widget émet un **signal** (ex. `button.clicked`) connecté à une méthode appelée **slot** (`@QtCore.Slot()`).

> [!example] Dans tes projets BTS
> Dans `MATH/Projet/Agenda/main.py`, tu as posé les bases d'une fenêtre PySide6 en héritant de `QWidget` :
> ```python
> import sys
> import random
> from PySide6 import QtCore, QtWidgets
>
> class MyWidget(QtWidgets.QWidget):
>     def __init__(self):
>         super().__init__()
>         self.hello = ["Hallo Welt", "Hei maailma", "Hola Mundo", "Привет мир"]
>
>         self.button = QtWidgets.QPushButton("Click me!")
>         self.text = QtWidgets.QLabel("Hello World", alignment=QtCore.Qt.AlignCenter)
>
>         self.layout = QtWidgets.QVBoxLayout(self)
>         self.layout.addWidget(self.text)
>         self.layout.addWidget(self.button)
>
>         self.button.clicked.connect(self.magic)
>
>     @QtCore.Slot()
>     def magic(self):
>         self.text.setText(random.choice(self.hello))
>
> if __name__ == "__main__":
>     app = QtWidgets.QApplication(sys.argv)
>     widget = MyWidget()
>     widget.resize(400, 300)
>     widget.show()
>     sys.exit(app.exec())
> ```

### Complément : formulaire complet avec `QMainWindow`, `QLineEdit` et `QMessageBox`
Voici comment faire évoluer ton prototype `Agenda` vers une vraie fenêtre de saisie de rendez-vous :
```python
import sys
from PySide6 import QtCore, QtWidgets

class FenetreAgenda(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agenda Coach Sportif")
        self.resize(420, 220)

        # Une QMainWindow nécessite un widget central qui porte le layout
        central = QtWidgets.QWidget()
        self.setCentralWidget(central)

        self.champ_nom = QtWidgets.QLineEdit()
        self.champ_nom.setPlaceholderText("Ex. Lucas Martin")
        self.champ_email = QtWidgets.QLineEdit()
        self.champ_email.setPlaceholderText("lucas@example.com")

        self.btn_valider = QtWidgets.QPushButton("Réserver")
        self.btn_valider.clicked.connect(self.valider_reservation)

        formulaire = QtWidgets.QFormLayout(central)
        formulaire.addRow("Nom du client :", self.champ_nom)
        formulaire.addRow("E-mail :", self.champ_email)
        formulaire.addRow(self.btn_valider)

    @QtCore.Slot()
    def valider_reservation(self):
        nom = self.champ_nom.text().strip()
        email = self.champ_email.text().strip()
        if not nom or "@" not in email:
            QtWidgets.QMessageBox.warning(self, "Saisie invalide", "Vérifiez le nom et l'e-mail.")
            return
        QtWidgets.QMessageBox.information(self, "Confirmé", f"Rendez-vous enregistré pour {nom} !")
        self.champ_nom.clear()
        self.champ_email.clear()
```

> [!tip] Bonne pratique — Séparation UI / Métier
> Garde toujours la **logique métier** (validation, sauvegarde JSON/SQLite, envoi SMTP) dans un module séparé (`agenda_coach.py`) et l'interface PySide6 dans un autre fichier (`gui.py`). Ainsi, tu peux tester toute ta logique métier sans ouvrir de fenêtre !

---

## 🔗 Liens connexes
- [[00 - Index Python|Index Python]]
- [[00 - Accueil]]
- [[Python - POO en Python]]
- [[Python - Structures de Données (Listes, Dicts, Sets, Slicing)]]
- [[Python - Fichiers, JSON, Dates, SMTP et SQLite]]

> [!nav] Continuer la lecture
> [[Python - Fichiers, JSON, Dates, SMTP et SQLite|← Fichiers, JSON & SQLite]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[Python - Tests Unitaires et Mocking (unittest)|Tests Unitaires →]]
