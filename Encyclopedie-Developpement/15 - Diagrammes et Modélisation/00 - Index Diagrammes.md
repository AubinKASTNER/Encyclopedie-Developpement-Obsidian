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
| Qui interagit avec mon système (boîte noire) ? | Analyse / UML | Statique | **Contexte statique** | [[01 - Diagrammes - Contexte]] |
| Quels flux de données entrent et sortent ? | Analyse / Merise | Dynamique | **Contexte dynamique (Flux)** | [[01 - Diagrammes - Contexte]] |
| Que permet de faire l'application aux utilisateurs ? | **UML** | Fonctionnelle | **Cas d'utilisation (Use Case)** | [[02 - Diagrammes - Use Case]] |
| Quelles classes, attributs et relations coder en POO ? | **UML** | Statique / Structurelle | **Diagramme de classes** | [[03 - Diagrammes - Classes]] |
| Dans quel ordre les objets/acteurs échangent-ils ? | **UML** | Dynamique | **Diagramme de séquence** | [[04 - Diagrammes - Séquence]] |
| Comment s'enchaînent les étapes d'un processus métier ? | **UML** | Dynamique | **Diagramme d'activité** | [[05 - Diagrammes - Activité]] |
| Par quels états passe un objet au cours de sa vie ? | **UML** | Dynamique | **Diagramme d'états-transitions** | [[06 - Diagrammes - États]] |
| Comment recenser les données et concevoir le MCD ? | **Merise** | Données | **Dictionnaire & MCD** | [[07 - Diagrammes - MCD]] |
| Comment passer au MLD/MPD et normaliser en 3FN ? | **Merise** | Données | **MLD, MPD & Normalisation** | [[08 - Diagrammes - MLD et MPD]] |
| Quand livrer chaque tâche et où est le chemin critique ? | **Gestion de projet** | Planning | **Gantt & Réseau PERT / MPM** | [[09 - Diagrammes - Gantt et PERT]] |
| Comment mes serveurs et couches applicatives communiquent ? | **UML / Infra** | Architecture | **Composants & Déploiement** | [[10 - Diagrammes - Architecture]] |

---

## 🗺️ Parcours de cours progressif (10 fiches)

### Phase 1 — Cadrer le besoin et le périmètre
1. [[01 - Diagrammes - Contexte]] — Délimiter le système en boîte noire, recenser acteurs/multiplicités et cartographier les flux entrants/sortants.
2. [[02 - Diagrammes - Use Case]] — Décrire le *quoi*, maîtriser `<<include>>` / `<<extend>>` et rédiger une fiche descriptive textuelle complète.

### Phase 2 — Concevoir la structure et le comportement (UML)
3. [[03 - Diagrammes - Classes]] — Passer du modèle objet au code réel (C#, PHP) : visibilités, agrégation, composition, héritage et interfaces.
4. [[04 - Diagrammes - Séquence]] — Échanges chronologiques (DSS vs détaillé), fragments `alt`/`opt`/`loop`/`ref` et flux complet eduQuiz.
5. [[05 - Diagrammes - Activité]] — Workflows métier, décisions, parallélisme (*fork/join*) et couloirs d'activité (*swimlanes*).
6. [[06 - Diagrammes - États]] — Cycle de vie d'un objet métier (`événement [garde] / action`) et comparatif des diagrammes dynamiques.

### Phase 3 — Modéliser les données (Merise)
7. [[07 - Diagrammes - MCD]] — Règles de gestion, dictionnaire des données, MCD et sens des cardinalités Merise vs UML.
8. [[08 - Diagrammes - MLD et MPD]] — 4 règles de passage MCD→MLD, normalisation 1FN/2FN/3FN, MPD et étude de cas des 13 tables d'**eduQuiz**.

### Phase 4 — Piloter le projet et documenter l'architecture
9. [[09 - Diagrammes - Gantt et PERT]] — Planification Gantt, calculs PERT/MPM, marges totale/libre et chemin critique.
10. [[10 - Diagrammes - Architecture]] — Architecture 3-tiers / LAMP, déploiement sécurisé et checklist soutenance E5/E6.

---

## 📂 Ancrage dans tes vrais projets BTS

> [!example] Dans tes projets BTS
> Tu as déjà mobilisé la plupart de ces diagrammes dans tes TP et Ateliers Professionnels :
>
> | Projet BTS | Fichiers / Supports concernés | Modélisations pratiquées | Fiches associées |
> | :--- | :--- | :--- | :--- |
> | **eduQuiz** (AP PHP) | `docs/technique/conception.md` | Contexte statique, Use Case, Séquence, MCD, MLD (13 tables), Architecture MVC | [[01 - Diagrammes - Contexte]] · [[02 - Diagrammes - Use Case]] · [[04 - Diagrammes - Séquence]] · [[08 - Diagrammes - MLD et MPD]] · [[10 - Diagrammes - Architecture]] |
> | **BTS-BLANC Atelier** (C#) | `ClAtelier`, `ClVehicule`, `ClVehiculeSousGarantie`, `ClEntretien`, `ClEntretienType` | Diagramme de classes UML : héritage, composition, agrégation et associations | [[03 - Diagrammes - Classes]] |
> | **Crédit Céleste** (C# / Réseau) | `CreditCeleste`, `CreditCeleste2partie`, Packet Tracer | POO multi-classes et schémas d'architecture réseau | [[03 - Diagrammes - Classes]] · [[10 - Diagrammes - Architecture]] |
> | **LOCAFLOT** (SQL) | Bases & requêtes de location | MCD / MLD avec table d'association porteuse (`louer`) | [[07 - Diagrammes - MCD]] · [[08 - Diagrammes - MLD et MPD]] |
> | **Hôtel Neptune** (BDD) | `TP1_neptune`, `TP_decouverte_Neptune` | Dictionnaire de données, MCD, MLD et intégrité référentielle | [[07 - Diagrammes - MCD]] · [[08 - Diagrammes - MLD et MPD]] |
> | **JPO** (AP Web/SQL) | `JPO/JPO.sql`, `JPO_resultat.php` | Flux formulaire → PHP → BDD, relation 1-N `FORMATION` ↔ `VISITEUR` | [[01 - Diagrammes - Contexte]] · [[08 - Diagrammes - MLD et MPD]] |
