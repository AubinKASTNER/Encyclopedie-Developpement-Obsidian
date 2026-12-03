---
langage: Linux
categorie: Réseau & Administration Serveur
niveau: Intermédiaire
tags:
  - linux
  - reseau
  - ssh
  - ufw
  - pare-feu
  - apache2
  - lamp
  - rsync
  - administration
  - bts-sio
projets_bts:
  - TP-SYSTEME_LINUX
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[Linux - Redirections, Pipes, Processus et Services (systemd)|← Pipes & Services]] [[Linux - Scripts Bash et Automatisation (Cron)|Bash & Cron →]]

# 🌐 Linux — Réseau, SSH, Pare-feu et Administration Serveur

> [!info] Pourquoi du comment
> Un serveur Linux vit en réseau : on l'administre à distance via **SSH**, on filtre le trafic entrant avec un **pare-feu**, on diagnostique les ports ouverts et on déploie des applications Web sur une pile **LAMP** (*Linux, Apache, MariaDB, PHP*). Cette fiche te donne la boîte à outils complète de l'administrateur serveur en BTS SIO.

---

## 1. Diagnostic réseau en ligne de commande

Les anciens outils `ifconfig` et `netstat` sont aujourd'hui obsolètes et remplacés par **`ip`** et **`ss`**.

```bash
# Afficher les interfaces réseau, adresses IPv4/IPv6 et adresses MAC
ip a

# Afficher la table de routage (notamment la passerelle par défaut "default via ...")
ip r

# Lister tous les ports TCP/UDP EN ÉCOUTE avec le processus associé (remplace netstat)
# -t TCP | -u UDP | -l Listening | -n Numérique | -p Processus
sudo ss -tulnp
```

Exemple de sortie de `sudo ss -tulnp` sur un serveur LAMP :

```text
Netid  State   Local Address:Port   Process
tcp    LISTEN  0.0.0.0:22           users:(("sshd",pid=812,fd=3))
tcp    LISTEN  0.0.0.0:80           users:(("apache2",pid=1042,fd=4))
tcp    LISTEN  127.0.0.1:3306       users:(("mariadbd",pid=915,fd=21))
```

Notice importante : MariaDB écoute sur **`127.0.0.1:3306`** (uniquement en local), ce qui est excellent pour la sécurité !

### Tester la connectivité, le DNS et HTTP

```bash
# Vérifier qu'une machine répond (-c 4 limite à 4 paquets, sinon ping tourne à l'infini !)
ping -c 4 8.8.8.8

# Suivre le chemin réseau (routeurs traversés) jusqu'à une cible
traceroute github.com

# Interroger le DNS pour résoudre un nom de domaine
dig eduquiz.local
nslookup google.com

# Consulter la résolution DNS locale prioritaire (/etc/hosts)
cat /etc/hosts

# Inspecter uniquement les en-têtes HTTP d'un site (-I)
curl -I http://localhost/eduquiz/

# Tester une API REST en POST avec du JSON
curl -X POST http://localhost/api/login \
     -H "Content-Type: application/json" \
     -d '{"email":"admin@eduquiz.fr","password":"secret"}'

# Télécharger un fichier depuis le terminal
wget https://example.com/archive.tar.gz
```

> [!example] Dans ton TP `TP-SYSTEME_LINUX`
> Sur VirtualBox, tu as configuré la carte réseau en mode **Accès par pont** (*Bridged*) : ta VM reçoit alors une vraie IP sur le réseau local de la salle, ce qui te permet de t'y connecter en SSH depuis Windows et d'afficher ses pages Apache dans ton navigateur hôte.

---

## 2. Administration distante sécurisée : SSH, `scp` et `rsync`

**SSH** (*Secure Shell*, port TCP `22`) chiffre intégralement la connexion au terminal d'un serveur distant.

### Se connecter et configurer les clés asymétriques (Ed25519)

Plutôt qu'un mot de passe vulnérable au force brute, on s'authentifie par **paire de clés** : ta **clé privée** reste secrète sur ton PC (`chmod 600`), et ta **clé publique** est copiée dans `~/.ssh/authorized_keys` sur le serveur.

```bash
# 1. Connexion SSH classique par mot de passe
ssh admin@192.168.1.50 -p 22

# 2. Générer une paire de clés moderne Ed25519 sur ton poste client
ssh-keygen -t ed25519 -C "aubin@bts-sio"

# 3. Copier ta clé publique sur le serveur distant en une commande
ssh-copy-id admin@192.168.1.50

# 4. Te connecter désormais sans taper le mot de passe du serveur !
ssh admin@192.168.1.50
```

### Durcir le serveur SSH (`/etc/ssh/sshd_config`)

Après avoir vérifié que ta connexion par clé fonctionne, sécurise le démon SSH :

```ini
# /etc/ssh/sshd_config (extraits essentiels)
Port 22
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
AllowUsers admin ob1
```

Teste toujours la syntaxe avant de recharger SSH pour ne jamais te verrouiller dehors :

```bash
sudo sshd -t && sudo systemctl reload ssh
```

### Transférer et synchroniser des fichiers (`scp` & `rsync`)

