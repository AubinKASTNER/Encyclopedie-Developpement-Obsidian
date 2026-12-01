---
langage: C++
categorie: POO
niveau: Intermédiaire
tags:
  - cpp
  - poo
  - classes
  - surcharge
  - heritage
  - polymorphisme
  - virtual
projets_bts:
  - Date
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[C++ - Tableaux 1D-2D et Conteneurs STL|← Tableaux & STL]]

# C++ — POO (Classes, Surcharge et Héritage)

> [!info] Pourquoi du comment
> La POO en **C++** repose sur les mêmes piliers qu'en C# (encapsulation, constructeurs, surcharge, héritage, polymorphisme), mais avec une syntaxe et des mécanismes propres au langage : **déclaration de classe suivie d'un `;`**, définition des méthodes hors classe avec l'opérateur de résolution de portée **`::`**, **destructeur déterministe (`~NomClasse()`)**, listes d'initialisation, qualification **`const`** et polymorphisme opt-in avec **`virtual` / `override`**.

---

## 1. Anatomie d'une classe C++ moderne

```cpp
#include <iostream>
#include <stdexcept>
using namespace std;

class Date
{
protected: // Accessible aux classes filles (ex: dateFrance), mais caché de l'extérieur !
    int jour;
    int mois;
    int annee;

public:
    // Constructeur avec liste d'initialisation (plus rapide et obligatoire pour const/références)
    Date(int aa = 2020, int mm = 1, int jj = 1) : jour(jj), mois(mm), annee(aa) {}

    // Destructeur VIRTUEL obligatoire dès que la classe peut être héritée !
    virtual ~Date() = default;

    // Méthodes const : garantissent qu'elles ne modifient PAS l'objet !
    int getJour() const { return jour; }
    int getMois() const { return mois; }
    int getAnnee() const { return annee; }

    // Méthode virtuelle → active le polymorphisme dynamique
    virtual void Affiche() const
    {
        cout << "Date US : " << annee << "/" << mois << "/" << jour << endl;
    }

    // Surcharge de méthode (3 signatures différentes)
    void rajout(int jj);
    void rajout(int jj, int mm);
    void rajout(int jj, int mm, int aa);

    // Surcharge d'opérateur (spécificité très élégante du C++ !)
    bool operator>(const Date &autre) const;
}; // ⚠️ Point-virgule OBLIGATOIRE après une classe en C++ !
```

### Définition hors classe (`Date::`) et Liste d'initialisation
- `void Date::Affiche() const { ... }` lie l'implémentation à la classe `Date`.
- La **liste d'initialisation** `: jour(jj), mois(mm), annee(aa)` initialise directement les attributs avant d'entrer dans le corps `{ ... }` du constructeur, au lieu de les construire par défaut puis de les écraser.

---

## 2. Héritage et Polymorphisme (`virtual` / `override`)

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

### Pourquoi `virtual` + `override` + destructeur virtuel sont cruciaux ?
En C++, le polymorphisme ne fonctionne **que via un pointeur (`Date*`) ou une référence (`Date&`)** ET uniquement si la méthode est **`virtual`** :

```cpp
void afficherQuelconque(const Date &d)
{
    d.Affiche(); // Appelle Date::Affiche() OU DateFrance::Affiche() grâce à virtual !
}
```
Si la classe mère n'a pas `virtual ~Date()`, faire `delete ptrDate;` sur une `DateFrance` détruite via un `Date*` ne lancerait pas `~DateFrance()` (fuite mémoire / comportement indéfini).

---

## 3. Compléments essentiels du C++ moderne

- **`struct` vs `class`** : en C++, la **seule différence** est la visibilité par défaut (`public` pour `struct`, `private` pour `class`). On utilise `struct` pour un simple regroupement de données (ex. `struct Eleve { string nom; string prenom; bool present; };`).
- **`enum class`** (C++11) : énumération fortement typée qui ne pollue pas l'espace global :
  ```cpp
  enum class Mois { Janvier = 1, Fevrier, Mars, Avril };
  Mois m = Mois::Mars;
  ```
