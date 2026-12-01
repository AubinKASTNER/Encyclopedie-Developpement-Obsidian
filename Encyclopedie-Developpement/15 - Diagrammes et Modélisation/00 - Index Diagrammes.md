---
langage: Diagrammes & Modélisation
categorie: Index
niveau: Fondamental
tags:
  - modelisation
  - uml
  - merise
  - diagrammes
  - conception
  - gestion-projet
  - bts-sio
projets_bts:
  - eduQuiz
  - BTS-BLANC Atelier
  - Crédit Céleste
  - LOCAFLOT
  - Hôtel Neptune
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 📐 Index — Diagrammes et Modélisation (UML, Merise & Gestion de Projet)

> [!info] Pourquoi du comment
> Avant d'écrire la première ligne de code ou la première table SQL, un développeur **modélise**. Un bon diagramme aligne le client, l'équipe et l'architecture technique : il lève les ambiguïtés, évite les erreurs coûteuses en cours de développement et constitue le cœur des dossiers techniques en **BTS SIO (épreuves E5 et E6)**.

---

## 🧭 Tableau maître : quel diagramme pour quel besoin ?

| Question à laquelle tu veux répondre | Famille | Vue | Diagramme recommandé | Fiche du cours |
| :--- | :--- | :--- | :--- | :--- |
| Qui interagit avec mon système (boîte noire) ? | Analyse / UML | Statique | **Contexte statique** | [[Diagrammes - Contexte Statique et Dynamique]] |
| Quels flux de données entrent et sortent ? | Analyse / Merise | Dynamique | **Contexte dynamique (Flux)** | [[Diagrammes - Contexte Statique et Dynamique]] |
| Que permet de faire l'application aux utilisateurs ? | **UML** | Fonctionnelle | **Cas d'utilisation (Use Case)** | [[Diagrammes - Cas d'Utilisation (Use Case UML)]] |
| Quelles classes, attributs et relations coder en POO ? | **UML** | Statique / Structurelle | **Diagramme de classes** | [[Diagrammes - Diagramme de Classes UML]] |
| Dans quel ordre les objets/acteurs échangent-ils ? | **UML** | Dynamique | **Diagramme de séquence** | [[Diagrammes - Séquence, Activité et États-Transitions]] |
| Comment s'enchaînent les étapes d'un processus métier ? | **UML** | Dynamique | **Diagramme d'activité** | [[Diagrammes - Séquence, Activité et États-Transitions]] |
| Par quels états passe un objet au cours de sa vie ? | **UML** | Dynamique | **Diagramme d'états-transitions** | [[Diagrammes - Séquence, Activité et États-Transitions]] |
| Comment structurer ma base de données relationnelle ? | **Merise** | Données | **Dictionnaire, MCD, MLD, MPD** | [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]] |
| Quand livrer chaque tâche et où est le chemin critique ? | **Gestion de projet** | Planning | **Gantt & Réseau PERT / MPM** | [[Diagrammes - Gestion de Projet (Gantt, PERT et Architecture)]] |
| Comment mes serveurs et couches applicatives communiquent ? | **UML / Infra** | Architecture | **Composants & Déploiement** | [[Diagrammes - Gestion de Projet (Gantt, PERT et Architecture)]] |

---

## 🗺️ Parcours de cours progressif (6 fiches)

### Phase 1 — Cadrer le besoin et le périmètre
1. [[Diagrammes - Contexte Statique et Dynamique]]
   Délimiter le système comme une boîte noire, recenser les acteurs humains et systèmes externes, puis cartographier les flux entrants et sortants.
2. [[Diagrammes - Cas d'Utilisation (Use Case UML)]]
   Décrire le *quoi* (fonctionnalités attendues par les acteurs), maîtriser `<<include>>`, `<<extend>>` et rédiger une fiche descriptive textuelle complète.

### Phase 2 — Concevoir la structure et le comportement (UML)
3. [[Diagrammes - Diagramme de Classes UML]]
   Passer du modèle objet au code réel (C#, PHP) : visibilités, associations, agrégation, composition, héritage et implémentation d'interfaces.
4. [[Diagrammes - Séquence, Activité et États-Transitions]]
   Modéliser le temps et la dynamique : échanges chronologiques (`alt`, `opt`, `loop`), workflows métier (*swimlanes*) et cycle de vie d'un objet métier.

### Phase 3 — Modéliser les données (Merise)
5. [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]]
   Des règles de gestion jusqu'au SQL : dictionnaire des données, MCD, cardinalités Merise vs UML, règles de passage au MLD, 1FN/2FN/3FN et étude de cas complète sur les 13 tables d'**eduQuiz**.

### Phase 4 — Piloter le projet et documenter l'architecture
6. [[Diagrammes - Gestion de Projet (Gantt, PERT et Architecture)]]
   Planifier avec Gantt, calculer le chemin critique et les marges en PERT/MPM, et schématiser une architecture 3-tiers / LAMP prête pour les soutenances E5/E6.

---

## 📂 Ancrage dans tes vrais projets BTS

> [!example] Dans tes projets BTS
> Tu as déjà mobilisé la plupart de ces diagrammes dans tes TP et Ateliers Professionnels :
>
> | Projet BTS | Fichiers / Supports concernés | Modélisations pratiquées |
> | :--- | :--- | :--- |
> | **eduQuiz** (AP PHP) | `docs/technique/conception.md` | Contexte statique, Cas d'utilisation, Séquence système, MCD, MLD (13 tables), Architecture MVC |
> | **BTS-BLANC Atelier** (C#) | `ClAtelier`, `ClVehicule`, `ClVehiculeSousGarantie`, `ClEntretien`, `ClEntretienType` | Diagramme de classes UML : héritage, composition, agrégation et associations |
> | **Crédit Céleste** (C# / Réseau) | `CreditCeleste`, `CreditCeleste2partie`, Packet Tracer | POO multi-classes et schémas d'architecture réseau |
> | **LOCAFLOT** (SQL) | Bases & requêtes de location | MCD / MLD avec table d'association porteuse (`louer`) |
> | **Hôtel Neptune** (BDD) | `TP1_neptune`, `TP_decouverte_Neptune` | Dictionnaire de données, MCD, MLD et intégrité référentielle |
> | **JPO** (AP Web/SQL) | `JPO/JPO.sql`, `JPO_resultat.php` | Flux formulaire → PHP → BDD, relation 1-N `FORMATION` ↔ `VISITEUR` |

---

## 🔗 Liens transversaux indispensables

- [[00 - Index SQL|Index SQL]] — Index complet SQL & Bases de Données
- [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)]] — Complément SQL centré sur l'intégrité et le SGBDR
- [[C♯ - POO - Classes, Encapsulation et Composition]] — Traduction concrète des classes UML en C#
- [[C♯ - Héritage, Polymorphisme et Interfaces]] — Traduction de l'héritage et des interfaces en C#
- [[PHP - Architecture MVC et Routage]] — Architecture logicielle mise en œuvre dans eduQuiz
- [[00 - Accueil]] · [[00 - Index par Catégorie]]
