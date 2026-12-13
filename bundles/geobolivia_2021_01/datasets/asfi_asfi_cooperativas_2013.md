---
type: "Dataset"
title: "Cooperativas2013"
description: "Localización de entidades financieras cooperativas - ASFI"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/asfi.asfi_cooperativas_2013"
    title: "Ítem archivado en Archive.org (asfi.asfi_cooperativas_2013)"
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
      es: "Cooperativas2013"
    alt_label:
      - "asfi:asfi_cooperativas_2013"
      - "asfi.asfi_cooperativas_2013"
  distributions:
    - ref: "https://archive.org/download/asfi.asfi_cooperativas_2013/asfi:asfi_cooperativas_2013.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116452
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cooperativas2013

Localización de entidades financieras cooperativas - ASFI

## Ficha técnica

- **Capa original:** `asfi:asfi_cooperativas_2013`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`asfi.asfi_cooperativas_2013`](https://archive.org/details/asfi.asfi_cooperativas_2013)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (asfi.asfi_cooperativas_2013) (`https://archive.org/details/asfi.asfi_cooperativas_2013`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
