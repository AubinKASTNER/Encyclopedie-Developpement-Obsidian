---
langage: Linux
categorie: Commandes & Fichiers
niveau: Fondamental
tags:
  - linux
  - grep
  - find
  - tar
  - zip
  - nano
  - vim
  - bts-sio
projets_bts:
  - COURS_TP_LINUX_2
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[02 - Linux - Commandes|← Commandes]] [[04 - Linux - Utilisateurs|Utilisateurs →]]

# 🔍 Linux — Recherche, Archives et Éditeurs

> [!info] Pourquoi du comment
> Sur un serveur sans interface graphique, lire des logs en direct, retrouver un fichier parmi des milliers, compresser une sauvegarde ou éditer un fichier de configuration directement en console sont des réflexes quotidiens.

---

## 1. Lecture, filtrage et recherche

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

## 2. Archives et compression (`tar`, `zip`)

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

## 3. Éditeurs en console : `nano` et survie dans `vim`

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

> [!nav] Continuer la lecture
> [[02 - Linux - Commandes|← Commandes]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[04 - Linux - Utilisateurs|Utilisateurs →]]
