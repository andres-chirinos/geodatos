---
type: "Dataset"
title: "Riesgo"
description: "Riesgo en las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.BRGM"
    title: "Ítem archivado en Archive.org (geobolivia_ird.BRGM)"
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
      es: "Riesgo"
    alt_label:
      - "ird:BRGM"
      - "geobolivia_ird.BRGM"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.BRGM/ird:BRGM.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2011398
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Riesgo

Riesgo en las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:BRGM`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.BRGM`](https://archive.org/details/geobolivia_ird.BRGM)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.BRGM) (`https://archive.org/details/geobolivia_ird.BRGM`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
