---
type: "Dataset"
title: "Lineas de transmision de Energia"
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
    resource: "https://archive.org/details/geobolivia_mdpdd.LineasDeTransmision"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.LineasDeTransmision)"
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
      es: "Lineas de transmision de Energia"
    alt_label:
      - "mdpdd:LineasDeTransmision"
      - "geobolivia_mdpdd.LineasDeTransmision"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.LineasDeTransmision/mdpdd:LineasDeTransmision.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14676
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Lineas de transmision de Energia

Unidad de Ordenamiento Territorial - Mapa de Estructura Sociodemografica y Funcional del Territorio 2002

## Ficha técnica

- **Capa original:** `mdpdd:LineasDeTransmision`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.LineasDeTransmision`](https://archive.org/details/geobolivia_mdpdd.LineasDeTransmision)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.LineasDeTransmision) (`https://archive.org/details/geobolivia_mdpdd.LineasDeTransmision`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
