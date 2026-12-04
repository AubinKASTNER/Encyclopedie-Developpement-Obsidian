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

# 🌐 Apache HTTP Server — Index du cours

> [!info] Pourquoi du comment
> **Apache HTTP Server** (`apache2` sur Debian/Ubuntu, `httpd` sur Red Hat/CentOS) est le serveur web historique qui reçoit les requêtes HTTP(S) des navigateurs, sert les fichiers statiques (HTML, CSS, JS, images) et délègue le code dynamique (PHP, API Go/Node/Rust) aux moteurs adaptés. Comprendre Apache te permet de déployer proprement tes applications web en production au lieu de te contenter d'un serveur local de développement.

---

## Plan progressif du cours (8 fiches)

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| **01** | [[01 - Apache - Installation]] | Fondamental | Cycle HTTP, installation `apache2`, pare-feu UFW, `apache2ctl configtest` et `reload` vs `restart`. |
| **02** | [[02 - Apache - Arborescence]] | Fondamental | Arborescence `/etc/apache2/`, `a2ensite`/`a2enmod`, `/var/www/html` & `www-data`, permissions et lecture des logs. |
| **03** | [[03 - Apache - VirtualHosts]] | Intermédiaire | Multi-sites (`ServerName`), isolation du `DocumentRoot` sur `public/`, `<Directory>` (eduQuiz & Symfony) et `/etc/hosts`. |
| **04** | [[04 - Apache - PHP-FPM]] | Intermédiaire | `mod_php` (Prefork) vs **PHP-FPM** (`mod_proxy_fcgi` + MPM Event) et multi-versions PHP par VirtualHost. |
| **05** | [[05 - Apache - Htaccess]] | Intermédiaire | Fonctionnement du `.htaccess`, `AllowOverride`, directives essentielles, blocage des fichiers sensibles et redirections propres. |
| **06** | [[06 - Apache - Rewrite]] | Intermédiaire | **Front Controller** avec `mod_rewrite` décortiqué sur eduQuiz et Symfony (`symfony/apache-pack`), drapeaux et erreurs fréquentes. |
| **07** | [[07 - Apache - HTTPS]] | Avancé | HTTPS & **Let's Encrypt** (`certbot`), redirection 80 → 443, durcissement (`ServerTokens`) et en-têtes de sécurité (`mod_headers`). |
| **08** | [[08 - Apache - Reverse Proxy]] | Avancé | **Reverse Proxy** (`mod_proxy`, `mod_proxy_http`) devant Go / Rust / Node / Docker, compression (`mod_deflate`) et cache (`mod_expires`). |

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
> - **AP-PHP eduQuiz** (`/var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/`) : architecture MVC complète avec un dossier `public/` dédié et un fichier `public/.htaccess` qui redirige toutes les URL propres vers `index.php` via `mod_rewrite` (voir [[03 - Apache - VirtualHosts]] et [[06 - Apache - Rewrite]]).
> - **SymfonyProject** (`/var/www/html/SymfonyProject/my_project/`) : projet Symfony utilisant le paquet `symfony/apache-pack`, qui génère automatiquement un `public/.htaccess` optimisé (gestion du `RewriteBase`, transmission de l'en-tête `Authorization`, suppression de `/index.php` dans l'URL, voir [[06 - Apache - Rewrite]]).
