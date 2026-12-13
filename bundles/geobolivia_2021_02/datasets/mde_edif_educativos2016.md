---
type: "Dataset"
title: "Mapa de Establecimientos Educativos del Estado Plurinacional de Bolivia, 2016"
description: "Este mapa muestra la ubicación de establecimientos educativos (escuelas, colegios y centros educativos) en el territorio nacional. Elaborado por el Ministerio de Educación en base a la georeferenciación de puntos con datos actualizados a abril de 2016, ésta información debe ser considerada como ref…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mde.edif_educativos2016"
    title: "Ítem archivado en Archive.org (geobolivia_mde.edif_educativos2016)"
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
      es: "Mapa de Establecimientos Educativos del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "mde:edif_educativos2016"
      - "geobolivia_mde.edif_educativos2016"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mde.edif_educativos2016/mde:edif_educativos2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9046787
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Establecimientos Educativos del Estado Plurinacional de Bolivia, 2016

Este mapa muestra la ubicación de establecimientos educativos (escuelas, colegios y centros educativos) en el territorio nacional. Elaborado por el Ministerio de Educación en base a la georeferenciación de puntos con datos actualizados a abril de 2016, ésta información debe ser considerada como referencial.

## Ficha técnica

- **Capa original:** `mde:edif_educativos2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mde.edif_educativos2016`](https://archive.org/details/geobolivia_mde.edif_educativos2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mde.edif_educativos2016) (`https://archive.org/details/geobolivia_mde.edif_educativos2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
