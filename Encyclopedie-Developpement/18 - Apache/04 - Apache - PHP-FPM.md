---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Intermédiaire
tags:
  - apache
  - php-fpm
  - mod_php
  - mpm_event
  - performances
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[03 - Apache - VirtualHosts|← VirtualHosts]] [[05 - Apache - Htaccess|Htaccess →]]

# ⚡ Apache — Exécuter PHP : `mod_php` vs `PHP-FPM`

> [!info] Pourquoi du comment
> **PHP-FPM** (*FastCGI Process Manager*) est le standard moderne pour faire tourner PHP derrière Apache : c'est un service indépendant qui gère son propre pool de workers PHP. Apache tourne alors avec le **MPM Event** (léger, asynchrone, compatible HTTP/2) : il sert les fichiers statiques ultra-rapidement et ne transmet à PHP-FPM (via un socket Unix) **que les fichiers `.php`**.

---

## 1. Approche historique : `mod_php` (`libapache2-mod-php`)

- L'interpréteur PHP est **embarqué directement** dans chaque processus Apache.
- Oblige Apache à utiliser le mode **MPM Prefork** (1 processus par connexion, non multi-threadé).
- **Inconvénients** : chaque requête — même pour une simple image `.png` ou un fichier `.css` — mobilise un processus lourd chargé avec tout PHP en mémoire. Impossible de faire tourner deux versions de PHP différentes sur le même serveur, et incompatible avec HTTP/2 haute performance.

---

## 2. Standard moderne : `PHP-FPM` (`mod_proxy_fcgi` + MPM Event)

```text
[Apache (MPM Event)]
   ├──► /css/style.css ──► servi directement par Apache (très peu de RAM)
   └──► /index.php     ──► proxy FastCGI (socket Unix) ──► [Service php8.3-fpm]
```

### Passage d'Apache vers PHP-FPM sur Debian/Ubuntu

```bash
# 1. Installer PHP-FPM (adapter la version : 8.2, 8.3, 8.4...)
sudo apt install php8.3-fpm

# 2. Désactiver mod_php et MPM Prefork
sudo a2dismod php8.3 mpm_prefork

# 3. Activer MPM Event, proxy_fcgi et la config PHP-FPM
sudo a2enmod mpm_event proxy_fcgi setenvif
sudo a2enconf php8.3-fpm

# 4. Vérifier et redémarrer Apache + PHP-FPM
sudo apache2ctl configtest
sudo systemctl restart php8.3-fpm apache2
```

---

## 3. Spécifier une version de PHP précise dans un VirtualHost

Avec PHP-FPM, tu peux même faire tourner un ancien projet en PHP 8.1 et un nouveau projet Symfony en PHP 8.3 **sur le même serveur**, en ajoutant simplement dans le `<VirtualHost>` :

```apache
<FilesMatch "\.php$">
    SetHandler "proxy:unix:/run/php/php8.3-fpm.sock|fcgi://localhost"
</FilesMatch>
```

---

> [!nav] Continuer la lecture
> [[03 - Apache - VirtualHosts|← VirtualHosts]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]] [[05 - Apache - Htaccess|Htaccess →]]
