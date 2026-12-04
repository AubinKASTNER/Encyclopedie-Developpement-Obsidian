---
langage: Docker
categorie: Construction d'images
niveau: Intermédiaire
tags:
  - docker
  - dockerfile
  - build
  - cache
  - dockerignore
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[02 - Docker - Commandes|← Commandes]] [[04 - Docker - Multi-Stage|Multi-Stage →]]

# 📄 Docker — `Dockerfile`, Couches et Cache de Build

> [!info] Pourquoi du comment
> Les images officielles sur Docker Hub (`php`, `postgres`, `nginx`, `python`…) sont d'excellentes bases, mais elles ne contiennent pas **ton code source**, tes extensions PHP spécifiques (`pdo_mysql`, `intl`, `opcache`) ni ta configuration Apache.
>
> Un **`Dockerfile`** est un fichier texte sans extension qui décrit, **étape par étape**, la recette exacte pour construire automatiquement ta propre image Docker reproductible. À partir de ce fichier, n'importe qui (ou un pipeline CI/CD) peut reconstruire exactement la même image avec une seule commande : `docker build`.

---

## 1. Anatomie d'un `Dockerfile` : les instructions essentielles

Chaque instruction d'un `Dockerfile` est écrite en MAJUSCULES par convention et crée généralement une **nouvelle couche (*layer*)** dans l'image finale.

| Instruction | Rôle | Exemple |
| :--- | :--- | :--- |
| `FROM` | Définit l'**image de base** (toujours la 1re instruction) | `FROM php:8.3-apache` |
| `WORKDIR` | Définit le **répertoire de travail** courant (le crée s'il n'existe pas) | `WORKDIR /var/www/html` |
| `COPY` | Copie des fichiers/dossiers de l'hôte vers l'image | `COPY composer.json composer.lock ./` |
| `RUN` | Exécute une commande **pendant le build** (installation de paquets, compilation) | `RUN docker-php-ext-install pdo_mysql` |
| `ENV` | Définit une **variable d'environnement persistante** (build + exécution) | `ENV APP_ENV=prod` |
| `ARG` | Définit une variable **uniquement pendant le build** (`--build-arg`) | `ARG PHP_VERSION=8.3` |
| `EXPOSE` | **Documente** le port sur lequel le conteneur écoute (ne le publie pas seul !) | `EXPOSE 80` |
| `USER` | Change l'utilisateur actif pour les instructions suivantes et le démarrage | `USER www-data` |
| `CMD` | Commande **par défaut** lancée au démarrage du conteneur (remplaçable) | `CMD ["apache2-foreground"]` |
| `ENTRYPOINT` | Exécutable **principal** du conteneur (les arguments de `docker run` s'y ajoutent) | `ENTRYPOINT ["php", "bin/console"]` |

### `CMD` vs `ENTRYPOINT` : ne plus jamais les confondre

- **`CMD`** fournit une commande par défaut que l'utilisateur peut **entièrement remplacer** lors du `docker run`.
  - Si `CMD ["apache2-foreground"]`, alors `docker run mon-app bash` lance `bash` à la place d'Apache.
- **`ENTRYPOINT`** verrouille l'exécutable principal ; tout ce que tu passes après le nom de l'image dans `docker run` devient un **argument** de cet exécutable.
  - On peut même les **combiner** : `ENTRYPOINT` définit le programme, et `CMD` fournit les arguments par défaut !

```dockerfile
# Combinaison classique : ENTRYPOINT + CMD
ENTRYPOINT ["ping"]
CMD ["-c", "3", "localhost"]
```
- `docker run mon-ping` exécute `ping -c 3 localhost`.
- `docker run mon-ping -c 1 8.8.8.8` exécute `ping -c 1 8.8.8.8` (seul `CMD` est remplacé).

> [!warning] Point de vigilance : préfère toujours la forme JSON (*exec form*)
> Écris `CMD ["apache2-foreground"]` plutôt que `CMD apache2-foreground`.
> Sans crochets (*shell form*), Docker lance `/bin/sh -c apache2-foreground`, ce qui fait que `/bin/sh` devient le PID 1 et **ne transmet pas correctement le signal `SIGTERM`** lors d'un `docker stop` (le conteneur attend alors 10 secondes avant d'être tué brutalement).

