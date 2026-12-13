---
type: "Dataset"
title: "Rios La Paz -El Alto"
description: "Ríos principales de las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.Rios_La_Paz_El_Alto"
    title: "Ítem archivado en Archive.org (geobolivia_ird.Rios_La_Paz_El_Alto)"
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
      es: "Rios La Paz -El Alto"
    alt_label:
      - "ird:Rios_La_Paz_El_Alto"
      - "geobolivia_ird.Rios_La_Paz_El_Alto"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.Rios_La_Paz_El_Alto/ird:Rios_La_Paz_El_Alto.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 221356
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Rios La Paz -El Alto

Ríos principales de las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:Rios_La_Paz_El_Alto`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.Rios_La_Paz_El_Alto`](https://archive.org/details/geobolivia_ird.Rios_La_Paz_El_Alto)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.Rios_La_Paz_El_Alto) (`https://archive.org/details/geobolivia_ird.Rios_La_Paz_El_Alto`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
