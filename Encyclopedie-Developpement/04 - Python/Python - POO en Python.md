---
langage: Python
categorie: Programmation Orientée Objet
niveau: Intermédiaire
tags:
  - python
  - poo
  - classes
  - encapsulation
  - heritage
  - dataclass
  - abc
projets_bts:
  - QuizMathFariat
  - Agenda (PySide6)
  - AgendaCoachSportif
  - Les matrices & Graphes
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[Python - Algorithmique Mathématique, Matrices et Graphes|← Maths, Matrices & Graphes]] [[Python - Fichiers, JSON, Dates, SMTP et SQLite|Fichiers, JSON & SQLite →]]

# Python — Programmation Orientée Objet (POO)

> [!info] Pourquoi du comment
> La **Programmation Orientée Objet** regroupe dans une même entité (une **classe**) des **données** (attributs) et les **comportements** qui agissent dessus (méthodes).
> En Python, *tout est objet* (même les entiers, les chaînes et les fonctions !). La POO en Python est plus légère qu'en C# ou Java : pas de mots-clés `private`/`protected` stricts, mais des conventions fortes, des **propriétés** (`@property`), des **méthodes magiques** (`__str__`, `__eq__`...) et les **`@dataclass`**.

---

## 1. Classes, constructeur `__init__` et `self`

Le premier paramètre de toute méthode d'instance est **`self`** : c'est la référence vers l'objet courant (l'équivalent du `this` en C#/PHP/C++).

> [!example] Dans tes projets BTS
> Tu as créé plusieurs classes métier et techniques dans tes projets :
> - `MATH/Projet/Agenda/Client.py` et `RendezVous.py` : modélisation d'un client et d'un rendez-vous.
> - `MATH/Python/Les matrices/module1.py` (`Graphe`) et `les graphes/graphe3.py` (`GraphePondere`).
> - `MATH/Projet/QuizMathFariat/Question.py` : classe avec encapsulation par double underscore :
>   ```python
>   class Question:
>       def __init__(self, nombre, x, y, operator, answer, userAnswer, emoji):
>           self.__nombre = nombre
>           self.__x = x
>           self.__y = y
>           self.__operator = operator
>           self.__answer = answer
>           self.__userAnswer = userAnswer
>           self.__emoji = emoji
>
>       def getX(self):
>           return self.__x
>   ```

---

## 2. Encapsulation à la Pythonique : `_attribut`, `__attribut` et `@property`

