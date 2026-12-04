---
langage: XML
categorie: Parsing & Sécurité
niveau: Avancé
tags:
  - xml
  - dom
  - sax
  - stax
  - soap
  - svg
  - parsing
projets_bts:
  - CreditCeleste2partie
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[04 - XML - XPath et XSLT|← XPath et XSLT]] [[06 - XML - Sécurité XXE|Sécurité XXE →]]

# ⚙️ XML — Parsing (DOM, SAX, StAX) et Formats (SVG, SOAP)

> [!info] Pourquoi du comment
> Pour exploiter un document XML dans ton code, deux grandes stratégies s'opposent : charger **tout l'arbre en mémoire** (**DOM**) pour le parcourir librement, ou lire le fichier **en flux continu** (**SAX / StAX**) pour traiter des exports de plusieurs gigaoctets sans saturer la RAM.

---

## 1. DOM vs SAX vs StAX : quelle stratégie de parsing ?

| Approche | Fonctionnement | Empreinte RAM | Modification / XPath | Quand l'utiliser ? |
| :--- | :--- | :--- | :--- | :--- |
| **DOM** (*Document Object Model*) | Charge **tout** le XML sous forme d'arbre en RAM | Élevée (~3 à 5× la taille du fichier) | Oui (lecture aléatoire, XPath, écriture) | Fichiers petits/moyens (< 50 Mo), config, API |
| **SAX** (*Simple API for XML*) | Modèle **Push** : déclenche des callbacks (`startElement`, `endElement`) au fil de la lecture | **Minuscule** (constante) | Non (lecture séquentielle seule) | Très gros fichiers (plusieurs Go) en lecture seule |
| **StAX** (*Streaming API for XML*) | Modèle **Pull** : ton code demande l'événement suivant via un itérateur (`XMLReader`, `iterparse`) | **Minuscule** (constante) | Non (mais contrôle fin, on peut s'arrêter tôt) | Gros flux XML quand on veut un code plus lisible que SAX |

---

## 2. Exemples concrets de parsing (Python, C#, PHP)

### Python (`defusedxml` & `xml.etree.ElementTree`)
La bibliothèque standard `xml.etree.ElementTree` est simple pour du XML interne maîtrisé, mais dès que le XML provient d'une source externe, utilise **`defusedxml`** (même API, protection anti-XXE et anti-bombe mémoire intégrée !).

```python
import defusedxml.ElementTree as ET

# Lecture sécurisée d'un fichier .csproj ou catalogue.xml
arbre = ET.parse("catalogue.xml")
racine = arbre.getroot()

for produit in racine.findall("produit"):
    pid = produit.attrib["id"]
    nom = produit.findtext("nom", default="Inconnu")
    prix = float(produit.attrib["prix"])
    print(f"[{pid}] {nom} — {prix:.2f} €")
```

### C# (`XDocument` / LINQ to XML)
En C#, **`System.Xml.Linq`** (`XDocument`) — déjà référencé dans tes projets `CreditCeleste.csproj` via `<Reference Include="System.Xml.Linq" />` ! — combine le parsing DOM avec la puissance de **LINQ**.

```csharp
using System.Xml.Linq;

XDocument doc = XDocument.Load("catalogue.xml");

var abordables = doc.Descendants("produit")
    .Where(p => (decimal)p.Attribute("prix")! < 50m)
    .Select(p => new
    {
        Id = (int)p.Attribute("id")!,
        Nom = (string)p.Element("nom")!
    });

foreach (var item in abordables)
{
    Console.WriteLine($"{item.Id} : {item.Nom}");
}
```

### PHP (`SimpleXML` & `DOMDocument`)
PHP propose **`SimpleXML`** pour une lecture concise et **`DOMDocument`** (+ `DOMXPath`) pour les besoins avancés (XPath, validation XSD, manipulation fine).

```php
<?php
declare(strict_types=1);

$xml = simplexml_load_file('catalogue.xml', 'SimpleXMLElement', LIBXML_NONET);
if ($xml === false) {
    throw new RuntimeException('XML invalide');
}

foreach ($xml->produit as $produit) {
    echo sprintf(
        "[%s] %s (%s €)\n",
        (string) $produit['id'],
        (string) $produit->nom,
        (string) $produit['prix']
    );
}
```

---

## 3. Les formats majeurs bâtis sur XML

Tu utilises XML tous les jours, souvent sans même le savoir :

- **SVG (*Scalable Vector Graphics*)** : images vectorielles redimensionnables à l'infini, intégrables directement dans du HTML et stylables en CSS (voir [[00 - Index HTML & CSS|Index HTML & CSS]]).
- **RSS / Atom** : flux de syndication pour suivre les actualités et podcasts.
- **SOAP / WSDL** : protocole de services Web d'entreprise (banques, assurances, santé) où WSDL décrit le contrat des méthodes et XSD valide chaque enveloppe SOAP.
- **Maven (`pom.xml`) & MSBuild (`.csproj`)** : descripteurs de build et dépendances en Java et .NET.
- **DOCX, XLSX, PPTX, ODT** : ce sont en réalité des **archives ZIP** contenant des fichiers XML ! Renomme ton `RAPPORT DE STAGE.docx` en `.zip` et ouvre-le : tu découvriras `word/document.xml`.

Exemple d'une icône vectorielle **SVG** (pur XML !) :

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="64" height="64">
  <circle cx="50" cy="50" r="45" fill="#2563eb" />
  <text x="50" y="58" text-anchor="middle" fill="#ffffff" font-size="28">XML</text>
</svg>
```

---

> [!nav] Continuer la lecture
> [[04 - XML - XPath et XSLT|← XPath et XSLT]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[06 - XML - Sécurité XXE|Sécurité XXE →]]
