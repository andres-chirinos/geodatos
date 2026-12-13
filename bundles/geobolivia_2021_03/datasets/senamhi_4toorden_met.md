---
type: "Dataset"
title: "Estaciones meteorológicas 4to orden 2014"
description: "Localización de estaciones meteorológicas de 4to orden - SENAMHI"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/senamhi.4toOrden_met"
    title: "Ítem archivado en Archive.org (senamhi.4toOrden_met)"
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
      es: "Estaciones meteorológicas 4to orden 2014"
    alt_label:
      - "senamhi:4toOrden_met"
      - "senamhi.4toOrden_met"
  distributions:
    - ref: "https://archive.org/download/senamhi.4toOrden_met/senamhi:4toOrden_met.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43005
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estaciones meteorológicas 4to orden 2014

Localización de estaciones meteorológicas de 4to orden - SENAMHI

## Ficha técnica

- **Capa original:** `senamhi:4toOrden_met`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`senamhi.4toOrden_met`](https://archive.org/details/senamhi.4toOrden_met)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (senamhi.4toOrden_met) (`https://archive.org/details/senamhi.4toOrden_met`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
