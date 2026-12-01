---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Fondamental
tags:
  - apache
  - serveur-web
  - http
  - index
  - infrastructure
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# Apache HTTP Server — Index du cours

> [!info] Pourquoi du comment
> **Apache HTTP Server** (`apache2` sur Debian/Ubuntu, `httpd` sur Red Hat/CentOS) est le serveur web historique qui reçoit les requêtes HTTP(S) des navigateurs, sert les fichiers statiques (HTML, CSS, JS, images) et délègue le code dynamique (PHP, API Go/Node/Rust) aux moteurs adaptés. Comprendre Apache te permet de déployer proprement tes applications web en production au lieu de te contenter d'un serveur local de développement.

---

## Plan progressif du cours

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| 1 | [[Apache - Fonctionnement, Installation et Arborescence]] | Fondamental | Cycle HTTP, installation `apache2`, arborescence `/etc/apache2/`, `a2ensite`/`a2enmod`, `apache2ctl configtest`, `www-data` et lecture des logs |
| 2 | [[Apache - VirtualHosts et Déploiement Multi-Sites]] | Intermédiaire | Multi-sites (`ServerName`), isolation du `DocumentRoot` sur `public/`, `<Directory>`, `/etc/hosts`, `mod_php` vs **PHP-FPM** |
| 3 | [[Apache - Fichier .htaccess et Réécriture d'URL (mod_rewrite)]] | Intermédiaire | Fonctionnement du `.htaccess`, `AllowOverride`, **Front Controller** avec `mod_rewrite` décortiqué sur ton vrai projet eduQuiz et Symfony, protection des fichiers sensibles |
| 4 | [[Apache - HTTPS (SSL-TLS), Reverse Proxy et Sécurité]] | Avancé | HTTPS & **Let's Encrypt** (`certbot`), durcissement (*hardening*), en-têtes de sécurité, **Reverse Proxy** devant Go / Rust / Node, compression et cache |

---

## Aide-mémoire rapide d'administration Apache

```bash
# 1. Tester la syntaxe de toute la configuration (TOUJOURS avant reload/restart !)
sudo apache2ctl configtest
# Résultat attendu : Syntax OK

# 2. Recharger la configuration sans couper les connexions actives (privilégié)
sudo systemctl reload apache2

# 3. Redémarrer complètement le service (nécessaire après changement de module/MPM)
sudo systemctl restart apache2
sudo systemctl status apache2

# 4. Activer / désactiver un VirtualHost (crée/supprime un lien symbolique)
sudo a2ensite eduquiz.conf
sudo a2dissite 000-default.conf

# 5. Activer / désactiver un module Apache
sudo a2enmod rewrite ssl headers proxy proxy_http deflate expires
sudo a2dismod status

# 6. Lister les VirtualHosts actifs et leur ordre de priorité
sudo apache2ctl -S

# 7. Lister les modules chargés
sudo apache2ctl -M

# 8. Surveiller les logs en temps réel
sudo tail -f /var/log/apache2/access.log
sudo tail -f /var/log/apache2/error.log
```

---

## Dans tes projets BTS

> [!example] Dans tes projets BTS
> Tu as déjà utilisé Apache concrètement sur ta machine Linux dans `/var/www/html` pour deux projets majeurs :
> - **AP-PHP eduQuiz** (`/var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/`) : architecture MVC complète avec un dossier `public/` dédié et un fichier `public/.htaccess` qui redirige toutes les URL propres vers `index.php` via `mod_rewrite`.
> - **SymfonyProject** (`/var/www/html/SymfonyProject/my_project/`) : projet Symfony utilisant le paquet `symfony/apache-pack`, qui génère automatiquement un `public/.htaccess` optimisé (gestion du `RewriteBase`, transmission de l'en-tête `Authorization`, suppression de `/index.php` dans l'URL).

---

## Liens transversaux

- **PHP & Routage** : [[PHP - Architecture MVC et Routage]], [[PHP - Introduction à Symfony]], [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]
- **Administration Linux** : [[00 - Index Linux|Index Linux]], [[Linux - Utilisateurs, Groupes et Droits (chmod, chown, sudo)]], [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]]
- **Conteneurisation & Backends derrière Reverse Proxy** : [[00 - Index Docker|Index Docker]], [[Go - Serveurs HTTP, API REST et JSON]], [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]]
- **Navigation générale** : [[00 - Accueil]] · [[00 - Index par Catégorie]]
