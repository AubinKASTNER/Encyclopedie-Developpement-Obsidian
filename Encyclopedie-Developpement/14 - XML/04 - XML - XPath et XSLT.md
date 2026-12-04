---
langage: XML
categorie: Validation & Requêtage
niveau: Intermédiaire
tags:
  - xml
  - xpath
  - xslt
  - requetage
  - transformation
  - bts-sio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[03 - XML - DTD et XSD|← DTD et XSD]] [[05 - XML - Parsing|Parsing →]]

# 🔍 XML — Interrogation (XPath) et Transformation (XSLT)

> [!info] Pourquoi du comment
> **XPath** extrait n'importe quelle donnée d'un arbre XML en une ligne (un peu comme SQL sur un arbre), tandis que **XSLT** transforme un document XML en page HTML, fichier CSV ou autre format XML de façon purement déclarative.

---

## 1. Interroger un arbre XML avec XPath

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

## 2. Transformer du XML avec XSLT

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

> [!nav] Continuer la lecture
> [[03 - XML - DTD et XSD|← DTD et XSD]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[05 - XML - Parsing|Parsing →]]
