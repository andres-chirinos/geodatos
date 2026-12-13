---
type: "Dataset"
title: "Mapa Solar de Bolivia (KWh/m2/dia)"
description: "Mapa de radiación solar diaria media anual, elaborado en el proyecto de Energía Solar de la Universidad Mayor de San Simón de Cochabamba difundido a través del Proyecto El Sol que ejecuta ENERGETICA y la windkraft Simonsfeld AG - 2010"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdhye.SOLAR"
    title: "Ítem archivado en Archive.org (geobolivia_mdhye.SOLAR)"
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
      es: "Mapa Solar de Bolivia (KWh/m2/dia)"
    alt_label:
      - "mdhye:SOLAR"
      - "geobolivia_mdhye.SOLAR"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdhye.SOLAR/mdhye:SOLAR.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1667178
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Solar de Bolivia (KWh/m2/dia)

Mapa de radiación solar diaria media anual, elaborado en el proyecto de Energía Solar de la Universidad Mayor de San Simón de Cochabamba difundido a través del Proyecto El Sol que ejecuta ENERGETICA y la windkraft Simonsfeld AG - 2010

## Ficha técnica

- **Capa original:** `mdhye:SOLAR`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdhye.SOLAR`](https://archive.org/details/geobolivia_mdhye.SOLAR)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdhye.SOLAR) (`https://archive.org/details/geobolivia_mdhye.SOLAR`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
