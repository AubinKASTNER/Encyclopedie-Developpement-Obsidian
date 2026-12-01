---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Avancé
tags:
  - apache
  - https
  - ssl-tls
  - certbot
  - reverse-proxy
  - securite
  - hardening
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[Apache - Fichier .htaccess et Réécriture d'URL (mod_rewrite)|← .htaccess & mod_rewrite]] [[00 - Index Apache|Retour à l'Index →]]

# Apache — HTTPS (SSL/TLS), Reverse Proxy et Sécurité

## 1. Passer un site en HTTPS (SSL/TLS & Let's Encrypt)

> [!info] Pourquoi du comment
> En HTTP (port `80`), toutes les données — mots de passe de connexion, cookies de session `PHPSESSID`, formulaires — circulent **en clair** sur le réseau. **HTTPS** (port `443`) encapsule HTTP dans **TLS** (*Transport Layer Security*), garantissant trois propriétés :
> 1. **Confidentialité** : le trafic est chiffré.
> 2. **Intégrité** : personne ne peut modifier la réponse en transit.
> 3. **Authentification** : le certificat signé par une autorité de certification (CA) prouve l'identité du serveur.

### Automatiser HTTPS gratuitement avec Let's Encrypt et Certbot

Sur un serveur public disposant d'un vrai nom de domaine pointant vers son IP, **Certbot** installe, configure et renouvelle automatiquement tes certificats TLS gratuits (valides 90 jours) :

```bash
# 1. Activer le module SSL d'Apache
sudo a2enmod ssl

# 2. Installer Certbot et son plugin Apache
sudo apt update
sudo apt install certbot python3-certbot-apache

# 3. Obtenir le certificat et laisser Certbot configurer le VirtualHost HTTPS
sudo certbot --apache -d eduquiz.mondomaine.fr -d www.eduquiz.mondomaine.fr

# 4. Vérifier que le renouvellement automatique (timer systemd) fonctionne
sudo certbot renew --dry-run
```

### Redirection permanente HTTP (80) → HTTPS (443)

Un bon déploiement redirige systématiquement tout le trafic HTTP vers HTTPS :

```apache
<VirtualHost *:80>
    ServerName eduquiz.mondomaine.fr
    ServerAlias www.eduquiz.mondomaine.fr

    # Redirection permanente 301 vers HTTPS
    Redirect permanent / https://eduquiz.mondomaine.fr/
</VirtualHost>

<VirtualHost *:443>
    ServerName eduquiz.mondomaine.fr
    DocumentRoot /var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/public

    SSLEngine on
    SSLCertificateFile      /etc/letsencrypt/live/eduquiz.mondomaine.fr/fullchain.pem
    SSLCertificateKeyFile   /etc/letsencrypt/live/eduquiz.mondomaine.fr/privkey.pem

    # Autoriser uniquement les protocoles TLS modernes (désactiver SSLv3, TLS 1.0, TLS 1.1)
    SSLProtocol all -SSLv3 -TLSv1 -TLSv1.1

    <Directory /var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/public>
        Options -Indexes +FollowSymLinks
        AllowOverride All
        Require all granted
    </Directory>
</VirtualHost>
```

---

## 2. Durcissement (*Hardening*) et en-têtes de sécurité

Par défaut, Apache divulgue sa version exacte et le nom du système d'exploitation dans ses en-têtes HTTP (`Server: Apache/2.4.58 (Ubuntu)`). C'est une information cadeau pour un attaquant cherchant des CVE connues.

### Masquer l'empreinte d'Apache (`/etc/apache2/conf-available/security.conf`)

```apache
# N'envoie que "Server: Apache" sans numéro de version ni OS
ServerTokens Prod

# Supprime le pied de page Apache sur les pages d'erreur (404, 403, 500)
ServerSignature Off

# Désactive la méthode HTTP TRACE (protection contre les attaques XST)
TraceEnable Off
```

### En-têtes de sécurité HTTP (`mod_headers`)

Active d'abord le module :

```bash
sudo a2enmod headers
sudo systemctl restart apache2
```

Puis ajoute ces en-têtes dans ton VirtualHost HTTPS (ou dans `conf-available/security.conf`) pour renforcer les protections vues dans [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]] :

