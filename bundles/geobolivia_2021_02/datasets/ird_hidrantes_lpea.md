---
type: "Dataset"
title: "Hidrantes en las ciudades de La Paz y El Alto"
description: "Distribución de los hidritantes dentro de la mancha urbana conformada por las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.Hidrantes_LPEA"
    title: "Ítem archivado en Archive.org (ird.Hidrantes_LPEA)"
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
      es: "Hidrantes en las ciudades de La Paz y El Alto"
    alt_label:
      - "ird:Hidrantes_LPEA"
      - "ird.Hidrantes_LPEA"
  distributions:
    - ref: "https://archive.org/download/ird.Hidrantes_LPEA/ird:Hidrantes_LPEA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35524
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Hidrantes en las ciudades de La Paz y El Alto

Distribución de los hidritantes dentro de la mancha urbana conformada por las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:Hidrantes_LPEA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.Hidrantes_LPEA`](https://archive.org/details/ird.Hidrantes_LPEA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.Hidrantes_LPEA) (`https://archive.org/details/ird.Hidrantes_LPEA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
