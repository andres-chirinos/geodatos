---
type: "Dataset"
title: "Estaciones meteorológicas 1er orden 2014"
description: "Localización de estaciones meteorológicas - SENAMHI"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/senamhi.1erOrden_met"
    title: "Ítem archivado en Archive.org (senamhi.1erOrden_met)"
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
      es: "Estaciones meteorológicas 1er orden 2014"
    alt_label:
      - "senamhi:1erOrden_met"
      - "senamhi.1erOrden_met"
  distributions:
    - ref: "https://archive.org/download/senamhi.1erOrden_met/senamhi:1erOrden_met.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21013
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estaciones meteorológicas 1er orden 2014

Localización de estaciones meteorológicas - SENAMHI

## Ficha técnica

- **Capa original:** `senamhi:1erOrden_met`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`senamhi.1erOrden_met`](https://archive.org/details/senamhi.1erOrden_met)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (senamhi.1erOrden_met) (`https://archive.org/details/senamhi.1erOrden_met`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
