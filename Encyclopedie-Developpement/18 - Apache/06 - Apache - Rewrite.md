---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Intermédiaire
tags:
  - apache
  - mod_rewrite
  - front-controller
  - htaccess
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[05 - Apache - Htaccess|← Htaccess]] [[07 - Apache - HTTPS|HTTPS →]]

# 🔀 Apache — Réécriture d'URL (`mod_rewrite`)

## 1. `mod_rewrite` décortiqué ligne par ligne

Le module **`mod_rewrite`** permet de réécrire les URL à la volée côté serveur. C'est le cœur du pattern **Front Controller** utilisé en MVC (voir [[PHP - Architecture MVC et Routage]]).

Avant de l'utiliser, assure-toi que le module est activé :

```bash
sudo a2enmod rewrite
sudo systemctl restart apache2
```

> [!example] Dans tes projets BTS — Ton vrai fichier `AP-PHP/public/.htaccess`
> Voici le fichier exact présent dans `/var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/public/.htaccess` pour ton projet **eduQuiz** :
>
> ```apache
> Options -Indexes -MultiViews
> DirectoryIndex index.php
>
> <IfModule mod_rewrite.c>
>     RewriteEngine On
>
>     # Route all requests that do not match an existing file or directory to index.php
>     RewriteCond %{REQUEST_FILENAME} !-f
>     RewriteCond %{REQUEST_FILENAME} !-d
>     RewriteRule ^ index.php [QSA,L]
> </IfModule>
> ```

### Explication ligne par ligne

| Ligne | Signification exacte |
| :--- | :--- |
| `Options -Indexes -MultiViews` | Empêche d'afficher l'arborescence d'un dossier (`-Indexes`) et évite qu'Apache fasse une négociation automatique de fichier (`-MultiViews`) qui casserait tes routes MVC. |
| `DirectoryIndex index.php` | Quand on visite `/`, Apache exécute directement `index.php`. |
| `<IfModule mod_rewrite.c>` | Sécurité : n'exécute le bloc que si `mod_rewrite` est activé (évite une erreur `500` brutale s'il est absent). |
| `RewriteEngine On` | Active le moteur de réécriture pour ce dossier. |
| `RewriteCond %{REQUEST_FILENAME} !-f` | **Condition 1** : l'URL demandée ne correspond **pas** à un fichier physique existant (`!-f`, par exemple `/css/style.css` ou `/img/logo.png` sont servis directement !). |
| `RewriteCond %{REQUEST_FILENAME} !-d` | **Condition 2** : l'URL demandée ne correspond **pas** à un dossier physique existant (`!-d`). |
| `RewriteRule ^ index.php [QSA,L]` | Si les deux conditions sont vraies, toute URL (`^` matche n'importe quel chemin) est réécrite en interne vers **`index.php`**. |

### Et dans ton projet **Symfony** (`symfony/apache-pack`) ?

> [!example] Dans tes projets BTS — `SymfonyProject/my_project/public/.htaccess`
> Le paquet `symfony/apache-pack` génère un `.htaccess` plus complet qui ajoute trois mécanismes très utiles en production :
>
> ```apache
> # 1. Transmet l'en-tête HTTP Authorization à PHP (sinon Apache le supprime par défaut — vital pour JWT / API !)
> RewriteCond %{HTTP:Authorization} .+
> RewriteRule ^ - [E=HTTP_AUTHORIZATION:%0]
>
> # 2. Redirige /index.php/articles vers /articles (évite le contenu dupliqué SEO)
> RewriteCond %{ENV:REDIRECT_STATUS} =""
> RewriteRule ^index\.php(?:/(.*)|$) %{ENV:BASE}/$1 [R=308,L]
>
> # 3. Envoie tout ce qui n'est pas un fichier physique vers index.php
> RewriteCond %{REQUEST_FILENAME} !-f
> RewriteRule ^ %{ENV:BASE}/index.php [L]
> ```

---

## 2. Les drapeaux (*flags*) courants de `RewriteRule`

Les drapeaux se placent entre crochets `[...]` à la fin d'une `RewriteRule`, séparés par des virgules :

| Drapeau | Signification | Quand l'utiliser |
| :---: | :--- | :--- |
| `[L]` | **Last** — arrête l'évaluation des règles suivantes pour cette passe | Quasi systématique sur un Front Controller ou une redirection |
| `[QSA]` | **Query String Append** — conserve les paramètres `?page=2&sort=asc` | Indispensable quand tu réécris vers `index.php` en gardant `$_GET` |
| `[R=301]` | **Redirect 301** — redirection HTTP permanente (mise en cache par navigateur/SEO) | Changement définitif d'URL ou passage en HTTPS |
| `[R=302]` | **Redirect 302** — redirection temporaire | Page de maintenance temporaire |
| `[R=308]` | **Redirect 308** — redirection permanente qui **conserve la méthode HTTP** (`POST` reste `POST`) | APIs REST et formulaires (utilisé par Symfony) |
| `[NC]` | **No Case** — insensible à la casse (`Admin` == `admin`) | Règles sur les noms de domaine ou extensions |
| `[F]` | **Forbidden** — renvoie immédiatement une erreur `403 Forbidden` | Bloquer un accès suspect ou un type de fichier |

> [!warning] Point de vigilance — Erreurs fréquentes en TP
> 1. **Le `.htaccess` semble complètement ignoré (erreur 404 sur `/login`)** : vérifie deux choses : `AllowOverride All` est-il bien présent dans le VirtualHost, et `sudo a2enmod rewrite` a-t-il bien été exécuté ?
> 2. **Erreur `500 Internal Server Error` juste après avoir édité `.htaccess`** : faute de syntaxe dans une directive. Consulte immédiatement `sudo tail -n 20 /var/log/apache2/error.log`, Apache t'indique le numéro de ligne exact !
> 3. **Boucle de redirection infinie (`ERR_TOO_MANY_REDIRECTS`)** : tu as écrit une `RewriteRule` vers `index.php` sans la condition `RewriteCond %{REQUEST_FILENAME} !-f`, donc `index.php` se réécrit lui-même à l'infini.

---

> [!nav] Continuer la lecture
> [[05 - Apache - Htaccess|← Htaccess]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]] [[07 - Apache - HTTPS|HTTPS →]]
