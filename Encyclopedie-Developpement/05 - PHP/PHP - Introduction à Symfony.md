---
langage: PHP
categorie: Framework
niveau: Avancé
tags:
  - php
  - symfony
  - twig
  - doctrine
  - orm
  - mvc
projets_bts:
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD|← PHPUnit & CI/CD]]

# PHP - Introduction à Symfony

> [!info] Pourquoi du comment
> Construire un routeur, un moteur de vues, une gestion CSRF et un ORM à la main (comme dans `AP-PHP`) est idéal pour comprendre *comment tout fonctionne sous le capot*.
>
> En entreprise, on s'appuie sur un **framework** comme **Symfony** : il fournit une architecture MVC éprouvée, un routage par attributs PHP 8, le moteur de templates **Twig** (échappement XSS automatique), l'ORM **Doctrine** (SQL généré et migrations versionnées), un composant de **Sécurité** complet et un générateur de code (`bin/console`).

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`/var/www/html/SymfonyProject/my_project`**, tu as déjà initialisé un projet **Symfony 8.1** sur **PHP 8.4** équipé de la stack complète moderne :
> - **Doctrine ORM 3.7** + Migrations pour la base de données ;
> - **Twig** pour les vues HTML ;
> - **Symfony Security** pour l'authentification et les rôles ;
> - **AssetMapper + Stimulus / Turbo** pour un front moderne sans Node.js obligatoire ;
> - **MakerBundle** (`bin/console make:...`) et `symfony/apache-pack` ;
> - **Docker Compose** prêt à l'emploi avec **PostgreSQL 16 (`postgres:16-alpine`)** et **Mailpit** (capture locale des e-mails).

---

## ⚠️ Point de vigilance réel dans `SymfonyProject/my_project`

> [!warning] Point de vigilance — `public/index.php` écrasé par l'exercice `Produit`/`Panier`
> Dans `SymfonyProject/my_project/public/index.php`, tu as remplacé le Front Controller Symfony par ton exercice POO `Produit`/`Panier`. Tant que ce fichier reste ainsi, **aucune route Symfony ne peut répondre** !
>
> Voici le fichier `public/index.php` standard à restaurer dès que tu veux relancer Symfony :
> ```php
> <?php
>
> use App\Kernel;
>
> require_once dirname(__DIR__).'/vendor/autoload_runtime.php';
>
> return function (array $context) {
>     return new Kernel($context['APP_ENV'], (bool) $context['APP_DEBUG']);
> };
> ```
> Astuce : garde plutôt tes petits exercices POO dans un fichier séparé (ex: `public/exercice_panier.php`) ou mieux, crée un vrai contrôleur Symfony !

---

## 📚 Les 3 piliers de Symfony par l'exemple

### 1. Le Contrôleur et les routes (`#[Route]`)

Fichier `src/Controller/ProductController.php` :

```php
<?php

namespace App\Controller;

use App\Repository\ProductRepository;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\Routing\Attribute\Route;

class ProductController extends AbstractController
{
    #[Route('/produits', name: 'app_product_index', methods: ['GET'])]
    public function index(ProductRepository $productRepository): Response
    {
        // Injection de dépendances automatique : Symfony fournit le Repository !
        $produits = $productRepository->findAll();

        return $this->render('product/index.html.twig', [
            'titre'    => 'Catalogue',
            'produits' => $produits,
        ]);
    }

    #[Route('/produits/{id}', name: 'app_product_show', requirements: ['id' => '\d+'])]
    public function show(int $id, ProductRepository $productRepository): Response
    {
        $produit = $productRepository->find($id);
        if (!$produit) {
            throw $this->createNotFoundException('Produit introuvable.');
        }

        return $this->render('product/show.html.twig', ['produit' => $produit]);
    }
}
```

### 2. Les templates Twig (`templates/product/index.html.twig`)

Twig sépare strictement affichage et logique, hérite d'un gabarit (`base.html.twig`) et applique **automatiquement `htmlspecialchars`** sur chaque `{{ ... }}` :

```twig
{% extends 'base.html.twig' %}

{% block title %}{{ titre }} - Mon Projet{% endblock %}

{% block body %}
    <h1>{{ titre }}</h1>

    {% if produits is empty %}
        <p>Aucun produit disponible pour le moment.</p>
    {% else %}
        <ul>
            {% for produit in produits %}
                <li>
                    <a href="{{ path('app_product_show', { id: produit.id }) }}">
                        {{ produit.nom }} — {{ produit.prix|number_format(2, ',', ' ') }} €
                    </a>
                </li>
            {% endfor %}
        </ul>
    {% endif %}
{% endblock %}
```

| Syntaxe Twig | Signification |
| :--- | :--- |
| `{{ variable }}` | **Afficher** une valeur (échappée automatiquement contre les XSS) |
| `{% if ... %}` / `{% for ... %}` | **Exécuter** une structure de contrôle ou un bloc (`extends`, `block`) |
| `{# commentaire #}` | **Commentaire** invisible dans le HTML final |
| `path('nom_route', {...})` | Génère l'URL à partir du nom de la route (ne jamais coder les URL en dur) |

### 3. Les Entités Doctrine ORM (`src/Entity/Product.php`)

Une **Entité** est une classe PHP liée à une table SQL. Doctrine se charge du SQL (requêtes préparées automatiques) et des migrations de schéma :

```php
<?php

namespace App\Entity;

use App\Repository\ProductRepository;
use Doctrine\ORM\Mapping as ORM;

#[ORM\Entity(repositoryClass: ProductRepository::class)]
class Product
{
    #[ORM\Id]
    #[ORM\GeneratedValue]
    #[ORM\Column]
    private ?int $id = null;

    #[ORM\Column(length: 120)]
    private string $nom;

    #[ORM\Column]
    private float $prix;

    public function getId(): ?int { return $this->id; }
    public function getNom(): string { return $this->nom; }
    public function setNom(string $nom): static { $this->nom = $nom; return $this; }
    public function getPrix(): float { return $this->prix; }
    public function setPrix(float $prix): static { $this->prix = $prix; return $this; }
}
```

---

## ⚡ Commandes `bin/console` indispensables au quotidien

> [!tip] Bonne pratique — Utilise le MakerBundle et la CLI Symfony
> ```bash
> # Lancer PostgreSQL + Mailpit via Docker Compose
> docker compose up -d
>
> # Créer un contrôleur + sa vue Twig
> php bin/console make:controller ProductController
>
> # Créer ou modifier une entité Doctrine + son Repository
> php bin/console make:entity Product
>
> # Générer et exécuter la migration SQL vers PostgreSQL
> php bin/console make:migration
> php bin/console doctrine:migrations:migrate
>
> # Lister toutes les routes actives du projet
> php bin/console debug:router
>
> # Lancer le serveur de développement local
> symfony server:start
> # (ou sans Symfony CLI : php -S 127.0.0.1:8000 -t public)
> ```

---

## 🔗 Liens connexes
- [[00 - Index PHP|Index PHP]]
- [[00 - Accueil]]
- [[PHP - POO, Namespaces et Autoloading PSR-4]]
- [[PHP - Architecture MVC et Routage]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[SQL - DDL - Création de Tables, Types et Contraintes]]

> [!nav] Continuer la lecture
> [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD|← PHPUnit & CI/CD]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]]
