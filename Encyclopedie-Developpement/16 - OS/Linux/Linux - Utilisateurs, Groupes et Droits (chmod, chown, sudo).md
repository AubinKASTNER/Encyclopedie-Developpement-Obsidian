---
langage: Linux
categorie: Sécurité & Permissions
niveau: Intermédiaire
tags:
  - linux
  - utilisateurs
  - groupes
  - chmod
  - chown
  - sudo
  - umask
  - acl
  - securite
  - bts-sio
projets_bts:
  - TP-SYSTEME_LINUX
  - eduQuiz
  - AgendaCoachSportif
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[Linux - Commandes Utiles et Manipulation de Fichiers|← Commandes & Fichiers]] [[Linux - Redirections, Pipes, Processus et Services (systemd)|Pipes & Services →]]

# 🔐 Linux — Utilisateurs, Groupes et Droits (`chmod`, `chown`, `sudo`)

> [!info] Pourquoi du comment
> Linux est conçu dès son origine comme un système **multi-utilisateurs sécurisé**. Chaque humain et chaque service (Apache, MariaDB, SSH) possède son propre compte avec des permissions strictement limitées : c'est le **principe du moindre privilège**. Si un pirate compromet Apache, il ne pourra pas modifier le système ni lire les fichiers privés des autres comptes.

---

## 1. Le modèle multi-utilisateurs et les fichiers système

Linux identifie en interne chaque utilisateur par un entier (**UID**, *User ID*) et chaque groupe par un **GID** (*Group ID*).

| Catégorie | Plage d'UID (Debian/Ubuntu) | Exemples | Rôle |
| :--- | :---: | :--- | :--- |
| **Superutilisateur** | `0` | `root` | Tous les droits sans aucune restriction |
| **Comptes de service** | `1` à `999` | `www-data` (33), `mysql`, `sshd` | Exécuter un démon sans shell de connexion (`/usr/sbin/nologin`) |
| **Utilisateurs humains** | `≥ 1000` | `eleve`, `ob1`, `alice` | Sessions classiques, accès administrateur uniquement via `sudo` |

### Les 3 fichiers système fondamentaux

1. **`/etc/passwd`** (lisible par tous) : liste des comptes (sans les mots de passe).
   Format à 7 champs séparés par `:` :
   `nom:x:UID:GID:Commentaire:Dossier_Home:Shell`
2. **`/etc/shadow`** (lisible uniquement par `root`, droits `640`) : stocke les **empreintes hachées** (SHA-512 / yescrypt) des mots de passe et les politiques d'expiration.
3. **`/etc/group`** : liste des groupes et de leurs membres secondaires.

```bash
# Voir la ligne de son propre utilisateur dans /etc/passwd
grep "^$USER:" /etc/passwd
# Exemple de sortie :
# ob1:x:1000:1000:Aubin:/home/ob1:/bin/bash
```

### Commandes de gestion des comptes et privilèges

```bash
# Savoir qui je suis et connaître mon UID, GID et tous mes groupes
whoami
id
groups

# Créer un utilisateur (adduser est interactif et crée /home automatiquement sous Debian)
sudo adduser alice
# Alternative bas niveau (scripts) : useradd -m -s /bin/bash alice

# Changer le mot de passe d'un utilisateur
sudo passwd alice

# Créer un groupe et y ajouter alice (-aG = append Group, NE JAMAIS OUBLIER -a !)
sudo groupadd dev_web
sudo usermod -aG dev_web alice
sudo usermod -aG sudo alice      # Donner les droits sudo à alice

# Supprimer un utilisateur (--remove-home supprime aussi /home/alice)
sudo deluser --remove-home alice

# Basculer sur un autre compte (le tiret '-' charge son environnement complet)
su - alice

# Éditer la configuration sudo de façon sécurisée (vérifie la syntaxe avant sauvegarde)
sudo visudo
```

> [!warning] Piège classique : `usermod -G` sans `-a` !
> Si tu fais `sudo usermod -G dev_web alice` en oubliant le `-a` (*append*), Linux **remplace** tous les anciens groupes d'Alice par `dev_web` — elle perdra par exemple son accès `sudo` ! Écris toujours **`usermod -aG`**.

---

## 2. Décoder une ligne `ls -l`

Exécutons `ls -la` dans un projet web :

