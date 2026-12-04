---
langage: Diagrammes & Modélisation
categorie: Gestion de Projet & Architecture
niveau: Intermédiaire
tags:
  - gestion-projet
  - gantt
  - pert
  - mpm
  - chemin-critique
  - bts-sio
projets_bts:
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[08 - Diagrammes - MLD et MPD|← MLD et MPD]] [[10 - Diagrammes - Architecture|Architecture →]]

# 📅 Diagrammes — Gestion de Projet (Gantt et PERT / MPM)

> [!info] Pourquoi du comment
> Concevoir un logiciel ne suffit pas : il faut aussi **piloter son calendrier**, estimer la durée minimale et détecter les tâches critiques qui ne tolèrent aucun retard. Les diagrammes de **Gantt** et **PERT / MPM** sont systématiquement attendus aux épreuves **BTS SIO E5 et E6**.

---

## 1. Le diagramme de Gantt

Le **diagramme de Gantt** visualise l'avancement d'un projet sur une **échelle de temps** (jours, semaines, sprints). Chaque tâche est représentée par une barre horizontale dont la longueur correspond à sa durée.

### Les 4 éléments indispensables d'un Gantt
1. **Les tâches** : découpées en lots cohérents (Analyse, Conception, Développement, Tests, Déploiement) avec un responsable.
2. **Les durées et dates** : date de début, date de fin et avancement réel vs prévu (pour repérer les dérives).
3. **Les dépendances (antériorités)** : flèches liant la fin d'une tâche au début de la suivante (lien *Fin → Début*).
4. **Les jalons (*milestones*)** : étapes clés de **durée 0** (losange `◆`), marquant une livraison ou une validation (ex. *Validation MCD*, *Mise en production*).

### Exemple de planning sur ton AP PHP (eduQuiz — 20 jours ouvrés)

| Code | Tâche | Antériorité | Durée | Sem. 1 (J1-J5) | Sem. 2 (J6-J10) | Sem. 3 (J11-J15) | Sem. 4 (J16-J20) |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **A** | Analyse & Cahier des charges | — | 3 j | `███..` | `.....` | `.....` | `.....` |
| **J1** | *◆ Jalon : Périmètre validé* | A | 0 j | `..◆..` | `.....` | `.....` | `.....` |
| **B** | Modélisation MCD/MLD & Base SQL | A | 4 j | `...██` | `██...` | `.....` | `.....` |
| **C** | Maquettes UI & Charte graphique | A | 2 j | `...██` | `.....` | `.....` | `.....` |
| **D** | Architecture MVC, Routeur & RBAC | B | 5 j | `.....` | `..███` | `██...` | `.....` |
| **E** | Intégration HTML/CSS des vues | C | 3 j | `.....` | `███..` | `.....` | `.....` |
| **F** | Développement QCM & Notation | D, E | 6 j | `.....` | `.....` | `..███` | `███..` |
| **G** | Tests fonctionnels & Doxygen | F | 2 j | `.....` | `.....` | `.....` | `...██` |
| **J2** | *◆ Jalon : Livraison v1.0* | G | 0 j | `.....` | `.....` | `.....` | `....◆` |

---

## 2. Le réseau PERT / MPM et le chemin critique

Le **diagramme de Gantt** est idéal pour lire un calendrier, mais le **réseau PERT** (*Program Evaluation and Review Technique*) ou **MPM** (*Méthode des Potentiels Métra*, où chaque tâche est un nœud) est l'outil mathématique qui permet de calculer la **durée minimale du projet**, les **marges** et le **chemin critique**.

### Les 4 formules clés à connaître par cœur (notation MPM)

Pour chaque tâche $i$ de durée $d(i)$ :

1. **Début au plus tôt** ($Dt$) — *passe avant (de gauche à droite)* :
   - Pour une tâche sans antériorité : $Dt = 0$.
   - Sinon : $Dt(i) = \max\big(Dt(p) + d(p)\big)$ pour tous les prédécesseurs $p$ de $i$.
2. **Début au plus tard** ($DT$) — *passe arrière (de droite à gauche)* :
   - Pour la fin du projet : $DT_{\text{fin}} = Dt_{\text{fin}}$.
   - Sinon : $DT(i) = \min\big(DT(s)\big) - d(i)$ pour tous les successeurs $s$ de $i$.
3. **Marge Totale ($MT$)** : retard maximal que peut prendre une tâche **sans retarder la fin du projet**.
   $$MT(i) = DT(i) - Dt(i)$$
