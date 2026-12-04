---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Fondamental
tags:
  - apache
  - arborescence
  - logs
  - www-data
  - permissions
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[01 - Apache - Installation|← Installation]] [[03 - Apache - VirtualHosts|VirtualHosts →]]

# 📂 Apache — Arborescence, `www-data` et Logs

## 1. Arborescence complète de `/etc/apache2/`

Debian et Ubuntu organisent la configuration d'Apache de façon modulaire dans `/etc/apache2/`. Connaître cette arborescence évite de modifier le mauvais fichier.

```text
/etc/apache2/
├── apache2.conf          # Configuration globale principale (ne pas y mettre tes sites !)
├── ports.conf            # Ports d'écoute (Listen 80, Listen 443)
├── envvars               # Variables d'environnement (APACHE_RUN_USER=www-data, logs...)
├── sites-available/      # Tous les fichiers de VirtualHosts disponibles (.conf)
├── sites-enabled/        # Liens symboliques vers les VirtualHosts ACTIFS
├── mods-available/       # Tous les modules installés (.load et .conf)
├── mods-enabled/         # Liens symboliques vers les modules ACTIFS
├── conf-available/       # Extraits de config globaux (sécurité, charset, php-fpm...)
└── conf-enabled/         # Liens symboliques vers les extraits de config ACTIFS
```

### Le principe des liens symboliques (`available` vs `enabled`)

> [!info] Pourquoi du comment
> Plutôt que de supprimer un fichier de configuration quand tu veux désactiver temporairement un site ou un module, Debian sépare le **stockage** (`*-available/`) de l'**activation** (`*-enabled/`). Apache ne lit que les dossiers `*-enabled/`, qui contiennent uniquement des **liens symboliques** pointant vers `*-available/`.

Tu ne crées pas ces liens manuellement avec `ln -s` : Apache fournit des outils dédiés :

| Commande | Action | Exemple |
| :--- | :--- | :--- |
| `sudo a2ensite <site>` | Active un VirtualHost (`sites-available` → `sites-enabled`) | `sudo a2ensite eduquiz.conf` |
| `sudo a2dissite <site>` | Désactive un VirtualHost (supprime le lien symbolique) | `sudo a2dissite 000-default.conf` |
| `sudo a2enmod <module>` | Active un module Apache | `sudo a2enmod rewrite` |
| `sudo a2dismod <module>` | Désactive un module Apache | `sudo a2dismod autoindex` |
| `sudo a2enconf <conf>` | Active une configuration globale | `sudo a2enconf security` |
| `sudo a2disconf <conf>` | Désactive une configuration globale | `sudo a2disconf serve-cgi-bin` |

---

## 2. Le dossier `/var/www/html` et l'utilisateur `www-data`

Par défaut, Apache tourne sous un utilisateur système non privilégié nommé **`www-data`** (groupe `www-data`). C'est une mesure de sécurité fondamentale : si une faille permet à un attaquant d'exécuter du code via PHP, il n'aura pas les droits `root`.

> [!example] Dans tes projets BTS
> Sur ta machine, tes deux projets web sont hébergés dans `/var/www/html/` :
> - `/var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan` (**AP-PHP eduQuiz**)
> - `/var/www/html/SymfonyProject/my_project` (**SymfonyProject**)
>
> Tu as sans doute déjà rencontré une erreur de permissions dans Symfony sur le dossier `var/` (cache et logs) : Apache (`www-data`) doit pouvoir **écrire** dans `var/cache` et `var/log`, tandis que ton code source (`src/`, `config/`, `public/`) ne doit être qu'en **lecture seule** pour `www-data`.

### Permissions recommandées pour un projet web

```bash
# Donner la propriété du projet à ton utilisateur et au groupe www-data
sudo chown -R ob1:www-data /var/www/html/mon-projet

# Dossiers : rwxr-x--- (750) | Fichiers : rw-r----- (640)
sudo find /var/www/html/mon-projet -type d -exec chmod 750 {} \;
sudo find /var/www/html/mon-projet -type f -exec chmod 640 {} \;

# Autoriser l'écriture pour www-data UNIQUEMENT sur les dossiers qui en ont besoin (uploads, var/)
sudo chmod -R 770 /var/www/html/SymfonyProject/my_project/var
```

> [!warning] Point de vigilance
> **Ne fais jamais `chmod -R 777 /var/www/html` !** Donner les droits d'écriture et d'exécution à tout le monde (`777`) est une faille de sécurité critique en production. Utilise toujours `chown` + droits minimaux (`750`/`640`, et `770` uniquement sur les répertoires d'écriture nécessaires). Voir [[05 - Linux - Droits]].

---

## 3. Lire et exploiter les logs Apache

Quand une page renvoie une erreur `500 Internal Server Error` ou `403 Forbidden`, la réponse est **toujours dans les logs**. Par défaut, Apache stocke ses journaux dans `/var/log/apache2/` :

- **`/var/log/apache2/access.log`** : toutes les requêtes reçues (IP client, date, méthode HTTP, URL, code retour, taille, User-Agent).
- **`/var/log/apache2/error.log`** : erreurs Apache, erreurs `.htaccess`, erreurs PHP fatales, problèmes de permissions.

```bash
# Suivre les erreurs en temps réel pendant un débogage
sudo tail -f /var/log/apache2/error.log

# Afficher les 50 dernières lignes du log d'erreurs
sudo tail -n 50 /var/log/apache2/error.log

# Filtrer uniquement les erreurs 404 ou 500 dans access.log
sudo grep -E ' (404|500) ' /var/log/apache2/access.log
```

### Décrypter une ligne de `access.log`

```text
127.0.0.1 - - [01/Dec/2026:14:12:05 +0100] "GET /quiz/play/3 HTTP/1.1" 200 4821 "http://eduquiz.local/" "Mozilla/5.0 ..."
```

- `127.0.0.1` : adresse IP du client.
- `[01/Dec/2026:14:12:05 +0100]` : horodatage exact.
- `"GET /quiz/play/3 HTTP/1.1"` : méthode, URI demandée et version HTTP.
- `200` : code de statut HTTP renvoyé (`200` OK, `301`/`302` redirection, `403` interdit, `404` introuvable, `500` erreur serveur).
- `4821` : taille de la réponse en octets.

---

> [!nav] Continuer la lecture
> [[01 - Apache - Installation|← Installation]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]] [[03 - Apache - VirtualHosts|VirtualHosts →]]
