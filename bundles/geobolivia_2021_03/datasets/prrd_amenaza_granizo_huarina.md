---
type: "Dataset"
title: "Mapa de Amenaza por Granizo del Municipio de Huari, 2012"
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
    resource: "https://archive.org/details/geobolivia_prrd.amenaza_granizo_huarina"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.amenaza_granizo_huarina)"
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
      es: "Mapa de Amenaza por Granizo del Municipio de Huari, 2012"
    alt_label:
      - "prrd:amenaza_granizo_huarina"
      - "geobolivia_prrd.amenaza_granizo_huarina"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.amenaza_granizo_huarina/prrd:amenaza_granizo_huarina.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45951
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Amenaza por Granizo del Municipio de Huari, 2012

Cartografía de amenaza climática en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:amenaza_granizo_huarina`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.amenaza_granizo_huarina`](https://archive.org/details/geobolivia_prrd.amenaza_granizo_huarina)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.amenaza_granizo_huarina) (`https://archive.org/details/geobolivia_prrd.amenaza_granizo_huarina`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
