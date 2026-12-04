---
langage: JSON
categorie: API & Sérialisation
niveau: Intermédiaire
tags:
  - json
  - api-rest
  - http
  - rfc9457
  - bts-sio
projets_bts:
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JSON|Index JSON]] [[00 - Index par Catégorie|Catégories]] · [[03 - JSON - Sérialisation|← Sérialisation]] [[05 - JSON - JSON Schema|JSON Schema →]]

# 🔌 JSON — Concevoir une API REST

> [!info] Pourquoi du comment
> Une **API REST** expose des **ressources** (des noms au pluriel : `/api/v1/clients`, `/api/v1/rendez-vous`) manipulées via les verbes HTTP standards. En adoptant des conventions homogènes (codes de statut, pagination, format d'erreur RFC 9457), ton API devient immédiatement prévisible pour tout client web ou mobile.

---

## 1. Verbes HTTP et codes de statut essentiels

| Verbe | Action sur la ressource | Idempotent ? | Codes de succès courants |
| :--- | :--- | :--- | :--- |
| **`GET`** | Lire une ressource ou une collection | Oui | `200 OK` |
| **`POST`** | Créer une nouvelle ressource | Non | `201 Created` (+ en-tête `Location`) |
| **`PUT`** | Remplacer intégralement une ressource | Oui | `200 OK` ou `204 No Content` |
| **`PATCH`** | Modifier partiellement une ressource | Non/Oui* | `200 OK` |
| **`DELETE`** | Supprimer une ressource | Oui | `204 No Content` |

Les codes d'erreur à maîtriser absolument :
- **`400 Bad Request`** : syntaxe JSON invalide ou requête mal formée.
- **`401 Unauthorized`** : authentification absente, expirée ou invalide.
- **`403 Forbidden`** : utilisateur authentifié, mais sans les droits suffisants (RBAC).
- **`404 Not Found`** : ressource introuvable.
- **`422 Unprocessable Entity`** : JSON syntaxiquement valide, mais erreur de validation métier (ex. e-mail mal formé, date dans le passé).
- **`500 Internal Server Error`** : bug imprévu côté serveur (ne jamais exposer la *stack trace* en production !).

---

## 2. En-têtes HTTP obligatoires

```text
POST /api/v1/rendez-vous HTTP/1.1
Host: api.coachsportif.fr
Accept: application/json
Content-Type: application/json; charset=utf-8
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

---

## 3. Pagination cohérente pour les listes

Ne renvoie jamais une table entière sans limite : encapsule tes collections avec des métadonnées de pagination claires.

```json
{
  "data": [
    {
      "id": 12,
      "nom": "KASTNER",
      "date": "2026-11-30T09:00:00Z"
    }
  ],
  "meta": {
    "page": 1,
    "perPage": 20,
    "total": 84,
    "totalPages": 5
  },
  "links": {
    "self": "/api/v1/rendez-vous?page=1&perPage=20",
    "next": "/api/v1/rendez-vous?page=2&perPage=20"
  }
}
```

---

## 4. Format d'erreur homogène (RFC 9457 — Problem Details)

Une bonne API renvoie toujours le même format d'erreur JSON afin que le front-end puisse l'afficher proprement. La norme **RFC 9457** (`application/problem+json`) est utilisée nativement par Symfony et ASP.NET Core :

```json
{
  "type": "https://api.coachsportif.fr/errors/validation",
  "title": "Erreur de validation",
  "status": 422,
  "detail": "Un ou plusieurs champs sont invalides.",
  "errors": {
    "email": ["L'adresse e-mail n'est pas valide."],
    "date": ["La date doit être postérieure à aujourd'hui."]
  }
}
```

> [!tip] Bonne pratique : cohérence des noms de champs
> Choisis une convention unique pour toute ton API — généralement **`camelCase`** (`dateCreation`, `estActif`) en JS/C#/Java/Symfony API Platform, ou **`snake_case`** (`date_creation`, `est_actif`) en Python/Ruby — et ne les mélange jamais dans un même endpoint.

> [!warning] Point de vigilance : `POST` vs sécurité des données exposées
> Ne renvoie jamais directement une entité ORM brute (Doctrine, Entity Framework) en JSON : tu risques d'exposer par accident des champs sensibles (`passwordHash`, `resetToken`) ou de déclencher une boucle infinie de références circulaires. Utilise toujours un **DTO** ou des **groupes de sérialisation** (`#[Groups(['user:read'])]` dans Symfony).

---

> [!nav] Continuer la lecture
> [[03 - JSON - Sérialisation|← Sérialisation]] [[00 - Index JSON|Index JSON]] [[00 - Accueil|Accueil]] [[05 - JSON - JSON Schema|JSON Schema →]]