```text
drwxr-x--- 4 www-data dev_web 4096 nov. 30 14:12 config/
-rw-r----- 1 www-data dev_web  512 nov. 30 14:10 .env
lrwxrwxrwx 1 root     root      31 nov. 30 10:00 eduquiz.conf -> ../sites-available/eduquiz.conf
```

Décomposons la première colonne de 10 caractères (`-rw-r-----`) :

```text
-   rw-   r--   ---
│    │     │     │
│    │     │     └─ o (Others / Autres)   : --- (aucun droit)
│    │     └─────── g (Group / Groupe)    : r-- (lecture seule)
│    └───────────── u (User / Propriét.)  : rw- (lecture + écriture)
└────────────────── Type d'entrée         : '-' fichier | 'd' dossier | 'l' lien symbolique
```

### Tableau crucial : `r`, `w`, `x` sur un FICHIER vs un RÉPERTOIRE

C'est la question la plus posée en épreuve BTS SIO : **les lettres n'ont pas la même signification selon qu'il s'agit d'un fichier ou d'un dossier !**

| Droit | Valeur octale | Sur un **FICHIER** | Sur un **RÉPERTOIRE** |
| :---: | :---: | :--- | :--- |
| **`r`** (*read*) | `4` | Lire le contenu du fichier (`cat`, `less`) | Lister les noms contenus dans le dossier (`ls`) |
| **`w`** (*write*) | `2` | Modifier le contenu du fichier | **Créer, renommer ou supprimer** des fichiers *dans* ce dossier |
| **`x`** (*execute*) | `1` | Exécuter le fichier (script Bash, binaire) | **Traverser** le dossier (`cd` dedans et accéder aux fichiers connus) |

> [!tip] Retiens cette subtilité !
> Même si un fichier est en lecture seule (`r--`), un utilisateur qui possède le droit **`w`** sur le **répertoire parent** peut supprimer ce fichier ! C'est précisément pour empêcher cela dans `/tmp` que le **Sticky Bit** existe (voir section 5).

---

## 3. Modifier les permissions : `chmod`

### Calcul en notation octale (binaire)

Chaque triplet (`u`, `g`, `o`) est la somme de ses droits actifs : **`r = 4`**, **`w = 2`**, **`x = 1`**, **`- = 0`**.

| Combinaison | Calcul | Octal | Usage courant |
| :---: | :---: | :---: | :--- |
| `rwx` | `4+2+1` | **`7`** | Tous les droits (dossiers, scripts exécutables) |
| `rw-` | `4+2+0` | **`6`** | Lecture + écriture (fichiers classiques) |
| `r-x` | `4+0+1` | **`5`** | Lecture + traversée/exécution (dossiers partagés, scripts) |
| `r--` | `4+0+0` | **`4`** | Lecture seule |
| `---` | `0+0+0` | **`0`** | Aucun accès |

### Les combinaisons à connaître par cœur

| Mode octal | Symbolique | Signification et cas d'usage |
| :---: | :---: | :--- |
| **`755`** | `rwxr-xr-x` | Dossiers web et scripts exécutables publics (le propriétaire modifie, les autres lisent/traversent) |
| **`644`** | `rw-r--r--` | Fichiers standards (`.php`, `.html`, `.css`, `.conf`) |
| **`700`** | `rwx------` | Dossier privé (ex. `~/.ssh`) |
| **`600`** | `rw-------` | Fichier strictement secret : clé privée SSH `~/.ssh/id_ed25519`, `.env`, données RGPD |
| **`640`** | `rw-r-----` | Fichier de config partagé uniquement avec le groupe du service (ex. `root:www-data`) |

### Syntaxe symbolique et octale en pratique

```bash
# Notation octale (remplace tous les droits d'un coup)
chmod 600 ~/.ssh/id_ed25519
chmod 644 /var/www/html/eduquiz/public/index.php
chmod 755 /var/www/html/eduquiz/public

# Notation symbolique (ajoute +, retire -, fixe = pour u/g/o/a)
chmod +x backup.sh           # Rendre un script exécutable pour tous
chmod u+x,go-rwx secret.sh   # Exécutable pour moi, rien pour le groupe et les autres
chmod -R g+w /srv/partage/   # Récursif sur tout un dossier
```

