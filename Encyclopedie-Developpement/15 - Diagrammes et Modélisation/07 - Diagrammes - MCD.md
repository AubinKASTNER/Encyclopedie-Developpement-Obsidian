---
langage: Diagrammes & Modélisation
categorie: Modélisation Merise
niveau: Fondamental
tags:
  - merise
  - mcd
  - dictionnaire-donnees
  - cardinalites
  - bts-sio
projets_bts:
  - eduQuiz
  - LOCAFLOT
  - Hôtel Neptune
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[06 - Diagrammes - États|← États]] [[08 - Diagrammes - MLD et MPD|MLD et MPD →]]

# 🗂️ Diagrammes — Merise : Dictionnaire de Données et MCD

> [!info] Pourquoi du comment
> **Merise** est la méthode de référence en France et en BTS SIO pour concevoir une **base de données relationnelle** propre, sans redondance et sans anomalie. Elle décompose la conception en quatre étapes rigoureuses : **Règles de gestion & Dictionnaire** → **MCD** → **MLD** → **MPD**.

---

## 1. Étape 1 — Règles de gestion et Dictionnaire des données

Avant de tracer le moindre rectangle, on extrait du cahier des charges les **règles de gestion** (contraintes métier qui dictent les cardinalités), puis on recense toutes les données élémentaires dans un **dictionnaire des données**.

### Exemples de règles de gestion (eduQuiz)
- **RG1** : Un utilisateur possède exactement un rôle (`Étudiant`, `Formateur`, `Administrateur`). Un rôle peut être attribué à zéro ou plusieurs utilisateurs.
- **RG2** : Un étudiant appartient à une classe ; un formateur ou un administrateur peut n'être rattaché à aucune classe (`0,1`).
- **RG3** : Un étudiant peut passer zéro ou plusieurs QCM ; un QCM peut être passé par zéro ou plusieurs étudiants. Chaque passage mémorise la **note obtenue** et la **date de passage**.

### Tableau modèle du Dictionnaire des données

Un dictionnaire épuré respecte trois règles : **aucune donnée calculée** (ex. on ne stocke pas une moyenne de classe), **aucun synonyme** (un seul nom par donnée) et **aucun polysème** (un nom unique pour deux concepts différents).

| Code (Nom) | Signification | Type | Taille | Contrainte / Règle de gestion |
| :--- | :--- | :--- | :--- | :--- |
| `idUtilisateur` | Identifiant unique d'un utilisateur | Numérique (ENTIER) | — | Clé primaire, auto-incrémentée |
| `prenomUtilisateur` | Prénom de l'utilisateur | Alphabétique | 50 | Obligatoire (`NOT NULL`) |
| `nomUtilisateur` | Nom de famille | Alphabétique | 50 | Obligatoire (`NOT NULL`) |
| `emailUtilisateur` | Adresse e-mail de connexion | Alphanumérique | 150 | Obligatoire, **Unique** (`UNIQUE`) |
| `mdpUtilisateur` | Mot de passe haché (`bcrypt` / `Argon2`) | Alphanumérique | 255 | Obligatoire, jamais stocké en clair |
| `dateDebutQcm` | Date et heure d'ouverture du QCM | Date/Heure | — | Obligatoire |
| `dateFinQcm` | Date et heure de fermeture du QCM | Date/Heure | — | Obligatoire, `> dateDebutQcm` |
| `noteObtenue` | Note obtenue par un étudiant à un QCM | Décimal | (4,2) | Comprise entre `0.00` et `20.00` |
| `estValide` | Indique si le QCM est publié par le formateur | Booléen | 1 | Défaut `0` (brouillon) |

---

## 2. Étape 2 — Le MCD (Modèle Conceptuel de Données)

Le **MCD** représente les données de façon totalement **indépendante de la technologie SQL** :
- **Entité** (rectangle) : objet métier (ex. `UTILISATEUR`, `QCM`, `FORMATION` dans **JPO**, `CHAMBRE` dans **Hôtel Neptune**).
- **Identifiant** : propriété <u>soulignée</u> en haut de l'entité qui identifie chaque occurrence de façon unique.
- **Association** (ovale / hexagone) : verbe reliant deux (ou plusieurs) entités. Elle peut **porter des propriétés** si et seulement si l'association est de type **N-N** (ex. `noteObtenue` et `datePassage` sur `passer` dans **eduQuiz**, ou `dateLocation` sur `louer` dans **LOCAFLOT**).
- **Cardinalités Merise** : couple `(min, max)` placé sur chaque patte reliant une entité à une association :
  - `0,1` : au minimum 0, au maximum 1.
  - `1,1` : exactement 1.
  - `0,n` : zéro ou plusieurs.
  - `1,n` : au moins 1, jusqu'à plusieurs.

> [!warning] PIÈGE MAJEUR D'EXAMEN — Sens des cardinalités : Merise vs UML !
> C'est l'inversion la plus fréquente entre le cours de BDD et le cours de POO ! Les cardinalités sont placées **à l'exact opposé** :
>
> - **En Merise (MCD)**, la cardinalité se lit **depuis l'entité proche** : on se place dans `UTILISATEUR` et on regarde vers `CLASSE` → *« Un utilisateur appartient à **0 ou 1** classe »* → on écrit **`0,1` du côté d'`UTILISATEUR`** !
> - **En UML (Diagramme de classes)**, la multiplicité se place **du côté de la cible** → *« Un utilisateur appartient à **0 ou 1** classe »* → on écrit **`0..1` du côté de `CLASSE`** !

Voici le comparatif visuel à retenir pour toujours :

```text
MERISE (MCD) :   [UTILISATEUR] ──(0,1)── <appartenir> ──(0,n)── [CLASSE]
                 (un utilisateur a 0..1 classe)       (une classe a 0..n utilisateurs)

UML (Classes) :  [Utilisateur] ───────── 0..*      0..1 ─────── [Classe]
                 (une classe a 0..* utilisateurs)     (un utilisateur a 0..1 classe)
```

---

> [!nav] Continuer la lecture
> [[06 - Diagrammes - États|← États]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[08 - Diagrammes - MLD et MPD|MLD et MPD →]]