```bash
# Copier un fichier unique vers un serveur distant via SSH (scp)
scp backup.sql admin@192.168.1.50:/home/admin/

# Copier un dossier entier (-r) depuis le serveur vers ton PC
scp -r admin@192.168.1.50:/var/log/apache2 ./logs_serveur/

# Synchronisation incrémentale intelligente avec rsync (ne transfère que les différences !)
# -a archive (droits/dates) | -v verbose | -z compression | --delete supprime les fichiers disparus
rsync -avz --delete --exclude '.git' --exclude '.env' \
      ./eduQuiz/ admin@192.168.1.50:/var/www/html/eduquiz/
```

> [!tip] Privilégie `rsync` à `scp` pour déployer un site !
> Si tu modifies 2 fichiers PHP sur 500, `scp -r` renvoie tout le projet alors que `rsync -avz` ne transfère que les 2 fichiers modifiés, et peut exclure `.git/` ou `.env`.

---

## 3. Pare-feu simplifié avec `ufw` (*Uncomplicated Firewall*)

Sur Debian/Ubuntu, **`ufw`** configure le pare-feu noyau (`nftables`/`iptables`) avec une syntaxe claire. On applique toujours une **politique zéro confiance** : bloquer tout le trafic entrant par défaut, puis ouvrir uniquement les ports strictement nécessaires.

```bash
# 1. Politique par défaut : refuser tout en entrée, autoriser en sortie
sudo ufw default deny incoming
sudo ufw default allow outgoing

# 2. TOUJOURS autoriser SSH AVANT d'activer le pare-feu !
sudo ufw allow 22/tcp

# 3. Autoriser HTTP (80) et HTTPS (443) pour Apache
sudo ufw allow 'Apache Full'

# 4. Activer le pare-feu au démarrage
sudo ufw enable

# 5. Vérifier l'état détaillé et les règles actives
sudo ufw status verbose
```

> [!warning] Ne jamais activer `ufw` sur un serveur distant sans `ufw allow 22/tcp` !
> Si tu fais `sudo ufw enable` alors que la règle par défaut est `deny incoming` et que le port `22` n'est pas autorisé, tu coupes instantanément ta propre connexion SSH !

---

## 4. Cas pratique BTS : mise en production LAMP d'`eduQuiz`

Voici la procédure complète pour héberger ton application PHP MVC **`eduQuiz`** sur un serveur Linux Debian/Ubuntu propre :

### Étape 1 — Installer la pile LAMP et sécuriser MariaDB

```bash
sudo apt update
sudo apt install apache2 mariadb-server php libapache2-mod-php php-mysql php-mbstring php-xml -y

# Assistant de sécurisation MariaDB (supprimer comptes anonymes et base test)
sudo mysql_secure_installation

# Activer le module de réécriture d'URL pour le routage MVC (.htaccess)
sudo a2enmod rewrite
```

### Étape 2 — Configurer le VirtualHost Apache sur `public/`

Pour la sécurité, **seul le dossier `public/`** doit être exposé sur Internet (jamais `src/`, `config/` ni `.env` !). Crée `/etc/apache2/sites-available/eduquiz.conf` :

```apacheconf
<VirtualHost *:80>
    ServerName eduquiz.local
    DocumentRoot /var/www/html/eduquiz/public

    <Directory /var/www/html/eduquiz/public>
        Options -Indexes +FollowSymLinks
        AllowOverride All
        Require all granted
    </Directory>

    ErrorLog ${APACHE_LOG_DIR}/eduquiz_error.log
    CustomLog ${APACHE_LOG_DIR}/eduquiz_access.log combined
</VirtualHost>
```

Note l'option **`Options -Indexes`** : elle empêche Apache d'afficher la liste des fichiers si un dossier ne contient pas d'`index.php`.

### Étape 3 — Permissions, activation et test

```bash
# Appliquer les droits propres (propriétaire déploiement, groupe Apache)
sudo chown -R ob1:www-data /var/www/html/eduquiz
sudo find /var/www/html/eduquiz -type d -exec chmod 750 {} \;
sudo find /var/www/html/eduquiz -type f -exec chmod 640 {} \;

# Activer le site et désactiver le site par défaut
sudo a2ensite eduquiz.conf
sudo a2dissite 000-default.conf

# Vérifier la syntaxe Apache puis recharger sans coupure
sudo apache2ctl configtest
sudo systemctl reload apache2
```

En local, ajoute enfin `127.0.0.1 eduquiz.local` dans `/etc/hosts` (et `C:\Windows\System32\drivers\etc\hosts` sous Windows/WSL), puis ouvre `http://eduquiz.local` !

---

## 🔗 Liens connexes

- [[PHP - Architecture MVC et Routage]] — Comprendre pourquoi `DocumentRoot` pointe vers `public/` et comment fonctionne `.htaccess`
- [[SQL - DML, Transactions, Administration et Sécurité]] — Créer la base `EDUQUIZ` et un utilisateur SQL dédié aux droits minimaux
- [[Linux - Scripts Bash et Automatisation (Cron)]] — Automatiser la sauvegarde quotidienne de ce serveur LAMP
- [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)]] — Industrialiser toute cette configuration serveur avec Ansible

> [!nav] Continuer la lecture
> [[Linux - Redirections, Pipes, Processus et Services (systemd)|← Pipes & Services]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[Linux - Scripts Bash et Automatisation (Cron)|Bash & Cron →]]
