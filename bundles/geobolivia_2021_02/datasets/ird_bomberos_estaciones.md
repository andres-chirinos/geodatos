---
type: "Dataset"
title: "Localizacion de estación de bomberos"
description: "Localizacion de estación de bomberos"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.Bomberos_estaciones"
    title: "Ítem archivado en Archive.org (geobolivia_ird.Bomberos_estaciones)"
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
      es: "Localizacion de estación de bomberos"
    alt_label:
      - "ird:Bomberos_estaciones"
      - "geobolivia_ird.Bomberos_estaciones"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.Bomberos_estaciones/ird:Bomberos_estaciones.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2989
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localizacion de estación de bomberos

Localizacion de estación de bomberos

## Ficha técnica

- **Capa original:** `ird:Bomberos_estaciones`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.Bomberos_estaciones`](https://archive.org/details/geobolivia_ird.Bomberos_estaciones)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.Bomberos_estaciones) (`https://archive.org/details/geobolivia_ird.Bomberos_estaciones`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
