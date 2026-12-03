---
langage: XML
categorie: Validation & Requêtage
niveau: Intermédiaire
tags:
  - xml
  - dtd
  - xsd
  - xpath
  - xslt
  - validation
  - bts-sio
projets_bts:
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[XML - Syntaxe, Arbre DOM, Attributs et Namespaces|← Syntaxe & Namespaces]] [[XML - Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)|Parsing, Formats & XXE →]]

# 📐 XML — Validation (DTD, XSD) et Interrogation (XPath, XSLT)

> [!info] Pourquoi du comment
> La grande force historique de XML est son **triptyque outillé** : **XSD** vérifie automatiquement qu'un document respecte un contrat métier strict, **XPath** extrait n'importe quelle donnée en une ligne comme du SQL sur un arbre, et **XSLT** transforme un document XML en page HTML, PDF ou autre XML sans écrire de code impératif.

---

## 1. « Bien formé » vs « Valide » : la distinction clé

Ne confonds jamais ces deux niveaux de conformité (classique aux examens et entretiens !) :

- **Bien formé (*well-formed*)** : le XML respecte la **syntaxe de base** (une seule racine, balises fermées, bonne imbrication). Tout parseur peut le lire.
- **Valide (*valid*)** : le XML est **d'abord bien formé**, ET il respecte en plus les règles métier d'un **schéma** (DTD ou XSD) : noms de balises autorisés, ordre précis, cardinalités et types de données.

> [!example] Dans tes projets BTS
> Regarde la ligne 5 de ton fichier `SymfonyProject/my_project/phpunit.dist.xml` :
> `xsi:noNamespaceSchemaLocation="vendor/phpunit/phpunit/phpunit.xsd"`
> C'est exactement ce mécanisme ! Avant même d'exécuter tes tests, PHPUnit (et ton IDE) valide ton XML contre `phpunit.xsd` pour détecter toute faute de frappe dans une option de configuration.

---

## 2. DTD (historique) vs XSD (standard moderne)

### Aperçu DTD (*Document Type Definition*)
Apparue dès 1998, la DTD utilise une syntaxe qui n'est **pas** du XML et ne connaît quasiment aucun type de données (tout est du texte `#PCDATA`). Elle est aujourd'hui obsolète pour les nouveaux projets (et source de failles XXE si mal configurée).

```xml
<!-- DTD minimaliste : pas de typage entier, ni de regex, ni de namespaces -->
<!ELEMENT catalogue (produit+)>
<!ELEMENT produit (nom, prix)>
<!ATTLIST produit id ID #REQUIRED>
<!ELEMENT nom (#PCDATA)>
<!ELEMENT prix (#PCDATA)>
```

### XSD (*XML Schema Definition*) — le standard typé
Écrit **en XML lui-même** (namespace `xs:`), **XSD** offre un typage riche (`xs:string`, `xs:integer`, `xs:decimal`, `xs:boolean`, `xs:date`), des cardinalités précises (`minOccurs`, `maxOccurs`) et des contraintes fines (`xs:restriction` avec `pattern`, `minInclusive`, `enumeration`).

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">

  <xs:element name="catalogue">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="produit" maxOccurs="unbounded">
          <xs:complexType>
            <xs:sequence>
              <xs:element name="nom" type="xs:string" />
              <xs:element name="prix">
                <xs:simpleType>
                  <xs:restriction base="xs:decimal">
                    <xs:minInclusive value="0.01" />
                  </xs:restriction>
                </xs:simpleType>
              </xs:element>
              <xs:element name="codeSku">
                <xs:simpleType>
                  <xs:restriction base="xs:string">
                    <xs:pattern value="[A-Z]{3}-[0-9]{4}" />
                  </xs:restriction>
                </xs:simpleType>
              </xs:element>
              <xs:element name="dateAjout" type="xs:date" minOccurs="0" />
            </xs:sequence>
            <xs:attribute name="id" type="xs:integer" use="required" />
          </xs:complexType>
        </xs:element>
      </xs:sequence>
    </xs:complexType>
  </xs:element>

