---
type: "Dataset"
title: "Ductos del Estado Plurinacional de Bolivia, 2016"
description: "Localización de los ductos en el territorio nacional, que son tuberías utilizadas para conducción de sólidos, gases o líquidos. Elaborado por Yacimientos Petroliferos Fiscales Bolivianos."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/igm.DUCTOS"
    title: "Ítem archivado en Archive.org (igm.DUCTOS)"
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
      es: "Ductos del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:DUCTOS"
      - "igm.DUCTOS"
  distributions:
    - ref: "https://archive.org/download/igm.DUCTOS/igm:DUCTOS.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6054319
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Ductos del Estado Plurinacional de Bolivia, 2016

Localización de los ductos en el territorio nacional, que son tuberías utilizadas para conducción de sólidos, gases o líquidos. Elaborado por Yacimientos Petroliferos Fiscales Bolivianos.

## Ficha técnica

- **Capa original:** `igm:DUCTOS`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`igm.DUCTOS`](https://archive.org/details/igm.DUCTOS)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (igm.DUCTOS) (`https://archive.org/details/igm.DUCTOS`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
