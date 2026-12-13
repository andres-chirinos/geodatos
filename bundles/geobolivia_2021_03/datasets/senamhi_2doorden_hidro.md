---
type: "Dataset"
title: "Estaciones hidrológicas 2do orden 2014"
description: "Localización de estaciones hidrológicas de 2do orden - SENAMHI"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/senamhi.2doOrden_hidro"
    title: "Ítem archivado en Archive.org (senamhi.2doOrden_hidro)"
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
      es: "Estaciones hidrológicas 2do orden 2014"
    alt_label:
      - "senamhi:2doOrden_hidro"
      - "senamhi.2doOrden_hidro"
  distributions:
    - ref: "https://archive.org/download/senamhi.2doOrden_hidro/senamhi:2doOrden_hidro.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5219
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estaciones hidrológicas 2do orden 2014

Localización de estaciones hidrológicas de 2do orden - SENAMHI

## Ficha técnica

- **Capa original:** `senamhi:2doOrden_hidro`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`senamhi.2doOrden_hidro`](https://archive.org/details/senamhi.2doOrden_hidro)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (senamhi.2doOrden_hidro) (`https://archive.org/details/senamhi.2doOrden_hidro`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
