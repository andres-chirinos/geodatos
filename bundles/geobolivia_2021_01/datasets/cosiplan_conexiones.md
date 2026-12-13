---
type: "Dataset"
title: "Mapa de Conexiones Fisicas Binacionales Suramerica, 2015"
description: "Localiza las conexiones fisicas Binacionales de Suramerica."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.conexiones"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.conexiones)"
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
      es: "Mapa de Conexiones Fisicas Binacionales Suramerica, 2015"
    alt_label:
      - "cosiplan:conexiones"
      - "geobolivia_cosiplan.conexiones"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.conexiones/cosiplan:conexiones.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14436
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Conexiones Fisicas Binacionales Suramerica, 2015

Localiza las conexiones fisicas Binacionales de Suramerica.

## Ficha técnica

- **Capa original:** `cosiplan:conexiones`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.conexiones`](https://archive.org/details/geobolivia_cosiplan.conexiones)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.conexiones) (`https://archive.org/details/geobolivia_cosiplan.conexiones`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
