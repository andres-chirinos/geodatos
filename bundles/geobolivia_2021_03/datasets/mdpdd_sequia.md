---
type: "Dataset"
title: "Areas con Amenaza de Sequia"
description: "Unidad de Ordenamiento Territorial - Mapa de Riesgo y Vulnerabilidad 2002"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdpdd.sequia"
    title: "Ítem archivado en Archive.org (mdpdd.sequia)"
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
      es: "Areas con Amenaza de Sequia"
    alt_label:
      - "mdpdd:sequia"
      - "mdpdd.sequia"
  distributions:
    - ref: "https://archive.org/download/mdpdd.sequia/mdpdd:sequia.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1227461
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas con Amenaza de Sequia

Unidad de Ordenamiento Territorial - Mapa de Riesgo y Vulnerabilidad 2002

## Ficha técnica

- **Capa original:** `mdpdd:sequia`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdpdd.sequia`](https://archive.org/details/mdpdd.sequia)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdpdd.sequia) (`https://archive.org/details/mdpdd.sequia`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