```apache
<IfModule mod_headers.c>
    # HSTS : force le navigateur à n'utiliser que HTTPS pendant 1 an
    Header always set Strict-Transport-Security "max-age=31536000; includeSubDomains"

    # Empêche le navigateur de deviner le type MIME (protection contre certains XSS)
    Header always set X-Content-Type-Options "nosniff"

    # Empêche l'intégration du site dans une <iframe> externe (protection Clickjacking)
    Header always set X-Frame-Options "SAMEORIGIN"

    # Limite les infos envoyées dans l'en-tête Referer lors d'un clic vers un site externe
    Header always set Referrer-Policy "strict-origin-when-cross-origin"

    # CSP : contrôle strict des sources autorisées pour scripts, styles et images
    Header always set Content-Security-Policy "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline';"
</IfModule>
```

> [!warning] Point de vigilance
> Teste toujours ta **Content-Security-Policy (CSP)** dans la console du navigateur (onglet Réseau / Console) avant de la durcir en production : si ton projet charge Bootstrap ou une police depuis un CDN externe, une CSP trop stricte (`default-src 'self'`) les bloquera tant que tu n'ajoutes pas le domaine du CDN dans la règle.

---

## 3. Reverse Proxy (`mod_proxy` + `mod_proxy_http`)

> [!info] Pourquoi du comment
> Les applications backend modernes écrites en **Go** (port `:8080`), **Rust Axum** (port `:3000`) ou **Node.js / Express** (port `:3000`) intègrent leur propre serveur HTTP, mais on évite de les exposer directement sur Internet. On place **Apache en Reverse Proxy** devant elles :
> - Apache gère **HTTPS (Let's Encrypt)**, les ports `80/443`, les logs, la compression et les en-têtes de sécurité.
> - L'application backend reste isolée sur **`127.0.0.1`** (inaccessible de l'extérieur).

```text
[Client HTTPS :443] ──► [Apache Reverse Proxy] ──► http://127.0.0.1:8080/ [API Go / Rust / Node]
```

### Activation et configuration d'un Reverse Proxy

```bash
sudo a2enmod proxy proxy_http headers
sudo systemctl restart apache2
```

```apache
<VirtualHost *:443>
    ServerName api.mondomaine.fr

    SSLEngine on
    SSLCertificateFile    /etc/letsencrypt/live/api.mondomaine.fr/fullchain.pem
    SSLCertificateKeyFile /etc/letsencrypt/live/api.mondomaine.fr/privkey.pem

    # Transmet le nom de domaine d'origine (Host) au backend
    ProxyPreserveHost On

    # Indique au backend que la requête initiale était en HTTPS
    RequestHeader set X-Forwarded-Proto "https"

    # Redirige toutes les requêtes vers l'application locale (ex: API Go sur :8080)
    ProxyPass        / http://127.0.0.1:8080/
    ProxyPassReverse / http://127.0.0.1:8080/

    ErrorLog  ${APACHE_LOG_DIR}/api_error.log
    CustomLog ${APACHE_LOG_DIR}/api_access.log combined
</VirtualHost>
```

> [!tip] Bonne pratique
> Tu peux adapter exactement le même VirtualHost pour une API **Go** (`http://127.0.0.1:8080/`, voir [[Go - Serveurs HTTP, API REST et JSON]]), une API **Node/Express** (`http://127.0.0.1:3000/`, voir [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]]), ou un conteneur **Docker** exposé uniquement sur `127.0.0.1:3000:3000` (voir [[00 - Index Docker|Index Docker]]).

---

## 4. Performances : Compression (`mod_deflate`) et Cache (`mod_expires`)

Pour accélérer considérablement le chargement de tes pages web :

```bash
sudo a2enmod deflate expires
sudo systemctl restart apache2
```

```apache
# Compression Gzip à la volée des fichiers texte (HTML, CSS, JS, JSON, SVG)
<IfModule mod_deflate.c>
    AddOutputFilterByType DEFLATE text/html text/plain text/css
    AddOutputFilterByType DEFLATE application/javascript application/json image/svg+xml
</IfModule>

# Mise en cache navigateur des ressources statiques
<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType image/jpeg "access plus 1 month"
    ExpiresByType image/png  "access plus 1 month"
    ExpiresByType image/webp "access plus 1 month"
    ExpiresByType text/css   "access plus 1 week"
    ExpiresByType application/javascript "access plus 1 week"
</IfModule>
```

---

## Liens connexes

- [[00 - Index Apache|Index Apache]] · [[00 - Accueil]]
- [[Apache - Fichier .htaccess et Réécriture d'URL (mod_rewrite)]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] · [[00 - Index Docker|Index Docker]]
- [[Go - Serveurs HTTP, API REST et JSON]] · [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]]

> [!nav] Continuer la lecture
> [[Apache - Fichier .htaccess et Réécriture d'URL (mod_rewrite)|← .htaccess & mod_rewrite]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]]
