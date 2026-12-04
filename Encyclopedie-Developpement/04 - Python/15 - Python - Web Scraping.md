---
langage: Python
categorie: Web & Interfaces Graphiques
niveau: Intermédiaire
tags:
  - python
  - web-scraping
  - requests
  - beautifulsoup
projets_bts:
  - ScrapperFariah
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[14 - Python - SQLite|← SQLite]] [[16 - Python - PySide6|PySide6 →]]

# Python — Web Scraping (`requests` & `BeautifulSoup`)

> [!info] Pourquoi du comment
> Python excelle pour **collecter automatiquement des données sur le Web** : le **web scraping** consiste à envoyer une requête HTTP GET vers une page web, récupérer son code HTML brut, puis parcourir son arbre DOM pour en extraire des données structurées.

---

## 1. Fonctionnement en 3 étapes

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

---

## 2. Rendre ton scraper robuste et respectueux (bonnes pratiques)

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

---

## 3. Point de vigilance

> [!warning] Point de vigilance — Éthique, légalité et limites du scraping
> - **Respecte `robots.txt`** (`https://site.com/robots.txt`) et les Conditions Générales d'Utilisation du site cible.
> - **Ne surcharge pas un serveur** : espace tes requêtes (`time.sleep(1)`) et vérifie d'abord s'il existe une **API officielle** (JSON), toujours plus fiable et propre que le scraping HTML.
> - **Protège les accès `.find()`** : si une balise manque sur une page, `div.find("h3")` renvoie `None` et `.text` lève `AttributeError`. Vérifie toujours que l'élément existe !
> - **Pages dynamiques JavaScript** : `requests` ne lance pas JavaScript. Si le contenu est injecté côté client (React/Vue), il faut soit interroger l'API JSON sous-jacente, soit utiliser **Playwright** / **Selenium**.

> [!nav] Continuer la lecture
> [[14 - Python - SQLite|← SQLite]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[16 - Python - PySide6|PySide6 →]]
