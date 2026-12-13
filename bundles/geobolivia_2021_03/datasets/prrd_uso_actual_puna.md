---
type: "Dataset"
title: "Mapa de Uso Productivo Actual del Territorio del Municipio de Puna, 2012"
description: "Cartografía del uso actual de la tierra en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Uso_actual_Puna"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Uso_actual_Puna)"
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
      es: "Mapa de Uso Productivo Actual del Territorio del Municipio de Puna, 2012"
    alt_label:
      - "prrd:Uso_actual_Puna"
      - "geobolivia_prrd.Uso_actual_Puna"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Uso_actual_Puna/prrd:Uso_actual_Puna.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 196587
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Uso Productivo Actual del Territorio del Municipio de Puna, 2012

Cartografía del uso actual de la tierra en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Uso_actual_Puna`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Uso_actual_Puna`](https://archive.org/details/geobolivia_prrd.Uso_actual_Puna)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Uso_actual_Puna) (`https://archive.org/details/geobolivia_prrd.Uso_actual_Puna`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
