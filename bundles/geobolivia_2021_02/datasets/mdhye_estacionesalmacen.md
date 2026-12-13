---
type: "Dataset"
title: "Estaciones Almacen"
description: "Mapa de Estacion de almacen"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdhye.EstacionesAlmacen"
    title: "Ítem archivado en Archive.org (mdhye.EstacionesAlmacen)"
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
      es: "Estaciones Almacen"
    alt_label:
      - "mdhye:EstacionesAlmacen"
      - "mdhye.EstacionesAlmacen"
  distributions:
    - ref: "https://archive.org/download/mdhye.EstacionesAlmacen/mdhye:EstacionesAlmacen.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1711
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estaciones Almacen

Mapa de Estacion de almacen

## Ficha técnica

- **Capa original:** `mdhye:EstacionesAlmacen`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdhye.EstacionesAlmacen`](https://archive.org/details/mdhye.EstacionesAlmacen)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdhye.EstacionesAlmacen) (`https://archive.org/details/mdhye.EstacionesAlmacen`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
