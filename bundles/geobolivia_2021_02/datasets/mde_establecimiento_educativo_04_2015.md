---
type: "Dataset"
title: "Establecimientos Educativos del Estado Plurinacional de Bolivia, 2015"
description: "Localiza los establecimientos educativos (escuelas, colegios y centros educativos) en el territorio nacional. Elaborado por el Ministerio de Educación en base a la georeferenciación de puntos con datos actualizados a abril de 2015, para este trabajo no se llegó a la etapa de validación de datos y p…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mde.establecimiento_educativo_04_2015"
    title: "Ítem archivado en Archive.org (mde.establecimiento_educativo_04_2015)"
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
      es: "Establecimientos Educativos del Estado Plurinacional de Bolivia, 2015"
    alt_label:
      - "mde:establecimiento_educativo_04_2015"
      - "mde.establecimiento_educativo_04_2015"
  distributions:
    - ref: "https://archive.org/download/mde.establecimiento_educativo_04_2015/mde:establecimiento_educativo_04_2015.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11728982
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Establecimientos Educativos del Estado Plurinacional de Bolivia, 2015

Localiza  los establecimientos educativos (escuelas, colegios y centros educativos) en el territorio nacional. Elaborado por el Ministerio de Educación en base a la georeferenciación de puntos con datos actualizados a abril de 2015, para este trabajo no se llegó a la etapa de validación de datos y por tanto ésta información debe ser considerada como referencial.

## Ficha técnica

- **Capa original:** `mde:establecimiento_educativo_04_2015`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mde.establecimiento_educativo_04_2015`](https://archive.org/details/mde.establecimiento_educativo_04_2015)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mde.establecimiento_educativo_04_2015) (`https://archive.org/details/mde.establecimiento_educativo_04_2015`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
