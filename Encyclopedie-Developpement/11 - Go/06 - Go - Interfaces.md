---
langage: Go
categorie: Abstraction & Architecture
niveau: Intermédiaire
tags:
  - go
  - interfaces
  - any
  - type-switch
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[05 - Go - Pointeurs et Structs|← Pointeurs et Structs]] [[07 - Go - Génériques|Génériques →]]

# 🐹 Go — Interfaces Implicites et `any`

> [!info] Pourquoi du comment
> C'est l'une des idées les plus élégantes de Go : les **interfaces implicites**. Contrairement à [[00 - Index C♯|C#]] ou [[00 - Index PHP|PHP]], tu n'écris **jamais** `implements MonInterface`.
>
> Dès qu'une `struct` possède les méthodes demandées par une interface, elle la satisfait automatiquement ! Cela permet de découpler complètement tes modules et de créer des interfaces *côté consommateur*, exactement là où tu en as besoin (idéal pour les tests et les mocks).

---

## 1. Interfaces implicites (*duck typing* statique)

En Go, on résume ce principe par : *« Si ça marche comme un canard et que ça cancane comme un canard, c'est un canard — vérifié à la compilation ! »*

```go
package main

import "fmt"

// Petite interface ciblée (en Go, les meilleures interfaces ont 1 ou 2 méthodes !)
type Notificateur interface {
	Envoyer(message string) error
}

type EmailNotif struct{ Destinataire string }

// Aucun mot-clé "implements" : avoir Envoyer(string) error suffit !
func (e EmailNotif) Envoyer(message string) error {
	fmt.Printf("[EMAIL -> %s] %s\n", e.Destinataire, message)
	return nil
}

type SmsNotif struct{ Numero string }

func (s SmsNotif) Envoyer(message string) error {
	fmt.Printf("[SMS -> %s] %s\n", s.Numero, message)
	return nil
}

// Cette fonction accepte n'importe quel Notificateur (réel ou mock en test)
func alerterAdmin(n Notificateur, texte string) {
	_ = n.Envoyer(texte)
}

func main() {
	alerterAdmin(EmailNotif{Destinataire: "admin@site.fr"}, "Disque plein à 90 %")
	alerterAdmin(SmsNotif{Numero: "0600000000"}, "Serveur redémarré")
}
```

### Les 4 interfaces stars de la bibliothèque standard

Presque tout l'écosystème Go repose sur ces mini-interfaces à **une seule méthode** :

| Interface | Signature | Rôle |
| :--- | :--- | :--- |
| **`error`** | `Error() string` | Tout type implémentant cette méthode est une erreur Go |
| **`fmt.Stringer`** | `String() string` | Personnalise l'affichage dans `fmt.Println` (comme `ToString()` en C#) |
| **`io.Reader`** | `Read(p []byte) (int, error)` | Source de flux d'octets (fichier, requête HTTP, chaîne, compression) |
| **`io.Writer`** | `Write(p []byte) (int, error)` | Destination d'octets (fichier, réponse HTTP, terminal, buffer) |

> [!tip] Proverbe Go : *Accept interfaces, return structs*
> Dans tes signatures, accepte des **interfaces** en paramètres (pour rester flexible et testable) et retourne des **structs concrètes** (pour laisser les appelants accéder à tout le type).

---

## 2. Le type `any`, assertions de type et `type switch`

Depuis Go 1.18, **`any`** est un alias de l'interface vide `interface{}` (qui ne demande aucune méthode, donc **tous les types** la satisfont). On l'utilise avec parcimonie (par exemple pour du JSON arbitraire).

Pour retrouver le type concret derrière une interface, on utilise une **assertion de type** sécurisée (`v, ok := x.(T)`) ou un **`type switch`** :

```go
package main

import "fmt"

func decrire(valeur any) {
	// 1. Assertion de type sécurisée (ne panique jamais avec `, ok`)
	if texte, ok := valeur.(string); ok {
		fmt.Println("C'est une chaîne de taille", len(texte))
		return
	}

	// 2. Type switch : propre pour gérer plusieurs types possibles
	switch v := valeur.(type) {
	case int:
		fmt.Printf("Entier : %d\n", v)
	case bool:
		fmt.Printf("Booléen : %t\n", v)
	default:
		fmt.Printf("Type inconnu : %T\n", v)
	}
}
```

---

> [!nav] Continuer la lecture
> [[05 - Go - Pointeurs et Structs|← Pointeurs et Structs]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[07 - Go - Génériques|Génériques →]]
