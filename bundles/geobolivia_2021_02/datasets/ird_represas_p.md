---
type: "Dataset"
title: "Represas - EPSAS"
description: "Localización de las represas de agua de la empresa de EPSAS"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.REPRESAS_P"
    title: "Ítem archivado en Archive.org (geobolivia_ird.REPRESAS_P)"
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
      es: "Represas - EPSAS"
    alt_label:
      - "ird:REPRESAS_P"
      - "geobolivia_ird.REPRESAS_P"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.REPRESAS_P/ird:REPRESAS_P.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3092
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Represas - EPSAS

Localización de las represas de agua de la empresa de EPSAS

## Ficha técnica

- **Capa original:** `ird:REPRESAS_P`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.REPRESAS_P`](https://archive.org/details/geobolivia_ird.REPRESAS_P)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.REPRESAS_P) (`https://archive.org/details/geobolivia_ird.REPRESAS_P`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
