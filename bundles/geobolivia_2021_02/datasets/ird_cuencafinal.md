---
type: "Dataset"
title: "Delimitación de cuencas"
description: "Delimitación de cuencas de la ciudad de La Paz"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.Cuencafinal"
    title: "Ítem archivado en Archive.org (ird.Cuencafinal)"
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
      es: "Delimitación de cuencas"
    alt_label:
      - "ird:Cuencafinal"
      - "ird.Cuencafinal"
  distributions:
    - ref: "https://archive.org/download/ird.Cuencafinal/ird:Cuencafinal.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49876
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Delimitación de cuencas

Delimitación de cuencas de la ciudad de La Paz

## Ficha técnica

- **Capa original:** `ird:Cuencafinal`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.Cuencafinal`](https://archive.org/details/ird.Cuencafinal)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.Cuencafinal) (`https://archive.org/details/ird.Cuencafinal`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
