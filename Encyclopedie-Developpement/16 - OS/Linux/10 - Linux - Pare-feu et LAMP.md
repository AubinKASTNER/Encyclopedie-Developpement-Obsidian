---
langage: Linux
categorie: Réseau & Administration Serveur
niveau: Intermédiaire
tags:
  - linux
  - ufw
  - pare-feu
  - apache2
  - lamp
  - administration
  - bts-sio
projets_bts:
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[09 - Linux - Réseau et SSH|← Réseau et SSH]] [[11 - Linux - Bash|Bash →]]

# 🛡️ Linux — Pare-feu (`ufw`) et Déploiement LAMP

> [!info] Pourquoi du comment
> Avant d'exposer un serveur sur un réseau, on filtre le trafic entrant avec un **pare-feu** (`ufw`) en politique zéro confiance, puis on déploie proprement la pile **LAMP** (*Linux, Apache, MariaDB, PHP*) en isolant la racine web dans `public/`.

---

## 1. Pare-feu simplifié avec `ufw` (*Uncomplicated Firewall*)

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

## 2. Cas pratique BTS : mise en production LAMP d'`eduQuiz`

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

> [!nav] Continuer la lecture
> [[09 - Linux - Réseau et SSH|← Réseau et SSH]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[11 - Linux - Bash|Bash →]]
