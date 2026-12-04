---
langage: Diagrammes & Modélisation
categorie: Gestion de Projet & Architecture
niveau: Intermédiaire
tags:
  - architecture
  - deploiement
  - 3-tiers
  - lamp
  - bts-sio
projets_bts:
  - eduQuiz
  - Crédit Céleste
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[09 - Diagrammes - Gantt et PERT|← Gantt et PERT]] [[00 - Index Linux|Linux →]]

# 🏗️ Diagrammes — Architecture et Déploiement

> [!info] Pourquoi du comment
> Pour les dossiers techniques et soutenances **BTS SIO E5/E6**, le jury attend un schéma clair montrant **comment ton application est découpée** (couches logicielles / composants) et **sur quelles machines elle est déployée** (infrastructure, protocoles et ports).

---

## 1. Architecture 3-tiers et déploiement LAMP (exemple eduQuiz)

Une application Web moderne sépare trois niveaux (*tiers*) :
1. **Tiers Présentation (Client)** : navigateur web (HTML5, CSS3, JS) qui ne contient aucune logique de sécurité critique.
2. **Tiers Logique / Métier (Serveur Web & Applicatif)** : Apache (avec `.htaccess` pointant uniquement sur `public/index.php`) + PHP-FPM exécutant le MVC (`Router`, `Middleware`, `Controllers`, `Models`).
3. **Tiers Données (Serveur BDD)** : MariaDB / MySQL hébergeant les 13 tables, isolé sur le réseau interne (non exposé sur Internet).

> [!example] Dans tes projets BTS
> Dans **eduQuiz**, seul le dossier `public/` est exposé par Apache (`public/index.php`, `public/.htaccess`), tandis que `app/` et `config/` restent hors de la racine web. En parallèle, dans **Crédit Céleste** (`CiscoPacketTracer/02-Réseaux-CreditCeleste.pkt`), tu as travaillé la segmentation réseau des serveurs et postes clients.

```mermaid
flowchart LR
    subgraph CLIENT["Poste Client (Navigateur)"]
        UI["Vues HTML5 / CSS3 / JS<br/>(Desktop & Mobile)"]
    end

    subgraph DMZ["Serveur Web / Applicatif (Linux Debian)"]
        APACHE["Apache HTTPD / Reverse Proxy<br/>Racine exposée : /public"]
        subgraph MVC["Application PHP 8 (eduQuiz / app)"]
            ROUT["Core : Router"]
            MW["Middlewares : Auth, RBAC, CSRF"]
            CTRL["Controllers & Views"]
            MOD["Models & Core/Database (PDO)"]
            ROUT --> MW --> CTRL --> MOD
        end
        APACHE -->|"FastCGI / mod_php"| ROUT
    end

    subgraph DATA["Serveur Base de Données (Réseau privé)"]
        DB[("MariaDB / MySQL<br/>Base eduQuiz (13 tables)")]
    end

    subgraph EXT["Service Externe"]
        SMTP["Serveur SMTP<br/>(Messagerie)"]
    end

    UI <-->|"HTTPS (TCP 443)"| APACHE
    MOD <-->|"Requêtes préparées PDO<br/>(TCP 3306 interne)"| DB
    CTRL -->|"STARTTLS (TCP 587)"| SMTP
```

---

## 2. Checklist d'un schéma d'architecture irréprochable en soutenance

- Indique toujours les **zones de confiance** (Client, DMZ / Serveur Web, Réseau interne / BDD).
- Précise les **protocoles et ports** sur chaque liaison (`HTTPS / 443`, `TCP / 3306`, `SMTP / 587`).
- Mentionne les **mesures de sécurité structurelles** visibles sur le schéma : isolation du dossier `public/`, HTTPS obligatoire, base de données non exposée sur Internet, requêtes préparées PDO.

---

> [!nav] Continuer la lecture
> [[09 - Diagrammes - Gantt et PERT|← Gantt et PERT]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[00 - Index Linux|Linux →]]
