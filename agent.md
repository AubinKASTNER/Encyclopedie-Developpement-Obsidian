# AGENTS / Guide pour les agents IA — Encyclopédie du Développement (Obsidian)

Ce fichier définit les **règles strictes d'architecture, de rédaction, de navigation et de vérification** que tout agent IA doit respecter lorsqu'il ajoute, modifie ou maintient des fiches dans ce coffre Obsidian (`Encyclopedie-Developpement/`).

---

## 1. Architecture du coffre

Tout le contenu de l'encyclopédie vit **exclusivement dans `Encyclopedie-Developpement/`** :

```text
Encyclopedie-Developpement/            # Racine du dépôt Git (hors coffre Obsidian)
├── agent.md                           # Ce fichier (invisible dans Obsidian)
├── README.md                          # Documentation GitHub (invisible dans Obsidian)
├── .gitignore                         # Ignore Encyclopedie-Developpement/.obsidian/workspace.json & cache
└── Encyclopedie-Developpement/        # LE COFFRE OBSIDIAN (uniquement l'encyclopédie)
    ├── .obsidian/
    │   ├── appearance.json            # Thème (Primary Simplified), ruban, snippet dashboard
    │   ├── graph.json                 # Groupes de couleurs (path:"XX - ...") & forces
    │   └── snippets/dashboard.css     # Styles globaux (boutons, lisibilité texte & code)
    ├── 00 - Sommaire/
    │   ├── 00 - Accueil.md            # Menu principal en boutons (cssclasses: [dashboard])
    │   └── 00 - Index par Catégorie.md# Comparatif transversal inter-langages
    ├── 01 - C♯/                       # ⚠️ Utiliser ♯ (U+266F), JAMAIS # ASCII !
    ├── 02 - VB.NET/
    ├── ...
    ├── 15 - Diagrammes et Modélisation/
    ├── 16 - OS/Linux/                 # ⚠️ OS toujours isolé de la conception !
    ├── 17 - Docker/
    └── 18 - Apache/
```

### Règles de classement impératives
- **Index toujours en tête de dossier** : chaque fiche d'index de chapitre doit être nommée **`00 - Index <Chapitre>.md`** (préfixe `00 - `) afin d'apparaître systématiquement tout en haut de son dossier dans l'explorateur alphabétique d'Obsidian.
- **Séparation OS vs Conception** : le dossier `16 - OS/` (Linux, etc.) est **strictement séparé** de `15 - Diagrammes et Modélisation/` (aucun lien direct de contenu entre les fiches OS et Conception).
- **Liens bidirectionnels BDD ↔ Diagrammes** : toute fiche de modélisation de données (Merise MCD/MLD/MPD, Classes UML persistantes) doit être reliée **dans les deux sens** aux fiches de `08 - SQL & Bases de Données/`.
- **Caractères interdits dans les noms de notes Obsidian** : ne **jamais** utiliser `#`, `^`, `[`, `]`, `|`, `:`, `*`, `?`, `"`, `<`, `>` dans un nom de fichier `.md` (`#` casse les ancres `[[Note#Titre]]` dans Obsidian). Pour C#, utiliser le symbole **`♯` (U+266F)** dans les noms de fichiers + ajouter un `aliases: ["C# - ..."]` dans le YAML.

---

## 2. Format obligatoire d'une fiche

### Frontmatter YAML
Chaque note de `Encyclopedie-Developpement/` commence obligatoirement par un bloc YAML valide :

```yaml
---
langage: <Nom du chapitre>
categorie: <Fondamentaux | POO | Base de données | Sécurité | Architecture | DevOps | Index | ...>
niveau: <Fondamental | Intermédiaire | Avancé>
tags:
  - <tag-en-minuscules>
projets_bts:
  - <Nom du projet réel si applicable>
---
```

