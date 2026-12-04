---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Intermédiaire
tags:
  - apache
  - htaccess
  - securite
  - redirections
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[04 - Apache - PHP-FPM|← PHP-FPM]] [[06 - Apache - Rewrite|Rewrite →]]

# ⚙️ Apache — Fichier `.htaccess` et Protection Locale

## 1. Rôle et fonctionnement du `.htaccess`

> [!info] Pourquoi du comment
> Un fichier **`.htaccess`** (*Hypertext Access*) est un fichier de configuration Apache placé directement dans un dossier de ton projet (le plus souvent `public/.htaccess`). Il permet de définir des règles locales (réécriture d'URL, pages d'erreur, blocage de fichiers) **sans modifier `/etc/apache2/` et sans redémarrer Apache**. C'est indispensable sur les hébergements mutualisés ou pour versionner les règles de routage dans Git avec le projet.

### Règles de fonctionnement à connaître

1. **Héritage par dossier** : un `.htaccess` s'applique au dossier dans lequel il se trouve **ainsi qu'à tous ses sous-dossiers** (sauf surcharge dans un sous-dossier).
2. **Condition indispensable (`AllowOverride`)** : Apache **ignore totalement** le `.htaccess` tant que le VirtualHost n'autorise pas la surcharge avec `AllowOverride All` dans le bloc `<Directory>`.
3. **Impact performance (Production)** : avec `AllowOverride All`, Apache cherche et relit un `.htaccess` dans chaque dossier parent à **chaque requête HTTP**. Sur un serveur dédié à très fort trafic, on préfère donc recopier ces règles directement dans le VirtualHost et mettre `AllowOverride None`. En développement et sur des projets standards, `.htaccess` reste très pratique et suffisant.

---

## 2. Directives essentielles dans un `.htaccess`

```apache
# Interdire le listage du répertoire si aucun fichier d'index n'est présent
# et désactiver MultiViews (évite qu'Apache devine /contact -> /contact.php tout seul)
Options -Indexes -MultiViews

# Définir le fichier d'entrée par défaut d'un dossier
DirectoryIndex index.php index.html

# Définir des pages d'erreur personnalisées
ErrorDocument 403 /errors/403.php
ErrorDocument 404 /errors/404.php
ErrorDocument 500 /errors/500.php
```

---

## 3. Bloquer les fichiers sensibles et faire des redirections propres

Même si ton `DocumentRoot` pointe sur `public/` (ce qui reste la protection n°1), il est judicieux d'ajouter une seconde ligne de défense pour interdire tout accès HTTP aux fichiers sensibles :

```apache
# Bloquer l'accès aux fichiers cachés (.env, .htaccess, .git, .gitignore...)
<FilesMatch "^\.">
    Require all denied
</FilesMatch>

# Bloquer l'accès aux sauvegardes, dumps SQL et fichiers de configuration
<FilesMatch "\.(sql|bak|old|log|ini|sh|composer\.json|composer\.lock)$">
    Require all denied
</FilesMatch>

# Bloquer explicitement tout le dossier .git s'il est exposé par erreur
RedirectMatch 404 /\.git
```

### Exemples de redirections propres

```apache
# Rediriger une ancienne page vers une nouvelle (301 permanent, bon pour le SEO)
Redirect 301 /ancien-catalogue.php /catalogue

# Forcer la suppression du "www." (www.monsite.fr -> monsite.fr)
RewriteCond %{HTTP_HOST} ^www\.(.+)$ [NC]
RewriteRule ^ https://%1%{REQUEST_URI} [R=301,L]
```

---

> [!nav] Continuer la lecture
> [[04 - Apache - PHP-FPM|← PHP-FPM]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]] [[06 - Apache - Rewrite|Rewrite →]]
