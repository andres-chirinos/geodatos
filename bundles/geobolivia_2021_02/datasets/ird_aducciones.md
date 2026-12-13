---
type: "Dataset"
title: "Aduccion de agua"
description: "Aduccion de agua en la ciudad de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.ADUCCIONES"
    title: "Ítem archivado en Archive.org (ird.ADUCCIONES)"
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
      es: "Aduccion de agua"
    alt_label:
      - "ird:ADUCCIONES"
      - "ird.ADUCCIONES"
  distributions:
    - ref: "https://archive.org/download/ird.ADUCCIONES/ird:ADUCCIONES.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26901
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Aduccion de agua

Aduccion de agua en la ciudad de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:ADUCCIONES`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.ADUCCIONES`](https://archive.org/details/ird.ADUCCIONES)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.ADUCCIONES) (`https://archive.org/details/ird.ADUCCIONES`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
