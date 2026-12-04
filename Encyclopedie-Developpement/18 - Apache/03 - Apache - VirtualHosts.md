---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Intermédiaire
tags:
  - apache
  - virtualhost
  - deploiement
  - documentroot
  - hosts
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[02 - Apache - Arborescence|← Arborescence]] [[04 - Apache - PHP-FPM|PHP-FPM →]]

# 🏠 Apache — VirtualHosts et Déploiement Multi-Sites

## 1. Héberger plusieurs sites sur un même serveur

> [!info] Pourquoi du comment
> En pratique, un seul serveur Linux héberge souvent plusieurs sites ou applications (par exemple `eduquiz.local`, `symfony.local`, `api.mondomaine.fr`). Grâce aux **VirtualHosts basés sur le nom** (*Name-Based Virtual Hosting*), Apache lit l'en-tête HTTP `Host:` envoyé par le navigateur et dirige la requête vers le bon dossier racine, même si tous les sites partagent la **même adresse IP** et le **même port 80/443**.

```text
http://eduquiz.local  ──► Host: eduquiz.local  ──► VirtualHost eduquiz.conf  ──► /var/www/html/.../AP-PHP/public
http://symfony.local  ──► Host: symfony.local  ──► VirtualHost symfony.conf  ──► /var/www/html/SymfonyProject/my_project/public
```

---

## 2. Isoler le `DocumentRoot` sur `public/`

C'est l'une des règles de sécurité les plus importantes en déploiement web moderne (PHP MVC, Symfony, Laravel).

> [!warning] Point de vigilance
> **Ne pointe JAMAIS `DocumentRoot` vers la racine du projet !**
> Dans ton projet **eduQuiz** (`/var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/`) comme dans **SymfonyProject**, la racine contient des fichiers extrêmement sensibles :
> - `.env` (mots de passe BDD, clés secrètes),
> - `config/` et `database/` (scripts SQL, configuration),
> - `app/` ou `src/` (code métier),
> - `vendor/` (dépendances Composer),
> - `.git/` (tout l'historique du dépôt).
>
> En fixant `DocumentRoot` sur **`public/`**, Apache est techniquement **incapable** de servir un fichier situé au-dessus de `public/` via HTTP, tandis que PHP (qui lit directement le système de fichiers) continue d'y accéder sans problème via `require` ou l'autoloader.

---

## 3. Anatomie d'un VirtualHost et du bloc `<Directory>`

Chaque site dispose de son propre fichier `.conf` dans `/etc/apache2/sites-available/`.

> [!example] Dans tes projets BTS — VirtualHost pour **AP-PHP eduQuiz**
> Crée le fichier `/etc/apache2/sites-available/eduquiz.conf` :
>
> ```apache
> <VirtualHost *:80>
>     # Nom de domaine principal et alias éventuels
>     ServerName eduquiz.local
>     ServerAlias www.eduquiz.local
>     ServerAdmin admin@eduquiz.local
>
>     # Racine web STRICTEMENT isolée sur public/
>     DocumentRoot /var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/public
>
>     # Règles de sécurité et de comportement pour ce dossier
>     <Directory /var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/public>
>         # -Indexes : interdit l'affichage du contenu du dossier s'il n'y a pas d'index.php
>         # +FollowSymLinks : autorise les liens symboliques (requis par mod_rewrite)
>         Options -Indexes +FollowSymLinks
>
>         # Autorise le fichier public/.htaccess à surcharger la config (mod_rewrite)
>         AllowOverride All
>
>         # Autorise l'accès à tous les visiteurs (syntaxe Apache 2.4+)
>         Require all granted
>     </Directory>
>
>     # Logs dédiés à ce projet (beaucoup plus facile à déboguer !)
>     ErrorLog ${APACHE_LOG_DIR}/eduquiz_error.log
>     CustomLog ${APACHE_LOG_DIR}/eduquiz_access.log combined
> </VirtualHost>
> ```

### Exemple complet pour **SymfonyProject**

> [!example] Dans tes projets BTS — VirtualHost pour **Symfony**
> Fichier `/etc/apache2/sites-available/symfony.conf` :
>
> ```apache
> <VirtualHost *:80>
>     ServerName symfony.local
>     DocumentRoot /var/www/html/SymfonyProject/my_project/public
>
>     <Directory /var/www/html/SymfonyProject/my_project/public>
>         Options -Indexes +FollowSymLinks
>         AllowOverride All
>         Require all granted
>     </Directory>
>
>     # Optionnel : bloquer explicitement les bundles si besoin et définir des logs dédiés
>     ErrorLog ${APACHE_LOG_DIR}/symfony_error.log
>     CustomLog ${APACHE_LOG_DIR}/symfony_access.log combined
> </VirtualHost>
> ```

### Activation et vérification

```bash
# Activer le site (crée le lien symbolique dans /etc/apache2/sites-enabled/)
sudo a2ensite eduquiz.conf
sudo a2ensite symfony.conf

# Vérifier la syntaxe et la liste des VirtualHosts actifs
sudo apache2ctl configtest
sudo apache2ctl -S

# Recharger Apache sans coupure
sudo systemctl reload apache2
```

---

## 4. Résolution locale avec `/etc/hosts`

En développement local, le domaine `eduquiz.local` n'existe pas sur les serveurs DNS publics d'Internet. Pour que ton navigateur envoie la requête vers ta propre machine (`127.0.0.1`), il faut déclarer ces noms dans le fichier **`/etc/hosts`** :

```bash
sudo nano /etc/hosts
```

Ajoute les lignes suivantes :

```text
127.0.0.1   eduquiz.local www.eduquiz.local
127.0.0.1   symfony.local
```

> [!tip] Bonne pratique
> Si tu utilises **WSL** sous Windows mais que tu ouvres ton navigateur côté Windows, pense à ajouter aussi ces lignes dans `C:\Windows\System32\drivers\etc\hosts` (en mode administrateur), car c'est le navigateur Windows qui résout le nom de domaine avant d'envoyer la requête vers WSL !

---

> [!nav] Continuer la lecture
> [[02 - Apache - Arborescence|← Arborescence]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]] [[04 - Apache - PHP-FPM|PHP-FPM →]]
