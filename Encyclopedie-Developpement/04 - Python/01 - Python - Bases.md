---
langage: Python
categorie: Fondamentaux
niveau: Fondamental
tags:
  - python
  - bases
  - types
  - chaines
  - regex
projets_bts:
  - AgendaCoachSportif
  - CCF_BLANC1
  - jeu.py
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[02 - Python - Conditions|Conditions →]]

# Python — Bases, Types et Chaînes

> [!info] Pourquoi du comment
> Toute application repose sur le stockage de données typées en mémoire.
> En Python, l'indentation (4 espaces) remplace les accolades `{}` : elle fait partie intégrante de la syntaxe et garantit une lecture homogène du code.

---

## 1. Types primitifs, constantes et chaînes de caractères

Python est **dynamiquement typé** (pas besoin de déclarer le type devant la variable), mais **fortement typé** (on ne peut pas additionner un `int` et un `str` sans conversion explicite).

| Type | Description | Exemples |
| :--- | :--- | :--- |
| `int` | Entier de précision arbitraire | `0`, `-42`, `1_000_000` |
| `float` | Nombre flottant (IEEE 754) | `3.14`, `-0.5`, `1e-3` |
| `str` | Chaîne Unicode immuable | `"Bonjour"`, `'BTS SIO'` |
| `bool` | Booléen (sous-classe de `int`) | `True`, `False` |
| `NoneType` | Absence de valeur | `None` (à tester avec `is None`) |

### Conversions, entrées/sorties et constantes
- **Entrée / sortie** : `input("Message : ")` renvoie **toujours** un `str`. Il faut le convertir avec `int(...)` ou `float(...)`.
- **Constantes** : par convention (PEP 8), on les écrit en `MAJUSCULES_AVEC_UNDERSCORES`, comme dans ton `AgendaCoachSportif/agenda_coach.py` (`FICHIER_DONNEES`, `NOM_COACH`, `CRENEAUX_HORAIRES`).
- **f-strings** : introduites en Python 3.6, elles permettent d'interpoler variables, expressions et formats (`f"{prix:.2f} €"`).

### Méthodes essentielles sur les `str`
Les chaînes étant **immuables**, chaque méthode retourne une **nouvelle** chaîne :
```python
texte = "  coach@exemple.fr  "
propre = texte.strip()                  # "coach@exemple.fr" (retire espaces/retours ligne)
local, domaine = propre.split("@")      # ["coach", "exemple.fr"]
", ".join(["09:00", "10:00", "11:00"])  # "09:00, 10:00, 11:00"
propre.startswith("coach")              # True
propre.endswith(".fr")                  # True
propre.count("@")                       # 1
"42".isdigit()                          # True
"Bonjour".lower() / "Bonjour".upper()   # "bonjour" / "BONJOUR"
```

> [!example] Dans tes projets BTS
> Dans `MATH/Projet/AgendaCoachSportif/agenda_coach.py`, tu utilises ces méthodes pour valider un e-mail sans bibliothèque externe :
> ```python
> def valider_email(email):
>     email = email.strip()
>     if " " in email or email.count("@") != 1:
>         return False
>     partie_locale, domaine = email.split("@")
>     return bool(partie_locale) and "." in domaine and not domaine.startswith(".") and not domaine.endswith(".")
> ```

---

## 2. Expressions régulières (`re`)

Pour valider un motif complexe (e-mail, numéro de téléphone, plaque, code postal), le module standard `re` est bien plus robuste que des `.split()` manuels :
```python
import re

MOTIF_EMAIL = r"^[\w.\-+]+@[\w\-]+\.[a-zA-Z]{2,}$"
if re.match(MOTIF_EMAIL, "aubin.kastner@bts-sio.fr"):
    print("E-mail valide")

# Extraire tous les nombres d'une chaîne
nombres = re.findall(r"\d+", "Salle C014, 28 formations en 2026")
# ['014', '28', '2026']
```

---

## 3. Points de vigilance

> [!warning] Point de vigilance — Pièges repérés dans tes fichiers BTS
>
> 1. **Parenthèses au lieu d'accolades dans une f-string** (`MATH/Python/CCF_BLANC1.py`) :
>    ```python
>    # ❌ Ce que tu avais écrit (affiche littéralement "(i + 1)er pli" !)
>    print(f"(i + 1)er pli : {paquetA[i]} > {paquetB[i]} donc A gagne 1 point")
>    # ✅ Version corrigée (avec accolades {} et attention au copier-coller sur le else !)
>    print(f"{i + 1}er pli : {paquetA[i]} > {paquetB[i]} donc A gagne 1 point")
>    ```
> 2. **Import sauvage `from random import *`** (`CCF_BLANC1.py`, `jeu.py`) :
>    Pollue l'espace de noms global et risque d'écraser des fonctions existantes. Préfère toujours `import random` (puis `random.randint(...)`) ou `from random import randint`.

> [!nav] Continuer la lecture
> [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[02 - Python - Conditions|Conditions →]]