---

## 2. Le système de couches (*layers*) et l'optimisation du cache

C'est le concept le plus important pour écrire des `Dockerfile` rapides et efficaces.

Chaque instruction `FROM`, `RUN`, `COPY` crée une **couche immuable** mise en cache par Docker. Lors du prochain `docker build` :
- Si une instruction et les fichiers qu'elle copie **n'ont pas changé**, Docker réutilise le cache instantanément (`CACHED`).
- Dès qu'une couche change, **elle-même et TOUTES les couches suivantes** sont invalidées et reconstruites !

### Règle d'or : du moins changeant au plus changeant

**Mauvaise pratique** (re-télécharge toutes les dépendances Composer à chaque modification d'une ligne PHP) :
```dockerfile
FROM php:8.3-apache
WORKDIR /var/www/html
COPY . .                    # ❌ Invalide le cache dès qu'un seul fichier .php change !
RUN composer install        # ❌ Réexécuté à CHAQUE build !
```

**Bonne pratique** (copier les fichiers de dépendances **avant** le code source) :
```dockerfile
FROM php:8.3-apache
WORKDIR /var/www/html

# 1. Copier UNIQUEMENT les manifests de dépendances (changent rarement)
COPY composer.json composer.lock ./

# 2. Installer les dépendances (mis en cache tant que composer.lock ne bouge pas !)
RUN composer install --no-dev --optimize-autoloader --no-scripts

# 3. Copier le reste du code source en dernier (change souvent)
COPY . .
```

> [!tip] Bonne pratique : regrouper les `RUN apt-get` et nettoyer le cache
> Chaque `RUN` crée une couche. Si tu fais `apt-get install` dans un `RUN` et `rm -rf /var/lib/apt/lists/*` dans un **autre** `RUN`, les fichiers supprimés restent stockés dans la couche précédente ! Enchaîne-les toujours avec `&&` dans un seul `RUN` :
> ```dockerfile
> RUN apt-get update && apt-get install -y --no-install-recommends \
>         git \
>         unzip \
>         libpq-dev \
>     && docker-php-ext-install pdo pdo_pgsql opcache \
>     && rm -rf /var/lib/apt/lists/*
> ```

---

## 3. Le fichier `.dockerignore`

Avant même de lancer le build, le client Docker envoie tout le **contexte de build** (le dossier `.`) au daemon. Sans `.dockerignore`, il envoie aussi `.git/`, `vendor/`, `node_modules/`, les fichiers `.env` locaux et les logs — ce qui ralentit énormément le build et risque de **fuiter des secrets** dans l'image !

Place toujours un `.dockerignore` à côté de ton `Dockerfile` (même syntaxe que `.gitignore`) :

```gitignore
# Contrôle de version et IDE
.git
.gitignore
.vscode
.idea

# Dépendances locales (réinstallées proprement dans l'image)
vendor/
node_modules/

# Fichiers sensibles et cache local
.env
.env.local
var/cache/
var/log/

# Fichiers Docker eux-mêmes
Dockerfile
compose.yaml
compose.override.yaml
README.md
```

---

## 4. Construire et tagger une image (`docker build`)

```bash
# Construire l'image à partir du Dockerfile du dossier courant (.)
docker build -t mon-app:1.0 .

# Tagger avec plusieurs versions en même temps
docker build -t mon-app:1.0 -t mon-app:latest .

# Spécifier un Dockerfile alternatif (ex. Dockerfile.prod) et passer un ARG
docker build -f Dockerfile.prod --build-arg APP_ENV=prod -t mon-app:1.0 .

# Forcer une reconstruction complète sans utiliser le cache
docker build --no-cache -t mon-app:1.0 .
```

> [!warning] Point de vigilance : n'oublie pas le point `.` à la fin !
> Le `.` final dans `docker build -t mon-app:1.0 .` indique le **contexte de build** (le répertoire contenant les fichiers accessibles aux instructions `COPY`). L'oublier provoque immédiatement une erreur `requires exactly 1 argument`.

---

> [!nav] Continuer la lecture
> [[02 - Docker - Commandes|← Commandes]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[04 - Docker - Multi-Stage|Multi-Stage →]]
