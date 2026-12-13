---
type: "Dataset"
title: "Red vial Principal"
description: "Red vial principal de las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.Red_Vial_Total_Ajustada"
    title: "Ítem archivado en Archive.org (geobolivia_ird.Red_Vial_Total_Ajustada)"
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
      es: "Red vial Principal"
    alt_label:
      - "ird:Red_Vial_Total_Ajustada"
      - "geobolivia_ird.Red_Vial_Total_Ajustada"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.Red_Vial_Total_Ajustada/ird:Red_Vial_Total_Ajustada.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 125106
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red vial Principal

Red vial principal de las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:Red_Vial_Total_Ajustada`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.Red_Vial_Total_Ajustada`](https://archive.org/details/geobolivia_ird.Red_Vial_Total_Ajustada)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.Red_Vial_Total_Ajustada) (`https://archive.org/details/geobolivia_ird.Red_Vial_Total_Ajustada`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
