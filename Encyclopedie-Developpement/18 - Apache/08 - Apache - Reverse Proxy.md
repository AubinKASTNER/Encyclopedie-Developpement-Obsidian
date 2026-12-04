---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Avancé
tags:
  - apache
  - reverse-proxy
  - mod_proxy
  - performances
  - cache
  - compression
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[07 - Apache - HTTPS|← HTTPS]] [[00 - Index Apache|Index Apache →]]

# 🔄 Apache — Reverse Proxy, Compression et Cache

## 1. Reverse Proxy (`mod_proxy` + `mod_proxy_http`)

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
> Tu peux adapter exactement le même VirtualHost pour une API **Go** (`http://127.0.0.1:8080/`), une API **Node/Express** (`http://127.0.0.1:3000/`), ou un conteneur **Docker** exposé uniquement sur `127.0.0.1:3000:3000` (voir [[00 - Index Docker|Index Docker]]).

---

## 2. Performances : Compression (`mod_deflate`) et Cache (`mod_expires`)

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

> [!nav] Continuer la lecture
> [[07 - Apache - HTTPS|← HTTPS]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]]
