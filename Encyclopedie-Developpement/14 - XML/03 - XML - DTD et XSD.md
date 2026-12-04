---
langage: XML
categorie: Validation & Requêtage
niveau: Intermédiaire
tags:
  - xml
  - dtd
  - xsd
  - validation
  - xmllint
  - bts-sio
projets_bts:
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[02 - XML - Namespaces|← Namespaces]] [[04 - XML - XPath et XSLT|XPath et XSLT →]]

# 📐 XML — Validation (DTD et XSD)

> [!info] Pourquoi du comment
> La grande force historique de XML est la **validation de contrat** : un schéma **XSD** (ou historiquement une **DTD**) vérifie automatiquement qu'un document respecte une structure métier stricte (balises autorisées, ordre, cardinalités, types et expressions régulières) avant même que ton application ne traite les données.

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

> [!nav] Continuer la lecture
> [[02 - XML - Namespaces|← Namespaces]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[04 - XML - XPath et XSLT|XPath et XSLT →]]
