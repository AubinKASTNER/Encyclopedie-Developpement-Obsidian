---
langage: Linux
categorie: Commandes & Fichiers
niveau: Fondamental
tags:
  - linux
  - cli
  - bash
  - fichiers
  - navigation
  - bts-sio
projets_bts:
  - COURS_TP_LINUX_2
  - TP-SYSTEME_LINUX
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[01 - Linux - Noyau et FHS|← Noyau et FHS]] [[03 - Linux - Recherche et Archives|Recherche et Archives →]]

# ⌨️ Linux — Commandes Utiles et Manipulation de Fichiers

> [!info] Pourquoi du comment
> Sur un serveur Linux en entreprise, il n'y a pas d'interface graphique (pas de souris, pas d'explorateur de fichiers). Maîtriser la ligne de commande permet d'inspecter, créer, déplacer et gérer des milliers de fichiers en quelques secondes avec une précision chirurgicale.

---

## 1. Syntaxe d'une commande et raccourcis du terminal

Toutes les commandes Linux respectent une grammaire universelle :

```text
commande  [options]  [arguments]
   │          │           │
   │          │           └─ Sur quoi on agit (fichier, dossier, motif...)
   │          └─ Modifient le comportement (-l, -a ou --all)
   └─ Le programme à exécuter (sensible à la casse ! ls ≠ LS)
```

Les options courtes peuvent se combiner en un seul bloc : `ls -l -a -h` est strictement identique à `ls -lah`.

### S'aider et aller vite dans le shell

| Outil / Raccourci | Effet |
| :--- | :--- |
| `man <commande>` | Ouvre le manuel complet (`/` pour chercher, `q` pour quitter) |
| `<commande> --help` | Affiche un résumé rapide des options |
| `TAB` (1× ou 2×) | **Autocomplétion** des commandes, fichiers et chemins (évite les fautes de frappe !) |
| `history` | Affiche l'historique des commandes tapées |
| `Ctrl + R` | Recherche interactive dans l'historique (très puissant !) |
| `Ctrl + L` (ou `clear`) | Nettoie l'écran du terminal |
| `Ctrl + A` / `Ctrl + E` | Va au début / à la fin de la ligne en cours |

---

## 2. Navigation et inspection

```bash
# Où suis-je ? (Print Working Directory)
pwd

# Se déplacer (Change Directory) — toujours un espace après cd !
cd /home/eleve/Documents/VILLES
cd ..              # Remonter d'un cran
cd -               # Revenir au dossier précédent
cd                 # Retourner dans $HOME (/home/eleve)

# Lister le contenu
ls                 # Fichiers non cachés uniquement
ls -a              # Inclure les fichiers cachés (.env, .Nancy.mirabelle)
ls -l              # Format détaillé (droits, propriétaire, taille, date)
ls -lh             # Format détaillé avec tailles lisibles (Ko, Mo, Go)
ls -lt             # Trié du plus récemment modifié au plus ancien
ls -ltr            # Trié du plus ancien au plus récent (-r = reverse)
ls -laR            # Affichage récursif de tous les sous-dossiers (-R = Recursive)

# Visualiser l'arborescence complète sous forme d'arbre
tree -a VILLES/

# Inspecter les métadonnées complètes (inode, droits, dates d'accès/modif)
stat Strasbourg.bretzel

# Connaître le VRAI type d'un fichier (ne se fie pas à l'extension !)
file image_renommee.txt
```

> [!warning] Points de vigilance — 3 confusions vues dans tes TP BTS !
> Lors de tes TP `COURS_TP_LINUX_2` et `TP-SYSTEME_LINUX`, trois petites erreurs s'étaient glissées dans tes réponses. Retiens bien la vraie définition pour l'examen :
> - **`ls -R` (majuscule)** = **Récursif** (affiche le dossier et tous ses sous-dossiers). C'est **`-r` (minuscule)** qui signifie *reverse* (ordre inversé) !
> - **`ls -h`** = **Human-readable** (affiche `4.0K`, `12M` au lieu d'octets bruts). Ce n'est pas le tri alphabétique (qui est le comportement par défaut de `ls`).
> - **`touch`** crée un fichier **vide** (et non un fichier *vidéo* !) ou met à jour sa date de dernière modification s'il existe déjà.

---

## 3. Création, copie, déplacement et suppression

### Créer des dossiers et fichiers (avec l'expansion d'accolades)

```bash
# Créer une hiérarchie imbriquée en une seule commande (-p = parents)
mkdir -p EST/ALSACE/BASRHIN

# Créer plusieurs sous-dossiers frères d'un seul coup (vu dans COURS_TP_LINUX_2 !)
mkdir -p NORD/{Pas-de-calais,Nord,Somme}

# Créer plusieurs fichiers vides en une commande
touch Selestat.txt Haguenau.txt

# Générer une séquence numérotée automatiquement
touch rapport_{1..5}.txt
```

### Copier, déplacer, renommer et supprimer

```bash
# Copier un fichier
cp fichier.txt copie.txt

# Copier un dossier entier et son contenu (-r = récursif, -a = archive/droits conservés)
cp -r VILLES VILLES2

# Déplacer un fichier dans un autre dossier
mv Strasbourg.bretzel EST/ALSACE/BASRHIN/

# Renommer un fichier (mv dans le même dossier)
mv EST/ALSACE/BASRHIN/Strasbourg.bretzel EST/ALSACE/BASRHIN/Strasbourg.knack

# Supprimer un dossier UNIQUEMENT s'il est vide
rmdir dossier_vide

# Supprimer un fichier
rm ancien.txt

# Supprimer un dossier non vide avec demande de confirmation (-i = interactif)
rm -ri VILLES2
```

> [!warning] Danger absolu : `rm` est définitif (pas de corbeille !)
> Sous Linux en CLI, un fichier supprimé avec `rm` ne va pas dans la corbeille. La commande `rm -rf` (*recursive + force*) efface tout sans aucune confirmation : une simple faute de frappe comme `sudo rm -rf / var/www` (avec un espace après `/`) détruit tout le système ! Vérifie toujours ton chemin avec `ls` avant de lancer `rm -rf`.

---

> [!nav] Continuer la lecture
> [[01 - Linux - Noyau et FHS|← Noyau et FHS]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[03 - Linux - Recherche et Archives|Recherche et Archives →]]
