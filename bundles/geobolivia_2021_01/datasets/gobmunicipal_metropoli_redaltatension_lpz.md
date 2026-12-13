---
type: "Dataset"
title: "Red de Alta Tensión de la Región Metropolitana de La Paz, Bolivia 2017"
description: "Localiza la red de alta tensión suministradora de energía en la Región Metropolitana del Departamento de La Paz, información obtenida del Atlas de la Región Metropolitana presentado en agosto del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.metropoli_redaltatension_lpz"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.metropoli_redaltatension_lpz)"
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
      es: "Red de Alta Tensión de la Región Metropolitana de La Paz, Bolivia 2017"
    alt_label:
      - "GobMunicipal:metropoli_redaltatension_lpz"
      - "geobolivia_GobMunicipal.metropoli_redaltatension_lpz"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.metropoli_redaltatension_lpz/GobMunicipal:metropoli_redaltatension_lpz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 122750
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red de Alta Tensión de la Región Metropolitana de La Paz, Bolivia 2017

Localiza la red de alta tensión suministradora de energía en la Región Metropolitana del Departamento de La Paz, información obtenida del Atlas de la Región Metropolitana presentado en agosto del 2017.

## Ficha técnica

- **Capa original:** `GobMunicipal:metropoli_redaltatension_lpz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.metropoli_redaltatension_lpz`](https://archive.org/details/geobolivia_GobMunicipal.metropoli_redaltatension_lpz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.metropoli_redaltatension_lpz) (`https://archive.org/details/geobolivia_GobMunicipal.metropoli_redaltatension_lpz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
