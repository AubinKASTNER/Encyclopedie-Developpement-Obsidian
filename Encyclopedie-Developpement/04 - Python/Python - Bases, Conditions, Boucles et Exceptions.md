---
langage: Python
categorie: Fondamentaux
niveau: Fondamental
tags:
  - python
  - bases
  - conditions
  - boucles
  - exceptions
  - regex
projets_bts:
  - AgendaCoachSportif
  - QuizMathFariat
  - Tirage au sort
  - CCF_BLANC1
  - jeu.py
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[Python - Fonctions, Récursivité et Lambdas|Fonctions & Lambdas →]]

# Python — Bases, Conditions, Boucles et Exceptions

> [!info] Pourquoi du comment
> Toute application repose sur quatre piliers : **stocker** des données typées en mémoire, **décider** selon des conditions, **répéter** des traitements via des boucles et **gérer les imprévus** (saisie utilisateur invalide, fichier corrompu, division par zéro) sans faire planter le programme.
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

## 2. Conditions, opérateurs logiques et `match / case`

### `if / elif / else` et opérateurs
Python privilégie des mots-clés anglais lisibles : `and`, `or`, `not`, `in`, `not in`, `is None`, `is not None`.
Particularité très élégante de Python : les **comparaisons chaînées**, que tu as utilisées dans `agenda_coach.py` :
```python
if choix.isdigit() and 1 <= int(choix) <= len(rendez_vous):
    rdv_choisi = rendez_vous[int(choix) - 1]
```

### Expression conditionnelle (opérateur ternaire)
```python
expediteur = smtp_user if smtp_user else "noreply@coach-sportif.local"
```

### Le filtrage par motif : `match / case` (Python 3.10+)
Équivalent surpuissant du `switch / case` de C#/PHP/C++, sans besoin de `break` et capable de filtrer des valeurs multiples ou des structures :
```python
choix = input("Action (1-4) : ").strip()

match choix:
    case "1":
        print("Afficher les rendez-vous")
    case "2" | "3":
        print("Réserver ou annuler")
    case "q" | "Q":
        print("Au revoir !")
    case _:  # Cas par défaut (wildcard)
        print("Choix invalide.")
```

---

## 3. Boucles (`while`, `for`, `range`, `enumerate`)

### Boucle `while` et boucle infinie contrôlée (`while True`)
Idéale quand le nombre d'itérations n'est pas connu à l'avance (menus interactifs, saisie utilisateur, convergence mathématique).
- `break` : sort immédiatement de la boucle.
- `continue` : saute directement à l'itération suivante.

> [!example] Dans tes projets BTS
> Dans `MATH/Projet/QuizMathFariat/main.py` (`checkInput`) et `MATH/Projet/Tirage au sort/tirageAuSort.py`, tu utilises le pattern classique `while True` + `try/except` + `continue`/`return` :
> ```python
> def checkInput(x=0, message=""):
>     while True:
>         userInput = input(message)
>         try:
>             userInput = int(userInput) if x == 0 else float(userInput)
>         except ValueError:
>             print("Veuillez entrer un nombre valide !")
>             continue
>
>         if x == 0 and (userInput <= 0 or userInput > 100):
>             print("Veuillez entrer un nombre entre 1 et 100 !")
>         else:
>             return userInput
> ```

