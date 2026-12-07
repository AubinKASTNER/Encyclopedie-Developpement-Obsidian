---
langage: C++
categorie: POO
niveau: Intermédiaire
tags:
  - cpp
  - poo
  - heritage
  - polymorphisme
  - virtual
  - exceptions
projets_bts:
  - Date
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] · [[10 - C++ - Classes|← Classes]]

# C++ — Héritage & Polymorphisme

> [!info] Pourquoi du comment
> En C++, l'héritage permet de spécialiser une classe (`class DateFrance : public Date`), mais le **polymorphisme est opt-in** : contrairement au Java, il faut explicitement déclarer une méthode **`virtual`** dans la classe mère (et **`override`** dans la fille) pour que l'appel s'adapte dynamiquement au type réel de l'objet.

---

## 1. Héritage et Polymorphisme (`virtual` / `override`)

```cpp
class DateFrance : public Date // Héritage public ("est un")
{
public:
    // Appel explicite du constructeur parent dans la liste d'initialisation !
    DateFrance(int jj = 1, int mm = 1, int aa = 2020) : Date(aa, mm, jj) {}

    // override vérifie à la compilation que la méthode correspond bien à un virtual du parent
    void Affiche() const override
    {
        cout << "Date FR : " << jour << "/" << mois << "/" << annee << endl;
    }
};
```

### Pourquoi `virtual` + destructeur virtuel sont cruciaux ?
En C++, le polymorphisme ne fonctionne **que via un pointeur (`Date*`) ou une référence (`Date&`)** ET uniquement si la méthode est **`virtual`** :

```cpp
void afficherQuelconque(const Date &d)
{
    d.Affiche(); // Appelle Date::Affiche() OU DateFrance::Affiche() grâce à virtual !
}
```
Si la classe mère n'a pas `virtual ~Date()`, faire `delete ptrDate;` sur une `DateFrance` détruite via un `Date*` ne lancerait pas `~DateFrance()` (fuite mémoire / comportement indéfini).

---

## 2. Gestion des exceptions (`try / catch / throw`)

```cpp
#include <stdexcept>

try
{
    if (mois < 1 || mois > 12)
        throw invalid_argument("Mois invalide (doit être entre 1 et 12).");
}
catch (const invalid_argument &e)
{
    cerr << "Erreur : " << e.what() << endl;
}
```

---

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`Date/gestionDate2026.cpp`**, tu as spécialisé `Date` avec `class dateFrance : public Date`, en redéfinissant `Affiche()` (format `JJ/MM/AAAA`) et en ajoutant `AfficheMois()` :
> ```cpp
> class dateFrance : public Date
> {
> public:
>     dateFrance();
>     dateFrance(int jj, int mm, int aa);
>     ~dateFrance();
>     void Affiche();
>     void AfficheMois();
> };
> ```

> [!warning] Point de vigilance — Appeler le constructeur parent dans la liste d'initialisation
> Dans un constructeur de classe fille, sans `: Date(aa, mm, jj)`, C++ appelle d'abord `Date::Date()` (qui initialise des valeurs par défaut), avant d'exécuter le corps du constructeur enfant (double initialisation inutile). Passe toujours par la **liste d'initialisation** `: Date(aa, mm, jj)` !

---

> [!nav] Continuer la lecture
> [[10 - C++ - Classes|← Classes]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]]
