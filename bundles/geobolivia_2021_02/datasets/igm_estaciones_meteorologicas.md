---
type: "Dataset"
title: "Estaciones Meteorológicas del Estado Plurinacional de Bolivia, 2016"
description: "Localización de estaciones meteorológicas en el territorio nacional actualizado por el Servicion Nacional de Metereologia e Hidrologia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/igm.ESTACIONES_METEOROLOGICAS"
    title: "Ítem archivado en Archive.org (igm.ESTACIONES_METEOROLOGICAS)"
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
      es: "Estaciones Meteorológicas del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:ESTACIONES_METEOROLOGICAS"
      - "igm.ESTACIONES_METEOROLOGICAS"
  distributions:
    - ref: "https://archive.org/download/igm.ESTACIONES_METEOROLOGICAS/igm:ESTACIONES_METEOROLOGICAS.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 115112
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estaciones Meteorológicas del Estado Plurinacional de Bolivia, 2016

Localización de estaciones meteorológicas en el territorio nacional actualizado por el Servicion Nacional de Metereologia e Hidrologia.

## Ficha técnica

- **Capa original:** `igm:ESTACIONES_METEOROLOGICAS`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`igm.ESTACIONES_METEOROLOGICAS`](https://archive.org/details/igm.ESTACIONES_METEOROLOGICAS)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (igm.ESTACIONES_METEOROLOGICAS) (`https://archive.org/details/igm.ESTACIONES_METEOROLOGICAS`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
