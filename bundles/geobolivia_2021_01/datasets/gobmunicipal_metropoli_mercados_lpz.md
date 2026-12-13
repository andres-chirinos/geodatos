---
type: "Dataset"
title: "Mercados de Abasto de la Región Metropolitana de La Paz, Bolivia 2017"
description: "Localiza los 131 mercados de abasto en la región metropolitana del Departamento de La Paz."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.metropoli_mercados_lpz"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.metropoli_mercados_lpz)"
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
      es: "Mercados de Abasto de la Región Metropolitana de La Paz, Bolivia 2017"
    alt_label:
      - "GobMunicipal:metropoli_mercados_lpz"
      - "geobolivia_GobMunicipal.metropoli_mercados_lpz"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.metropoli_mercados_lpz/GobMunicipal:metropoli_mercados_lpz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41578
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mercados de Abasto de la Región Metropolitana de La Paz, Bolivia 2017

Localiza los 131 mercados de abasto en la región metropolitana del Departamento de La Paz.

## Ficha técnica

- **Capa original:** `GobMunicipal:metropoli_mercados_lpz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.metropoli_mercados_lpz`](https://archive.org/details/geobolivia_GobMunicipal.metropoli_mercados_lpz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.metropoli_mercados_lpz) (`https://archive.org/details/geobolivia_GobMunicipal.metropoli_mercados_lpz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