</xs:schema>
```

En ligne de commande sous Linux, tu peux valider un XML contre un XSD instantanément avec **`xmllint`** :

```bash
xmllint --noout --schema catalogue.xsd catalogue.xml
```

---

## 3. Interroger un arbre XML avec XPath

**XPath** (*XML Path Language*) permet de naviguer dans un document XML (et même dans le DOM HTML en web scraping ou tests E2E Playwright/Selenium !) avec une syntaxe proche des chemins de fichiers.

Prenons ce document `catalogue.xml` :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<catalogue>
  <produit id="1" categorie="peripherique" prix="39.90">
    <nom>Souris ergonomique</nom>
    <stock>12</stock>
  </produit>
  <produit id="2" categorie="ecran" prix="249.00">
    <nom>Écran 27 pouces</nom>
    <stock>0</stock>
  </produit>
  <produit id="3" categorie="peripherique" prix="29.00">
    <nom>Clavier mécanique</nom>
    <stock>5</stock>
  </produit>
</catalogue>
```

Voici les requêtes **XPath** indispensables à maîtriser :

| Expression XPath | Résultat retourné |
| :--- | :--- |
| `/catalogue/produit/nom` | Tous les nœuds `<nom>` enfants directs de `<produit>` |
| `//nom/text()` | Le texte brut de tous les `<nom>` à n'importe quelle profondeur |
| `/catalogue/produit[1]/nom` | Le premier produit (**attention : XPath commence à l'index 1 !**) |
| `/catalogue/produit[@prix < 50]/nom` | Les noms des produits dont l'attribut `prix` est inférieur à 50 |
| `//produit[@categorie='peripherique' and stock > 0]` | Périphériques en stock uniquement |
| `count(//produit)` | Nombre total de produits (`3`) |
| `sum(//produit/@prix)` | Somme de tous les attributs `prix` (`317.9`) |

> [!warning] Piège classique en XPath : l'indexation commence à `1`
> Contrairement à Python, PHP, JS ou C# où les tableaux commencent à `0`, en XPath le premier élément est toujours `[1]` (`produit[1]`) et le dernier s'écrit `[last()]`.

---

## 4. Transformer du XML avec XSLT

**XSLT** (*eXtensible Stylesheet Language Transformations*) est un langage déclaratif écrit en XML qui transforme un document XML source en **HTML**, en **texte brut** (CSV) ou en **un autre format XML** (par exemple convertir un export ERP vers le format Factur-X).

Voici une feuille de style `catalogue.xsl` qui génère un tableau HTML propre à partir de `catalogue.xml` :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" encoding="UTF-8" indent="yes" />

  <xsl:template match="/">
    <html lang="fr">
      <body>
        <h1>Catalogue produits</h1>
        <table>
          <tr>
            <th>Produit</th>
            <th>Prix (€)</th>
            <th>Stock</th>
          </tr>
          <xsl:for-each select="catalogue/produit">
            <xsl:sort select="@prix" data-type="number" order="ascending" />
            <tr>
              <td><xsl:value-of select="nom" /></td>
              <td><xsl:value-of select="@prix" /></td>
              <td>
                <xsl:choose>
                  <xsl:when test="stock &gt; 0">En stock (<xsl:value-of select="stock" />)</xsl:when>
                  <xsl:otherwise>Rupture</xsl:otherwise>
                </xsl:choose>
              </td>
            </tr>
          </xsl:for-each>
        </table>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
```

Tu peux appliquer cette transformation en ligne de commande avec `xsltproc` :

```bash
xsltproc catalogue.xsl catalogue.xml > catalogue.html
```

---

## Liens connexes

- [[XML - Syntaxe, Arbre DOM, Attributs et Namespaces]] — Syntaxe de base, attributs et espaces de noms
- [[XML - Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)]] — Parsing applicatif et faille critique XXE
- [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)]] — Comparer XSD/XPath avec JSON Schema/JSONPath
- [[00 - Index HTML & CSS|Index HTML & CSS]] · [[00 - Index XML|Index XML]]

> [!nav] Continuer la lecture
> [[XML - Syntaxe, Arbre DOM, Attributs et Namespaces|← Syntaxe & Namespaces]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[XML - Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)|Parsing, Formats & XXE →]]