### Barres de navigation (`> [!nav]`)
1. **En haut de chaque `00 - Index <Chapitre>.md`** (juste après le frontmatter) : barre globale avec `[[00 - Accueil|Accueil]]`, `[[00 - Index par Catégorie|Par Catégorie]]` et tous les `00 - Index` existants.
2. **En haut de chaque fiche de contenu** :
   ```markdown
   > [!nav] Navigation
   > [[00 - Accueil|Accueil]] [[00 - Index <Chapitre>|Index <Chapitre>]] [[00 - Index par Catégorie|Catégories]] · [[<FichePrec>|← <Label>]] [[<FicheSuiv>|<Label> →]]
   ```
3. **En bas de chaque fiche de contenu** :
   ```markdown
   > [!nav] Continuer la lecture
   > [[<FichePrec>|← <Label>]] [[00 - Index <Chapitre>|Index <Chapitre>]] [[00 - Accueil|Accueil]] [[<FicheSuiv>|<Label> →]]
   ```

---

## 3. Qualité rédactionnelle, code & Mermaid

- **Ton** : français clair, rigoureux, pédagogue, tutoiement (*« tu as pratiqué… »*).
- **Structure type** :
  1. `> [!info] Pourquoi du comment` (le *pourquoi*, le *comment*, le *quand*)
  2. Explications progressives + exemples complets commentés
  3. `> [!example] Dans tes projets BTS` (uniquement si un vrai projet existe — **ne jamais inventer de projet BTS fictif**)
  4. `> [!warning] Point de vigilance` (erreurs classiques ou pièges réels corrigés)
  5. `## 🔗 Liens connexes` + barre `> [!nav] Continuer la lecture`
- **Lisibilité du texte** : paragraphes courts (< 400 caractères), listes à puces et tableaux comparatifs.
- **Lisibilité du code** :
  - **Ne pas placer de gros blocs de code à l'intérieur d'un callout (`> \`\`\``)** : toujours écrire les blocs de code au niveau racine.
  - **Toujours spécifier le langage PrismJS** sur chaque bloc de code (`csharp`, `vbnet`, `cpp`, `python`, `php`, `javascript`, `typescript`, `rust`, `go`, `sql`, `html`, `css`, `json`, `yaml`, `xml`, `bash`, `dockerfile`, `apacheconf`, `twig`, `toml`, `text`). Ne jamais laisser un bloc ```` ``` ```` sans langage ni utiliser `apache` (utiliser `apacheconf`).
- **Diagrammes Mermaid** :
  - Utiliser uniquement les types supportés par Obsidian : `flowchart`, `sequenceDiagram`, `classDiagram`, `stateDiagram-v2`, `erDiagram`.
  - Mettre entre guillemets les labels contenant parenthèses/caractères spéciaux, et utiliser `<br/>` (jamais `\n` littéral) pour les sauts de ligne dans un label.

---

## 4. Checklist obligatoire lors de l'ajout d'un nouveau chapitre

Quand tu ajoutes un nouveau dossier `Encyclopedie-Developpement/XX - <Nom>/`, tu **dois** mettre à jour :
1. **`Encyclopedie-Developpement/00 - Sommaire/00 - Accueil.md`** : compteur de fiches/chapitres, barre `[!nav]`, carte repliable du chapitre et cartes de catégories.
2. **`Encyclopedie-Developpement/00 - Sommaire/00 - Index par Catégorie.md`** : barre `[!nav]` et sections thématiques concernées.
3. **Tous les `00 - Index *.md` existants** : ajouter `[[00 - Index <Nom>|<Nom>]]` dans leur barre `> [!nav] Navigation`.
4. **`Encyclopedie-Developpement/.obsidian/graph.json`** : ajouter un `colorGroups` dédié avec `path:"XX - <Nom>"` (relatif à `Encyclopedie-Developpement/`, racine du coffre Obsidian).
5. **`README.md`** : mettre à jour le compteur global et le tableau des chapitres (en liens Markdown relatifs compatibles GitHub).
6. **Audit automatisé obligatoire** avant de conclure :
   - **0 doublon** de nom de note
   - **0 frontmatter YAML invalide**
   - **0 bloc de code non fermé ou non typé**
   - **0 fiche sans barre `> [!nav]`**
   - **0 lien interne `[[...]]` cassé**
   - **0 fiche orpheline** (sans lien entrant)
   - **0 lien brisé** dans `README.md`