> [!example] Dans tes projets BTS (`AgendaCoachSportif`)
> Dans `AgendaCoachSportif/agenda_coach.py`, tu protèges les données personnelles des clients (conformité RGPD) en appliquant exactement le droit Unix **`600`** depuis Python : `os.chmod(fichier, 0o600)`. Seul le propriétaire du processus peut lire ou écrire le fichier JSON !

> [!warning] Ne fais JAMAIS `chmod 777` en production !
> `chmod 777` donne lecture, écriture et exécution à **tout le monde** sur la machine. Si tu as une erreur `Permission denied` sous Apache ou MariaDB, la vraie solution est de corriger le **propriétaire (`chown`)** ou le **groupe**, jamais d'ouvrir en `777`.

---

## 4. Changer le propriétaire et le groupe : `chown` et `chgrp`

Seul `root` (donc via `sudo`) peut changer le propriétaire d'un fichier.

```bash
# Syntaxe : sudo chown [options] propriétaire:groupe cible
# Exemple réel : attribuer le projet eduQuiz à l'utilisateur système d'Apache
sudo chown -R www-data:www-data /var/www/html/eduquiz

# Modèle encore plus sûr en prod : propriétaire = admin (déploiement), groupe = www-data (lecture)
sudo chown -R ob1:www-data /var/www/html/eduquiz
sudo chmod -R 750 /var/www/html/eduquiz
sudo chmod -R 770 /var/www/html/eduquiz/var/cache   # Apache n'écrit QUE dans cache/uploads

# Changer uniquement le groupe
sudo chgrp dev_web projet.txt
```

---

## 5. Notions avancées : `umask`, droits spéciaux et ACL

### Le masque par défaut (`umask`)

Quand tu crées un nouveau fichier ou dossier, Linux part des droits maximaux (`666` pour un fichier, `777` pour un dossier) et **soustrait le masque `umask`** (par défaut **`022`**) :

- Fichier créé : `666 - 022 = 644` (`rw-r--r--`)
- Dossier créé : `777 - 022 = 755` (`rwxr-xr-x`)

```bash
# Afficher son umask actuel
umask        # Affiche 0022
umask -S     # Affiche u=rwx,g=rx,o=rx
```

### Les 3 droits spéciaux (4ᵉ chiffre octal)

| Droit spécial | Valeur | Lettre (`ls -l`) | Effet concret | Exemple système |
| :--- | :---: | :---: | :--- | :--- |
| **SUID** (*Set UID*) | `4000` | `s` chez `u` (`rws`) | Exécute le programme avec l'identité du **propriétaire** (ex. `root`) | `/usr/bin/passwd` (`4755`) |
| **SGID** (*Set GID*) | `2000` | `s` chez `g` (`rws`) | Sur un dossier : tout fichier créé dedans hérite automatiquement du **groupe** du dossier | Dossier d'équipe (`2775`) |
| **Sticky Bit** | `1000` | `t` chez `o` (`rwt`) | Sur un dossier partagé : seul le propriétaire d'un fichier (ou `root`) peut le supprimer | `/tmp` (`1777` → `drwxrwxrwt`) |

### Aperçu des ACL (*Access Control Lists*)

Les droits classiques `u/g/o` ne permettent de cibler qu'un seul utilisateur et un seul groupe. Si tu veux donner un accès en écriture à `alice` **et** un accès en lecture seule à `bob` sur le même dossier sans créer dix groupes, utilise les **ACL** :

```bash
# Voir les ACL d'un fichier ou dossier (un '+' apparaît à la fin de ls -l)
getfacl /srv/projet

# Donner rwx à alice uniquement sur /srv/projet
sudo setfacl -m u:alice:rwx /srv/projet

# Retirer l'ACL spécifique d'alice
sudo setfacl -x u:alice /srv/projet
```

---

## 🔗 Liens connexes

- [[Python - Fichiers, JSON, Dates, SMTP et SQLite]] — Application de `os.chmod(fichier, 0o600)` dans `AgendaCoachSportif`
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] — Permissions strictes de `~/.ssh` et déploiement LAMP `eduQuiz`
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]] — Compléter la sécurité système par la sécurité applicative

> [!nav] Continuer la lecture
> [[Linux - Commandes Utiles et Manipulation de Fichiers|← Commandes & Fichiers]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[Linux - Redirections, Pipes, Processus et Services (systemd)|Pipes & Services →]]
