---
type: "Dataset"
title: "Cobertura Municipal de Energía Eléctrica Censo 2001, Bolivia"
description: "Muestra la Cobertura del Servicio de Energía Eléctrica de Bolivia a nivel Municipal en porcentajes, elaborado a partir de los datos oficiales del Censo Nacional de Población y Vivienda 2001, publicados por el Instituto Nacional de Estadística INE."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdenerg.INE_2001_Cobertura"
    title: "Ítem archivado en Archive.org (mdenerg.INE_2001_Cobertura)"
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
      es: "Cobertura Municipal de Energía Eléctrica Censo 2001, Bolivia"
    alt_label:
      - "mdenerg:INE_2001_Cobertura"
      - "mdenerg.INE_2001_Cobertura"
  distributions:
    - ref: "https://archive.org/download/mdenerg.INE_2001_Cobertura/mdenerg:INE_2001_Cobertura.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23113005
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cobertura Municipal de Energía Eléctrica Censo 2001, Bolivia

Muestra la Cobertura del Servicio de Energía Eléctrica de Bolivia a nivel Municipal en porcentajes, elaborado a partir de los datos oficiales del Censo Nacional de Población y Vivienda 2001, publicados por el Instituto Nacional de Estadística INE.

## Ficha técnica

- **Capa original:** `mdenerg:INE_2001_Cobertura`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdenerg.INE_2001_Cobertura`](https://archive.org/details/mdenerg.INE_2001_Cobertura)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdenerg.INE_2001_Cobertura) (`https://archive.org/details/mdenerg.INE_2001_Cobertura`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
