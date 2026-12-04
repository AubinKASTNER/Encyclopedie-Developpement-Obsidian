---
langage: Python
categorie: Web & Interfaces Graphiques
niveau: Intermédiaire
tags:
  - python
  - pyside6
  - qt
  - gui
projets_bts:
  - Agenda (PySide6)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[15 - Python - Web Scraping|← Web Scraping]] [[17 - Python - Tests|Tests →]]

# Python — Interfaces Graphiques Desktop (`PySide6`)

> [!info] Pourquoi du comment
> **PySide6** est le binding officiel du framework professionnel Qt6 en Python pour **construire des applications desktop multiplateformes** (Windows, Linux, macOS).
> Une application graphique fonctionne sur une **boucle d'événements** (*event loop* : `app.exec()`) qui attend les actions de l'utilisateur (clics, saisies clavier, redimensionnement).

---

## 1. Les 3 piliers de Qt : Widgets, Layouts, Signaux & Slots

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

---

## 2. Formulaire complet avec `QMainWindow`, `QLineEdit` et `QMessageBox`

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

> [!nav] Continuer la lecture
> [[15 - Python - Web Scraping|← Web Scraping]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[17 - Python - Tests|Tests →]]