4. **Marge Libre ($ML$)** : retard maximal que peut prendre une tâche **sans retarder le début au plus tôt de la tâche suivante**.
   $$ML(i) = \min_{s \in \text{succ}(i)}\big(Dt(s)\big) - Dt(i) - d(i)$$

> [!warning] Définition du Chemin Critique
> Le **chemin critique** est la suite ininterrompue des tâches dont la **marge totale est égale à 0** ($MT = 0$). **Tout retard** sur une tâche du chemin critique repousse d'autant la date de livraison finale du projet !

### Résolution complète étape par étape (projet eduQuiz)

Reprenons exactement les 7 tâches `A` à `G` du projet **eduQuiz** :

```mermaid
flowchart LR
    DEB(("Début<br/>0")) --> A["A : Analyse (3j)<br/>Tôt: 0 | Tard: 0<br/>MT = 0 ★"]
    A --> B["B : MCD/MLD/SQL (4j)<br/>Tôt: 3 | Tard: 3<br/>MT = 0 ★"]
    A --> C["C : Maquettes UI (2j)<br/>Tôt: 3 | Tard: 7<br/>MT = 4 | ML = 0"]
    B --> D["D : MVC & RBAC (5j)<br/>Tôt: 7 | Tard: 7<br/>MT = 0 ★"]
    C --> E["E : Vues HTML/CSS (3j)<br/>Tôt: 5 | Tard: 9<br/>MT = 4 | ML = 4"]
    D --> F["F : Modules QCM (6j)<br/>Tôt: 12 | Tard: 12<br/>MT = 0 ★"]
    E --> F
    F --> G["G : Tests & Docs (2j)<br/>Tôt: 18 | Tard: 18<br/>MT = 0 ★"]
    G --> FIN((("Fin<br/>20 jours")))

    style A stroke:#e53935,stroke-width:3px
    style B stroke:#e53935,stroke-width:3px
    style D stroke:#e53935,stroke-width:3px
    style F stroke:#e53935,stroke-width:3px
    style G stroke:#e53935,stroke-width:3px
```

### Tableau récapitulatif des calculs (à savoir reproduire en copie !)

| Tâche | Durée ($d$) | Prédécesseurs | Début au plus tôt ($Dt$) | Fin au plus tôt ($Ft$) | Début au plus tard ($DT$) | Fin au plus tard ($FT$) | Marge Totale ($MT$) | Marge Libre ($ML$) | Critique ? |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | 3 | — | 0 | 3 | 0 | 3 | **0** | 0 | **Oui** |
| **B** | 4 | A | 3 | 7 | 3 | 7 | **0** | 0 | **Oui** |
| **C** | 2 | A | 3 | 5 | 7 | 9 | 4 | 0 | Non |
| **D** | 5 | B | 7 | 12 | 7 | 12 | **0** | 0 | **Oui** |
| **E** | 3 | C | 5 | 8 | 9 | 12 | 4 | 4 | Non |
| **F** | 6 | D, E | **max(12, 8) = 12** | 18 | 12 | 18 | **0** | 0 | **Oui** |
| **G** | 2 | F | 18 | 20 | 18 | 20 | **0** | 0 | **Oui** |

**Lecture pédagogique des marges :**
- **Durée minimale du projet** : **20 jours**.
- **Chemin critique** : **`A → B → D → F → G`** (3 + 4 + 5 + 6 + 2 = 20 jours).
- **Différence subtile entre `C` et `E`** : la tâche `C` a une marge totale de **4 jours**, mais une marge libre de **0 jour** (si `C` prend 1 jour de retard, elle repousse immédiatement le début au plus tôt de `E`, mais ne retarde pas le projet tant que le cumul `C + E` ne dépasse pas 4 jours de retard). À l'inverse, `E` dispose de 4 jours de marge libre avant `F` (qui attend de toute façon `D` jusqu'au jour 12).

> [!tip] Piège classique en examen BTS SIO
> - En **passe avant** (dates au plus tôt), quand une tâche a plusieurs prédécesseurs (comme `F` après `D` et `E`), on prend toujours le **MAXIMUM** (on doit attendre que *tout* soit fini).
> - En **passe arrière** (dates au plus tard), quand une tâche a plusieurs successeurs (comme `A` avant `B` et `C`), on prend toujours le **MINIMUM** (pour ne retarder aucune branche suivante).

---

> [!nav] Continuer la lecture
> [[08 - Diagrammes - MLD et MPD|← MLD et MPD]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[10 - Diagrammes - Architecture|Architecture →]]