- **Exceptions (`try / catch / throw`)** :
  ```cpp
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

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> **`Date/gestionDate2026.cpp`** (`C:\BTS\TP\****\C++\Date\gestionDate2026.cpp`) est ton projet phare de POO en C++ (618 lignes !) :
> - Déclaration de `class Date` avec `public:` / `private:`, constructeurs surchargés `Date()` et `Date(int aa, int mm, int jj)`, destructeur `~Date()`, et pointeur `this`.
> - Définition de toutes les méthodes hors classe avec `Date::...` (`bissextile()`, `totJourAnnee()`, `NbjourAnnee()`, `CtrlDate()`).
> - **Surcharge de méthode** : `rajout(int jj)`, `rajout(int jj, int mm)`, `rajout(int jj, int mm, int aa)`.
> - **Passage d'objet en paramètre** : `bool Date::compareDate(Date AutreDate)` *(à optimiser avec `const Date &AutreDate` pour éviter la copie !)*
> - **Héritage** : `class dateFrance : public Date`, redéfinition de `Affiche()` (format `JJ/MM/AAAA`) et ajout de `AfficheMois()` :
>
> ```cpp
> // Extrait réel de gestionDate2026.cpp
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

---

## 5. Points de vigilance (bugs réels repérés dans `gestionDate2026.cpp` !)

> [!warning] Point de vigilance — 3 bugs réels dans `gestionDate2026.cpp` !
>
> 1. **🔥 Faute de signe fatale dans `rajout(...)` (lignes 260, 302 et 347)** :
>    ```cpp
>    // ❌ BUG RÉEL : "-= - 28" fait jour = jour - (-28) = jour + 28 !! (BOUCLE INFINIE en février non bissextile !)
>    else
>    {
>        jour -= - 28;
>        mois++;
>    }
>    ```
>    **✅ Correction** : `jour -= 28;` (et évite de dupliquer toute la logique dans les 3 surcharges : `rajout(jj, mm)` peut simplement ajouter `mois += mm;` puis appeler `rajout(jj);` !).
>
> 2. **💥 Fonction non-`void` sans `return` dans `compteJourDate` (lignes 384-405)** :
>    `int Date::compteJourDate(Date AutreDate)` déclare retourner un `int`, mais ne contient **aucun `return`** ! En C++, c'est un *Undefined Behavior* qui renvoie une valeur mémoire aléatoire. Active toujours les avertissements du compilateur (`-Wall -Wextra`) pour repérer cela immédiatement.
>
> 3. **Double construction inutile dans `dateFrance::dateFrance(int jj, int mm, int aa)` (ligne 420)** :
>    Sans `: Date(aa, mm, jj)`, C++ appelle d'abord `Date::Date()` (qui met `1/1/2020`), puis ton constructeur écrase tout avec `setJour`, `setMois`, `setAnnee`. La liste d'initialisation `: Date(aa, mm, jj)` est plus propre et plus efficace !
>
> 4. **Astuce pro pour `AfficheMois()` (lignes 449-496)** : au lieu de 12 `if` successifs, utilise un simple tableau constant :
>    ```cpp
>    static const string nomsMois[12] = {
>        "Janvier", "Fevrier", "Mars", "Avril", "Mai", "Juin",
>        "Juillet", "Aout", "Septembre", "Octobre", "Novembre", "Decembre"
>    };
>    if (getMois() >= 1 && getMois() <= 12)
>        cout << "Nous sommes en " << nomsMois[getMois() - 1] << endl;
>    ```

---

## 🔗 Liens connexes
- [[00 - Index C++|Index C++]]
- [[00 - Accueil]]
- [[C++ - Fonctions, Références et Pointeurs]]
- [[C++ - Tableaux 1D-2D et Conteneurs STL]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[C♯ - Héritage, Polymorphisme et Interfaces]]
- [[Python - POO en Python]]

> [!nav] Continuer la lecture
> [[C++ - Tableaux 1D-2D et Conteneurs STL|← Tableaux & STL]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]]
