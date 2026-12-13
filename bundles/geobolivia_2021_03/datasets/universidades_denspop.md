---
type: "Dataset"
title: "Densidad de población por comunidad, 2001"
description: "Densidad de población en personas por km2, a partir de los datos del Censo Nacional de Población y Vivienda 2001)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/universidades.denspop"
    title: "Ítem archivado en Archive.org (universidades.denspop)"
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
      es: "Densidad de población por comunidad, 2001"
    alt_label:
      - "universidades:denspop"
      - "universidades.denspop"
  distributions:
    - ref: "https://archive.org/download/universidades.denspop/universidades:denspop.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29192755
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Densidad de población por comunidad, 2001

Densidad de población en personas por km2, a partir de los datos del Censo Nacional de Población y Vivienda 2001)

## Ficha técnica

- **Capa original:** `universidades:denspop`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`universidades.denspop`](https://archive.org/details/universidades.denspop)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (universidades.denspop) (`https://archive.org/details/universidades.denspop`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
