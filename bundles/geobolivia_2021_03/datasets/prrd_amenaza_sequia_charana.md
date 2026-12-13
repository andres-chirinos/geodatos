---
type: "Dataset"
title: "Mapa de Amenza por Sequia - Municipio Charaña"
description: "Cartografía de amenaza climática en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.amenaza_sequia_charana"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.amenaza_sequia_charana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Amenza por Sequia - Municipio Charaña"
    alt_label:
      - "prrd:amenaza_sequia_charana"
      - "geobolivia_prrd.amenaza_sequia_charana"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.amenaza_sequia_charana/prrd:amenaza_sequia_charana.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 747425
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Amenza por Sequia - Municipio Charaña

Cartografía de amenaza climática en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:amenaza_sequia_charana`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.amenaza_sequia_charana`](https://archive.org/details/geobolivia_prrd.amenaza_sequia_charana)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.amenaza_sequia_charana) (`https://archive.org/details/geobolivia_prrd.amenaza_sequia_charana`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
