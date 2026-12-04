---
langage: Linux
categorie: Sécurité & Permissions
niveau: Intermédiaire
tags:
  - linux
  - utilisateurs
  - groupes
  - sudo
  - securite
  - bts-sio
projets_bts:
  - TP-SYSTEME_LINUX
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[03 - Linux - Recherche et Archives|← Recherche et Archives]] [[05 - Linux - Droits|Droits →]]

# 👥 Linux — Utilisateurs, Groupes et `sudo`

> [!info] Pourquoi du comment
> Linux est conçu dès son origine comme un système **multi-utilisateurs sécurisé**. Chaque humain et chaque service (Apache, MariaDB, SSH) possède son propre compte avec des permissions strictement limitées : c'est le **principe du moindre privilège**. Si un pirate compromet Apache, il ne pourra pas modifier le système ni lire les fichiers privés des autres comptes.

---

## 1. Le modèle multi-utilisateurs (UID / GID)

Linux identifie en interne chaque utilisateur par un entier (**UID**, *User ID*) et chaque groupe par un **GID** (*Group ID*).

| Catégorie | Plage d'UID (Debian/Ubuntu) | Exemples | Rôle |
| :--- | :---: | :--- | :--- |
| **Superutilisateur** | `0` | `root` | Tous les droits sans aucune restriction |
| **Comptes de service** | `1` à `999` | `www-data` (33), `mysql`, `sshd` | Exécuter un démon sans shell de connexion (`/usr/sbin/nologin`) |
| **Utilisateurs humains** | `≥ 1000` | `eleve`, `ob1`, `alice` | Sessions classiques, accès administrateur uniquement via `sudo` |

---

## 2. Les 3 fichiers système fondamentaux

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

---

## 3. Commandes de gestion des comptes et privilèges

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

> [!nav] Continuer la lecture
> [[03 - Linux - Recherche et Archives|← Recherche et Archives]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[05 - Linux - Droits|Droits →]]
