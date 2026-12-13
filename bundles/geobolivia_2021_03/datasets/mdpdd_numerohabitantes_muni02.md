---
type: "Dataset"
title: "Municipios - Segun Numero de Habitantes"
description: "Unidad de Ordenamiento Territorial - Mapa de Estructura Sociodemografica y Funcional del Territorio 2002"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.NumeroHabitantes_muni02"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.NumeroHabitantes_muni02)"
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
      es: "Municipios - Segun Numero de Habitantes"
    alt_label:
      - "mdpdd:NumeroHabitantes_muni02"
      - "geobolivia_mdpdd.NumeroHabitantes_muni02"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.NumeroHabitantes_muni02/mdpdd:NumeroHabitantes_muni02.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3190592
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios - Segun Numero de Habitantes

Unidad de Ordenamiento Territorial - Mapa de Estructura Sociodemografica y Funcional del Territorio 2002

## Ficha técnica

- **Capa original:** `mdpdd:NumeroHabitantes_muni02`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.NumeroHabitantes_muni02`](https://archive.org/details/geobolivia_mdpdd.NumeroHabitantes_muni02)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.NumeroHabitantes_muni02) (`https://archive.org/details/geobolivia_mdpdd.NumeroHabitantes_muni02`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
