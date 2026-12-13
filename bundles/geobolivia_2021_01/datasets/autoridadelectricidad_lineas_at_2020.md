---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia, 2020"
description: "representa la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia a escala 1:4.500.000, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV actualizados a marzo del año 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.lineas_AT_2020"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.lineas_AT_2020)"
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
      es: "Red eléctrica de alta tensión en Bolivia, 2020"
    alt_label:
      - "autoridadelectricidad:lineas_AT_2020"
      - "geobolivia_autoridadelectricidad.lineas_AT_2020"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.lineas_AT_2020/autoridadelectricidad:lineas_AT_2020.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 670996
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red eléctrica de alta tensión en Bolivia, 2020

representa la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia a escala 1:4.500.000, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV actualizados a marzo del año 2020.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:lineas_AT_2020`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.lineas_AT_2020`](https://archive.org/details/geobolivia_autoridadelectricidad.lineas_AT_2020)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.lineas_AT_2020) (`https://archive.org/details/geobolivia_autoridadelectricidad.lineas_AT_2020`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