### Boucle `for`, `range()` et `enumerate()`
En Python, `for` itère directement sur les éléments d'un itérable (liste, chaîne, fichier, dictionnaire).
- `range(n)` génère `0, 1, ..., n-1`.
- `range(debut, fin, pas)` permet de contrôler borne de départ et pas (ex : `range(10, 0, -1)`).
- `enumerate(liste, start=1)` donne à la fois l'**indice** et l'**élément** (utilisé dans `agenda_coach.py` pour numéroter les rendez-vous à l'écran) :
```python
for index, rdv in enumerate(rendez_vous, start=1):
    print(f"{index}. {rdv['date']} à {rdv['heure']} — {rdv['nom']}")
```

---

## 4. Gestion des exceptions (`try / except / else / finally` & `raise`)

Plutôt que de laisser une erreur planter brutalement le programme (`Traceback`), on intercepte précisément les exceptions attendues.

```python
try:
    a = int(input("Numérateur : "))
    b = int(input("Dénominateur : "))
    resultat = a / b
except ValueError:
    print("Erreur : veuillez saisir uniquement des entiers.")
except ZeroDivisionError:
    print("Erreur : impossible de diviser par zéro.")
except (OSError, MemoryError) as err:  # Intercepter plusieurs types d'erreurs
    print(f"Erreur système : {err}")
else:
    # Exécuté UNIQUEMENT si aucune exception n'a été levée dans le try
    print(f"Résultat = {resultat:.2f}")
finally:
    # Exécuté TOUJOURS (erreur ou non) : idéal pour fermer une ressource
    print("Fin du calcul.")
```

### Lever volontairement une exception avec `raise`
Dans `MATH/Python/calcul_matriciel/main.py`, tu utilises `raise ValueError(...)` pour signaler qu'une matrice n'est pas inversible :
```python
def inverse(A):
    d = determinant(A)
    if d == 0:
        raise ValueError("Matrice non inversible")
```

> [!tip] Bonne pratique
> Ne fais **jamais** un `except:` nu (sans type d'exception) : il masquerait même `KeyboardInterrupt` (Ctrl+C) ou des bugs de syntaxe (`NameError`). Capture toujours la classe d'exception la plus précise possible, comme tu l'as fait dans `agenda_coach.py` avec `except (json.JSONDecodeError, OSError):`.

---

## 5. Compléments indispensables : Regex (`re`) et journalisation (`logging`)

### Expressions régulières (`re`)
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

### Journalisation avec `logging` (plutôt que `print` partout)
En production, `logging` permet de gérer des niveaux de gravité (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`), d'horodater les messages et d'écrire dans un fichier de logs :
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logging.info("Démarrage de l'agenda")
logging.warning("Mode simulation SMTP actif")
logging.error("Échec de lecture du fichier JSON")
```

---

## 6. Points de vigilance & erreurs rencontrées en TP

> [!warning] Point de vigilance — 5 vrais pièges repérés dans tes fichiers BTS
>
> 1. **Parenthèses au lieu d'accolades dans une f-string** (`MATH/Python/CCF_BLANC1.py`) :
>    ```python
>    # ❌ Ce que tu avais écrit (affiche littéralement "(i + 1)er pli" !)
>    print(f"(i + 1)er pli : {paquetA[i]} > {paquetB[i]} donc A gagne 1 point")
>    # ✅ Version corrigée (avec accolades {} et attention au copier-coller sur le else !)
>    print(f"{i + 1}er pli : {paquetA[i]} > {paquetB[i]} donc A gagne 1 point")
>    ```
> 2. **Incrémentation inutile de la variable de boucle `for`** (`MATH/Python/jeu.py`) :
>    ```python
>    # ❌ Inutile : range(1000) réaffecte k à chaque tour de boucle !
>    for k in range(1000):
>        i = randint(1, 6)
>        if i == 6:
>            scoreA += 1
>            k += 1  # N'a aucun effet sur le tour suivant
>    # ✅ Version propre : utilise _ si l'indice ne sert pas
>    for _ in range(1000):
>        if randint(1, 6) == 6:
>            scoreA += 1
>    ```
> 3. **Confusion compteur vs accumulateur** (`MATH/Python/module1.py`) :
>    ```python
>    # ❌ Tu ajoutais 1 au lieu de i (tu comptais les ventes au lieu de les additionner -> moyenne = 1.0 !)
>    SOMME = SOMME + 1
>    # ✅ Pour sommer les valeurs des fortes ventes :
>    SOMME += i
>    ```
> 4. **Division par zéro non protégée** (`MATH/Projet/QuizMathFariat/main.py`) :
>    `y = randint(0, 100)` puis `answer = calcul[0] / calcul[1]`. Si `y == 0` et l'opérateur est `/`, le programme lève `ZeroDivisionError` !
>    **Correction** : tirer `y = randint(1, 100)` pour la division, ou relancer le tirage si `y == 0`.
> 5. **Import sauvage `from random import *`** (`CCF_BLANC1.py`, `jeu.py`) :
>    Pollue l'espace de noms global et risque d'écraser des fonctions existantes. Préfère toujours `import random` (puis `random.randint(...)`) ou `from random import randint`.

---

## 🔗 Liens connexes
- [[00 - Index Python|Index Python]]
- [[00 - Accueil]]
- [[Python - Fonctions, Récursivité et Lambdas]]
- [[Python - Structures de Données (Listes, Dicts, Sets, Slicing)]]
- [[Python - Fichiers, JSON, Dates, SMTP et SQLite]]

> [!nav] Continuer la lecture
> [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[Python - Fonctions, Récursivité et Lambdas|Fonctions & Lambdas →]]
