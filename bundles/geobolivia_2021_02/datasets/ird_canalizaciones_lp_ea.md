---
type: "Dataset"
title: "Canalizaciones"
description: "Canaización en las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.canalizaciones_LP_EA"
    title: "Ítem archivado en Archive.org (ird.canalizaciones_LP_EA)"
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
      es: "Canalizaciones"
    alt_label:
      - "ird:canalizaciones_LP_EA"
      - "ird.canalizaciones_LP_EA"
  distributions:
    - ref: "https://archive.org/download/ird.canalizaciones_LP_EA/ird:canalizaciones_LP_EA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 544757
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Canalizaciones

Canaización en las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:canalizaciones_LP_EA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.canalizaciones_LP_EA`](https://archive.org/details/ird.canalizaciones_LP_EA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.canalizaciones_LP_EA) (`https://archive.org/details/ird.canalizaciones_LP_EA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
