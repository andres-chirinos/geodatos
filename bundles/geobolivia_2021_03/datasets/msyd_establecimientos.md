---
type: "Dataset"
title: "Establecimientos de Salud 2012"
description: "Localización de tipos de establecimientos de salud a nivel nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/msyd.Establecimientos"
    title: "Ítem archivado en Archive.org (msyd.Establecimientos)"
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
      es: "Establecimientos de Salud 2012"
    alt_label:
      - "msyd:Establecimientos"
      - "msyd.Establecimientos"
  distributions:
    - ref: "https://archive.org/download/msyd.Establecimientos/msyd:Establecimientos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1234511
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Establecimientos de Salud 2012

Localización de tipos de establecimientos de salud a nivel nacional.

## Ficha técnica

- **Capa original:** `msyd:Establecimientos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`msyd.Establecimientos`](https://archive.org/details/msyd.Establecimientos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (msyd.Establecimientos) (`https://archive.org/details/msyd.Establecimientos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
