---
type: "Dataset"
title: "Plantas de tratamiento de agua"
description: "Plantas de tratamiento de agua de la empresa EPSAS"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.PLANTAS_P"
    title: "Ítem archivado en Archive.org (geobolivia_ird.PLANTAS_P)"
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
      es: "Plantas de tratamiento de agua"
    alt_label:
      - "ird:PLANTAS_P"
      - "geobolivia_ird.PLANTAS_P"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.PLANTAS_P/ird:PLANTAS_P.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1780
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plantas de tratamiento de agua

Plantas de tratamiento de agua de la empresa EPSAS

## Ficha técnica

- **Capa original:** `ird:PLANTAS_P`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.PLANTAS_P`](https://archive.org/details/geobolivia_ird.PLANTAS_P)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.PLANTAS_P) (`https://archive.org/details/geobolivia_ird.PLANTAS_P`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
