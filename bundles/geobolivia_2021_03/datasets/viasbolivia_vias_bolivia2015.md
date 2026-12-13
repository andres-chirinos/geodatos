---
type: "Dataset"
title: "Retenes de Peaje y Pesaje en Bolivia, 2015"
description: "Localiza los retenes de Peaje y Pesaje existentes actualmente en Bolivia (año 2015) asi como las condiciones en las que se encuentra."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ViasBolivia.Vias_Bolivia2015"
    title: "Ítem archivado en Archive.org (geobolivia_ViasBolivia.Vias_Bolivia2015)"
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
      es: "Retenes de Peaje y Pesaje en Bolivia, 2015"
    alt_label:
      - "ViasBolivia:Vias_Bolivia2015"
      - "geobolivia_ViasBolivia.Vias_Bolivia2015"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ViasBolivia.Vias_Bolivia2015/ViasBolivia:Vias_Bolivia2015.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35160
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Retenes de Peaje y Pesaje en Bolivia, 2015

Localiza los retenes de Peaje y Pesaje existentes actualmente en Bolivia (año 2015) asi como las condiciones en las que se encuentra.

## Ficha técnica

- **Capa original:** `ViasBolivia:Vias_Bolivia2015`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ViasBolivia.Vias_Bolivia2015`](https://archive.org/details/geobolivia_ViasBolivia.Vias_Bolivia2015)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ViasBolivia.Vias_Bolivia2015) (`https://archive.org/details/geobolivia_ViasBolivia.Vias_Bolivia2015`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
