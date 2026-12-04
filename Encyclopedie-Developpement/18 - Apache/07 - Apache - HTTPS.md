---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Avancé
tags:
  - apache
  - https
  - ssl-tls
  - certbot
  - securite
  - hardening
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[06 - Apache - Rewrite|← Rewrite]] [[08 - Apache - Reverse Proxy|Reverse Proxy →]]

# 🔒 Apache — HTTPS (SSL/TLS) et Sécurité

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

> [!nav] Continuer la lecture
> [[06 - Apache - Rewrite|← Rewrite]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]] [[08 - Apache - Reverse Proxy|Reverse Proxy →]]
