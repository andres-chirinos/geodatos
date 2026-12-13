---
type: "Dataset"
title: "Autorizaciones Transitorias Especiales Bolivia - ABT, 2016"
description: "Localización de las autorizaciones transitorias especiales por la ABT."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/abt.AUTRES2016"
    title: "Ítem archivado en Archive.org (abt.AUTRES2016)"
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
      es: "Autorizaciones Transitorias Especiales Bolivia - ABT, 2016"
    alt_label:
      - "abt:AUTRES2016"
      - "abt.AUTRES2016"
  distributions:
    - ref: "https://archive.org/download/abt.AUTRES2016/abt:AUTRES2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 160374
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Autorizaciones Transitorias Especiales Bolivia - ABT, 2016

Localización de las autorizaciones transitorias especiales por la ABT.

## Ficha técnica

- **Capa original:** `abt:AUTRES2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`abt.AUTRES2016`](https://archive.org/details/abt.AUTRES2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (abt.AUTRES2016) (`https://archive.org/details/abt.AUTRES2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
