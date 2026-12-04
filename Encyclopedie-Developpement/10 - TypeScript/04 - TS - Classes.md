---
langage: TypeScript
categorie: POO
niveau: Fondamental
tags:
  - typescript
  - classes
  - poo
  - heritage
  - encapsulation
projets_bts:
  - Passerelle BTS (C#, JavaScript)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Index par Catégorie|Catégories]] · [[03 - TS - Interfaces et Types|← Interfaces et Types]] [[05 - TS - Génériques|Génériques →]]

# 🔷 TS — Classes et POO

> [!example] Passerelle avec tes acquis BTS
> Tout ce que tu as pratiqué en [[00 - Index C♯|C#]] se transpose presque mot pour mot en TypeScript : `class`, `constructor`, `public`, `private`, `protected`, `readonly`, `extends`, `abstract` et `implements`.

---

## 1. Classes, Visibilité et Promotion de Propriétés

TypeScript reprend le modèle objet classique et ajoute un raccourci très apprécié : la **promotion de propriétés dans le constructeur** (*Parameter Properties*).

### Visibilité, `readonly` et champs privés natifs `#`

- `public` : accessible partout (par défaut en TypeScript, contrairement à `private` par défaut en C# !).
- `private` : accessible uniquement dans la classe (vérifié à la compilation par TS).
- `protected` : accessible dans la classe et ses sous-classes.
- `#champ` : champ privé **natif JavaScript** (vérifié aussi à l'exécution, impossible à lire même depuis du JS externe).

```typescript
class CompteUtilisateur {
  // Champ privé natif JS (inaccessible même après compilation en JS)
  #motDePasseHash: string;

  // Promotion de propriétés : déclare + assigne automatiquement id, email et role !
  constructor(
    public readonly id: number,
    public email: string,
    protected role: "admin" | "etudiant",
    motDePasseHash: string
  ) {
    this.#motDePasseHash = motDePasseHash;
  }

  // Getter / Setter (comme les propriétés get/set en C#)
  get domaineEmail(): string {
    return this.email.split("@")[1] ?? "";
  }

  public verifierMotDePasse(hashTest: string): boolean {
    return this.#motDePasseHash === hashTest;
  }

  public decrire(): string {
    return `[#${this.id}] ${this.email} (${this.role})`;
  }
}

const aubin = new CompteUtilisateur(1, "aubin@eduquiz.fr", "etudiant", "sha256_abc");
console.log(aubin.domaineEmail); // "eduquiz.fr"
// aubin.id = 2;                 // ❌ Erreur : propriété readonly
// aubin.#motDePasseHash;        // ❌ Erreur : champ privé
```

---

## 2. Héritage, Classes Abstraites et Implémentation d'Interfaces

Exactement comme en [[00 - Index C♯|C#]], tu peux définir des contrats (`interface`), factoriser du code dans une `abstract class` et redéfinir des méthodes avec `override`.

```typescript
interface Notifiable {
  envoyerNotification(message: string): void;
}

abstract class Personne {
  constructor(
    public readonly id: number,
    public nom: string
  ) {}

  // Méthode concrète partagée par toutes les sous-classes
  public saluer(): string {
    return `Bonjour, je suis ${this.nom}.`;
  }

  // Méthode abstraite : chaque sous-classe DOIT l'implémenter
  public abstract obtenirRole(): string;
}

class Etudiant extends Personne implements Notifiable {
  constructor(
    id: number,
    nom: string,
    public readonly classe: string
  ) {
    super(id, nom); // Appel obligatoire au constructeur parent
  }

  public override obtenirRole(): string {
    return `Étudiant en ${this.classe}`;
  }

  public envoyerNotification(message: string): void {
    console.log(`[Notif -> ${this.nom}] ${message}`);
  }
}

const eleve = new Etudiant(10, "Aubin", "BTS SIO2 SLAM");
console.log(eleve.saluer());      // "Bonjour, je suis Aubin."
console.log(eleve.obtenirRole()); // "Étudiant en BTS SIO2 SLAM"
```

> [!warning] Point de vigilance
> Contrairement à C# où la visibilité par défaut d'un membre de classe est `private`, en TypeScript elle est **`public`**. Pense à écrire explicitement `private` ou `#` pour préserver ton encapsulation !

---

> [!nav] Continuer la lecture
> [[03 - TS - Interfaces et Types|← Interfaces et Types]] [[00 - Index TypeScript|Index TypeScript]] [[00 - Accueil|Accueil]] [[05 - TS - Génériques|Génériques →]]
