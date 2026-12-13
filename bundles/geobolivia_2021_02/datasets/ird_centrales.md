---
type: "Dataset"
title: "Centrales eléctricas"
description: "Centrales eléctricas de las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.Centrales"
    title: "Ítem archivado en Archive.org (ird.Centrales)"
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
      es: "Centrales eléctricas"
    alt_label:
      - "ird:Centrales"
      - "ird.Centrales"
  distributions:
    - ref: "https://archive.org/download/ird.Centrales/ird:Centrales.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7753
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Centrales eléctricas

Centrales eléctricas de las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:Centrales`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.Centrales`](https://archive.org/details/ird.Centrales)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.Centrales) (`https://archive.org/details/ird.Centrales`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
