# AGENTS / Guide pour les agents IA — Encyclopédie du Développement (Obsidian)

Ce fichier définit les **règles strictes d'architecture, de rédaction, de navigation et de vérification** que tout agent IA doit respecter lorsqu'il ajoute, modifie, supprime ou réorganise des fiches dans ce coffre Obsidian (`Encyclopedie-Developpement/`).

---

## 1. Architecture du coffre

Tout le contenu de l'encyclopédie vit **exclusivement dans `Encyclopedie-Developpement/`**, classé en **6 pôles thématiques** :

```text
Encyclopedie-Developpement/                   # Racine du dépôt Git (hors coffre Obsidian)
├── agent.md                                  # Ce fichier (invisible dans Obsidian)
├── README.md                                 # Documentation GitHub (TOUJOURS maintenue à jour !)
├── .gitignore                                # Ignore Encyclopedie-Developpement/.obsidian/workspace.json & cache
└── Encyclopedie-Developpement/               # LE COFFRE OBSIDIAN (uniquement l'encyclopédie)
    ├── .obsidian/
    │   ├── appearance.json                   # Thème (Primary Simplified), ruban, snippet dashboard
    │   ├── graph.json                        # Groupes de couleurs par chemin & forces
    │   └── snippets/dashboard.css            # Styles globaux (boutons, lisibilité texte & code)
    ├── 00 - Sommaire/
    │   └── 00 - Accueil.md                   # Menu principal unique (cssclasses: [dashboard])
    ├── 01 - Programmation/
    │   ├── C♯/                               # ⚠️ Utiliser ♯ (U+266F), JAMAIS # ASCII !
    │   ├── VB.NET/
    │   ├── C++/
    │   ├── Python/
    │   ├── PHP/
    │   ├── JavaScript/
    │   ├── HTML & CSS/
    │   ├── Rust/
    │   ├── TypeScript/
    │   ├── Go/
    │   └── Ruby/
    ├── 02 - Bases de Données/
    │   └── SQL/
    ├── 03 - Formats de Données/
    │   ├── JSON/
    │   ├── YAML/
    │   └── XML/
    ├── 04 - Conception & Modélisation/
    │   └── Diagrammes/
    ├── 05 - OS/
    │   └── Linux/
    └── 06 - Infrastructure & DevOps/
        ├── Docker/
        ├── Apache/
        └── Git/
```

### Règles de nommage et de classement impératives
- **Index toujours en tête de dossier** : `00 - Index <Chapitre>.md`.
- **Fiches atomiques courtes** : 1 fiche = 1 notion précise, nommée strictement **`NN - <Langage> - <Titre court>.md`** (ex. `01 - Ruby - Bases.md`, `02 - Ruby - Conditions.md`), où `NN` est l'ordre d'apprentissage sur 2 chiffres et `<Titre court>` fait 1 à 2 mots maximum.
- **Un seul sommaire global** : `00 - Sommaire/00 - Accueil.md` (ne **pas** recréer `00 - Index par Catégorie.md`).
- **Pas de section `## 🔗 Liens connexes`** en bas des fiches ni des index : garder uniquement la barre `> [!nav] Continuer la lecture`.
- **Caractères interdits dans les noms de notes Obsidian** : ne **jamais** utiliser `#`, `^`, `[`, `]`, `|`, `:`, `*`, `?`, `"`, `<`, `>` dans un nom de fichier `.md`. Pour C#, utiliser **`♯` (U+266F)** + `aliases: ["Index C#"]`.
- **Conformité RGPD** : ne jamais inclure les noms anonymisés (`kreyder`, `troestler`, `shossig`/`schossig`, `bolidum`) — conserver `****`.
- **Tags sans faux-amis** : préfixer les tags homonymes entre domaines différents (ex. `css-reset` vs `git-reset`, `git-switch`, `sql-index`, `yaml-alias` vs `git-alias`, `docker-cache` vs `http-cache`, `git-tags`).

---

## 2. Format obligatoire d'une fiche

### Frontmatter YAML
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
1. **En haut de chaque `00 - Index <Chapitre>.md`** : barre globale avec `[[00 - Accueil|Accueil]]` et tous les `00 - Index <Chapitre>` existants.
2. **En haut de chaque fiche de contenu** :
   ```markdown
   > [!nav] Navigation
   > [[00 - Accueil|Accueil]] [[00 - Index <Chapitre>|Index <Chapitre>]] · [[<FichePrec>|← <Label>]] [[<FicheSuiv>|<Label> →]]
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
  1. `> [!info] Pourquoi du comment`
  2. Explications progressives + exemples complets commentés
  3. `> [!example] Dans tes projets BTS` *(uniquement si un vrai projet existe — ne jamais inventer de projet BTS, et **ne reprendre que des extraits justes et propres**, jamais de code buggé, incomplet ou critique)*
  4. `> [!warning] Point de vigilance` *(pièges classiques et bonnes pratiques **générales et neutres** du langage — **ne jamais** signaler de bug, d'oubli ou d'erreur repéré dans les fichiers BTS personnels)*
  5. Barre `> [!nav] Continuer la lecture` *(sans section `Liens connexes`)*
- **Blocs de code** : toujours au niveau racine (pas de gros bloc dans un callout `>`) et toujours avec un langage PrismJS explicite (`csharp`, `vbnet`, `cpp`, `python`, `php`, `javascript`, `typescript`, `rust`, `go`, `ruby`, `sql`, `html`, `css`, `json`, `yaml`, `xml`, `bash`, `dockerfile`, `apacheconf`, `twig`, `toml`, `text`).
- **Diagrammes Mermaid** : uniquement `flowchart`, `sequenceDiagram`, `classDiagram`, `stateDiagram-v2`, `erDiagram` ; labels spéciaux entre guillemets et `<br/>` pour les retours à la ligne.

---

## 4. Règle obligatoire : mise à jour systématique de `README.md`

À **chaque modification, ajout, suppression ou réorganisation** dans le dépôt (y compris après des changements effectués par l'utilisateur ou d'autres contributeurs), tu **dois** :
1. Vérifier que **`README.md`** reflète fidèlement l'état réel du coffre :
   - Nombre exact de notes, fiches atomiques et chapitres
   - Arborescence réelle des dossiers et liens relatifs valides sur GitHub
   - Plugins/configurations documentés cohérents avec `.obsidian/`
2. Mettre à jour **`Encyclopedie-Developpement/00 - Sommaire/00 - Accueil.md`** (compteur, barre `[!nav]`, menus déroulants).
3. En cas d'ajout/suppression/renommage de chapitre :
   - Mettre à jour la barre `> [!nav]` de **tous les `00 - Index *.md`**
   - Mettre à jour **`Encyclopedie-Developpement/.obsidian/graph.json`** (`colorGroups` avec les bons `path:"..."`)
4. Vérifier avant de conclure : **0 lien interne `[[...]]` cassé**, **0 lien brisé dans `README.md`**, **0 faux-ami de tag**, **0 donnée RGPD réintroduite**.