En Python, il existe trois conventions de visibilité :
1. `self.nom` : **public** (accessible partout).
2. `self._nom` : **protégé par convention** ("usage interne, ne pas toucher de l'extérieur").
3. `self.__nom` : **name mangling** (renommé en `_NomClasse__nom` en interne pour éviter les collisions lors d'un héritage, comme dans ta classe `Question`).

### Remplacer les `getX()` / `setX()` par `@property`
Les méthodes `getNom()` / `getX()` viennent de tes habitudes C#/Java. En Python idiomatique, on expose directement des attributs ou on utilise **`@property`** pour ajouter de la validation sans casser la syntaxe `objet.attribut` :

```python
class Client:
    def __init__(self, nom: str, email: str):
        self.nom = nom
        self.email = email  # Passe automatiquement par le setter !

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, valeur: str) -> None:
        valeur = valeur.strip()
        if "@" not in valeur:
            raise ValueError(f"E-mail invalide : {valeur}")
        self._email = valeur

c = Client("Aubin", "aubin@bts-sio.fr")
print(c.email)             # Appelle le getter (@property)
c.email = "nouveau@sio.fr" # Appelle le setter (@email.setter)
```

---

## 3. Méthodes spéciales (*Dunder methods*)

Entourées de doubles underscores (`__...__`), elles permettent à tes objets de s'intégrer naturellement aux opérateurs et fonctions de Python (`print()`, `==`, `len()`, `in`, `+`...).

```python
class RendezVous:
    def __init__(self, nom: str, email: str, date: str, heure: str):
        self.nom = nom
        self.email = email
        self.date = date
        self.heure = heure

    def __str__(self) -> str:
        """Affichage lisible pour l'utilisateur final (utilisé par print())."""
        return f"RDV de {self.nom} le {self.date} à {self.heure}"

    def __repr__(self) -> str:
        """Représentation technique précise pour le développeur / débogueur."""
        return f"RendezVous(nom={self.nom!r}, date={self.date!r}, heure={self.heure!r})"

    def __eq__(self, autre: object) -> bool:
        """Définit l'égalité logique avec == (sinon Python compare les adresses mémoire)."""
        if not isinstance(autre, RendezVous):
            return NotImplemented
        return (self.date, self.heure) == (autre.date, autre.heure)
```
Autres méthodes utiles : `__len__(self)` (pour `len(obj)`), `__lt__(self, autre)` (pour le tri avec `<` et `sorted()`), `__contains__(self, item)` (pour `x in obj`).

---

## 4. Héritage, `super()` et classes abstraites (`ABC`)

L'héritage permet à une classe fille de spécialiser une classe parente. On appelle toujours `super().__init__(...)` pour initialiser la partie parente.

> [!example] Dans tes projets BTS
> Tu as déjà pratiqué l'héritage dans deux contextes clés :
> - **PySide6** (`Agenda/main.py`) : `class MyWidget(QtWidgets.QWidget):` avec `super().__init__()`.
> - **Tests unitaires** (`AgendaCoachSportif/test_agenda.py`) : `class TestAgendaCoachSportif(unittest.TestCase):`.

### Méthodes de classe (`@classmethod`) et statiques (`@staticmethod`)
```python
class Compte:
    taux_interet = 0.03  # Attribut de CLASSE (partagé par toutes les instances)

    def __init__(self, titulaire: str, solde: float = 0.0):
        self.titulaire = titulaire
        self.solde = solde

    @classmethod
    def depuis_dict(cls, data: dict):
        """Constructeur alternatif (reçoit la classe `cls`)."""
        return cls(data["titulaire"], data["solde"])

    @staticmethod
    def est_montant_valide(montant: float) -> bool:
        """Fonction utilitaire liée au domaine, sans besoin de `self` ni `cls`."""
        return montant > 0
```

### Classes abstraites (`abc.ABC`)
Équivalent des `abstract class` / `interface` en C# : empêche l'instanciation directe et force les classes filles à implémenter les méthodes `@abstractmethod`.
```python
from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def envoyer(self, destinataire: str, message: str) -> bool:
        pass

class NotificationEmail(Notification):
    def envoyer(self, destinataire: str, message: str) -> bool:
        print(f"[SMTP] -> {destinataire} : {message}")
        return True
```

---

## 5. Les `@dataclass` (Python 3.7+)

Pour des classes qui servent principalement à stocker des données (comme tes classes `Client`, `RendezVous` ou `Question`), le décorateur `@dataclass` génère automatiquement `__init__`, `__repr__` et `__eq__` !

```python
from dataclasses import dataclass

@dataclass
class Question:
    nombre: int
    x: int
    y: int
    operator: str
    answer: float
    user_answer: float
    emoji: str = "❌"

q = Question(1, 6, 7, "*", 42, 42, "✅")
print(q)  # Question(nombre=1, x=6, y=7, operator='*', answer=42, user_answer=42, emoji='✅')
```

> [!tip] Bonne pratique
> Ajoute `@dataclass(frozen=True)` si tu veux rendre tes objets **immuables** (comme un `record` en C#), ce qui les rend aussi utilisables dans un `set` ou comme clé de `dict`.

---

## 🔗 Liens connexes
- [[00 - Index Python|Index Python]]
- [[00 - Accueil]]
- [[Python - Fonctions, Récursivité et Lambdas]]
- [[Python - Web Scraping et Interfaces Graphiques (PySide6)]]
- [[Python - Tests Unitaires et Mocking (unittest)]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]

> [!nav] Continuer la lecture
> [[Python - Algorithmique Mathématique, Matrices et Graphes|← Maths, Matrices & Graphes]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[Python - Fichiers, JSON, Dates, SMTP et SQLite|Fichiers, JSON & SQLite →]]
