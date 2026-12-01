---
langage: Linux
categorie: Commandes & Fichiers
niveau: Fondamental
tags:
  - linux
  - cli
  - bash
  - fichiers
  - grep
  - find
  - tar
  - nano
  - vim
  - bts-sio
projets_bts:
  - COURS_TP_LINUX_2
  - TP-SYSTEME_LINUX
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[Linux - Fonctionnement, Noyau, Shell et Arborescence FHS|← Noyau & FHS]] [[Linux - Utilisateurs, Groupes et Droits (chmod, chown, sudo)|Utilisateurs & Droits →]]

# ⌨️ Linux — Commandes Utiles et Manipulation de Fichiers

> [!info] Pourquoi du comment
> Sur un serveur Linux en entreprise, il n'y a pas d'interface graphique (pas de souris, pas d'explorateur de fichiers). Maîtriser la ligne de commande permet d'inspecter, créer, rechercher, archiver et éditer des milliers de fichiers en quelques secondes avec une précision chirurgicale.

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

## 4. Lecture, filtrage et recherche

### Lire le contenu d'un fichier texte

```bash
# Afficher tout un fichier court d'un coup
cat /etc/os-release

# Créer rapidement un fichier texte au clavier (terminer par Ctrl+D)
cat > Colmar.txt

# Parcourir un gros fichier page par page (flèches, /motif pour chercher, q pour quitter)
less /var/log/apache2/error.log

# Afficher les 2 premières lignes (vu dans COURS_TP_LINUX_2)
head -n 2 /etc/os-release

# Afficher les 20 dernières lignes
tail -n 20 /var/log/apache2/error.log

# Suivre un fichier de log EN DIRECT (indispensable en débogage serveur !)
tail -f /var/log/apache2/error.log

# Compter le nombre de lignes (-l), mots (-w), octets (-c)
wc -l /etc/passwd
```

### Chercher dans le contenu avec `grep`

`grep` filtre les lignes contenant un motif texte ou une expression régulière.

```bash
# Chercher "PDO" récursivement (-r), avec numéro de ligne (-n), sans casse (-i)
grep -rni "PDO" /var/www/html/eduquiz/

# Utiliser une expression régulière étendue (-E) : chercher "ERROR" ou "FATAL"
grep -rnEi "ERROR|FATAL" /var/log/apache2/

# Exclure les lignes commentées (commençant par #) et les lignes vides (-v = inverser)
grep -Ev "^#|^$" /etc/ssh/sshd_config
```

### Chercher des fichiers avec `find`

`find` parcourt récursivement l'arborescence selon le nom, le type, la taille ou la date.

```bash
# Chercher tous les fichiers .php (sensible à la casse)
find /var/www/html -type f -name "*.php"

# Recherche insensible à la casse (-iname)
find ~/Documents/VILLES -iname "*bretzel*"

# Trouver les dossiers (-type d) modifiés depuis moins de 2 jours (-mtime -2)
find /var/www/html -type d -mtime -2

# Trouver les fichiers de plus de 50 Mo
find /var/log -type f -size +50M

# Exécuter une commande sur chaque résultat ({} = fichier trouvé, \; = fin)
find /tmp/backups -type f -name "*.sql.gz" -mtime +7 -exec rm -v {} \;
```

### Traiter des colonnes avec `cut`, `sort` et `uniq`

```bash
# Extraire le 1er champ (nom d'utilisateur) séparé par ':' dans /etc/passwd, trié
cut -d: -f1 /etc/passwd | sort

# Compter les occurrences uniques d'une liste (sort est obligatoire avant uniq !)
sort villes.txt | uniq -c | sort -nr
```

---

## 5. Archives et compression (`tar`, `zip`)

Sous Linux, `tar` (*Tape Archive*) regroupe plusieurs fichiers dans une archive, puis la compresse généralement avec `gzip` (`.tar.gz` ou `.tgz`).

| Action | Commande | Mémo des options |
| :--- | :--- | :--- |
| **Créer** une archive `.tar.gz` | `tar -czvf backup.tar.gz dossier/` | **c**reate, g**z**ip, **v**erbose, **f**ile |
| **Lister** sans extraire | `tar -tzvf backup.tar.gz` | **t**able of contents |
| **Extraire** ici | `tar -xzvf backup.tar.gz` | e**x**tract |
| **Extraire** dans un dossier précis | `tar -xzvf backup.tar.gz -C /tmp/` | `-C` = répertoire cible |
| **Créer / extraire** un `.zip` | `zip -r site.zip public/` · `unzip site.zip` | Compatible Windows nativement |

> [!tip] L'option `-f` doit toujours être la dernière avant le nom de l'archive !
> `tar -czvf archive.tar.gz source/` fonctionne car `archive.tar.gz` suit immédiatement `-f`. Si tu écris `tar -czfv`, `tar` pensera que le fichier s'appelle `v` !

---

## 6. Éditeurs en console : `nano` et survie dans `vim`

### `nano` — Simple, rapide et idéal en BTS

Les raccourcis sont affichés en bas d'écran (`^` signifie la touche `Ctrl`).

| Raccourci | Action |
| :--- | :--- |
| `Ctrl + O` puis `Entrée` | **Enregistrer** (*Write Out*) |
| `Ctrl + X` | **Quitter** |
| `Ctrl + W` | **Rechercher** un mot (*Where Is*) |
| `Ctrl + K` / `Ctrl + U` | **Couper** / **Coller** la ligne entière |
| `Alt + U` | **Annuler** la dernière action (*Undo*) |

### `vim` — Kit de survie minimal

`vim` (ou `vi`) est présent sur 100 % des serveurs Linux, même minimaux. Il fonctionne par **modes** :

| Touche / Commande | Mode / Effet |
| :--- | :--- |
| `i` | Passer en mode **Insertion** pour taper du texte |
| `Echap` | Revenir en mode **Normal** (pour taper des commandes) |
| `:w` + `Entrée` | Enregistrer (*write*) |
| `:wq` + `Entrée` | Enregistrer et quitter (*write & quit*) |
| `:q!` + `Entrée` | **Quitter sans enregistrer** (le sauveur en cas de panique !) |
| `/mot` + `Entrée` | Rechercher `mot` (`n` pour l'occurrence suivante) |

---

## 🔗 Liens connexes

- [[Linux - Fonctionnement, Noyau, Shell et Arborescence FHS]] — Comprendre où se trouvent les dossiers manipulés
- [[Linux - Redirections, Pipes, Processus et Services (systemd)]] — Combiner `grep`, `sort`, `uniq` et `tail` avec des pipes `|`
- [[Linux - Scripts Bash et Automatisation (Cron)]] — Automatiser `find` et `tar` dans un script de sauvegarde

> [!nav] Continuer la lecture
> [[Linux - Fonctionnement, Noyau, Shell et Arborescence FHS|← Noyau & FHS]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[Linux - Utilisateurs, Groupes et Droits (chmod, chown, sudo)|Utilisateurs & Droits →]]
