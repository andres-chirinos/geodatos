---
type: "Dataset"
title: "Areas Protegidas Nacionales 2014"
description: "Áreas protegidas a nivel nacional, declaradas bajo protección del Estado por norma. (actualizada a mayo 2014)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/sernap.ap_nacional_wgs84_2014"
    title: "Ítem archivado en Archive.org (sernap.ap_nacional_wgs84_2014)"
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
      es: "Areas Protegidas Nacionales 2014"
    alt_label:
      - "sernap:ap_nacional_wgs84_2014"
      - "sernap.ap_nacional_wgs84_2014"
  distributions:
    - ref: "https://archive.org/download/sernap.ap_nacional_wgs84_2014/sernap:ap_nacional_wgs84_2014.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1150492
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas Protegidas Nacionales 2014

Áreas protegidas a nivel nacional, declaradas bajo protección del Estado por norma. (actualizada a mayo 2014)

## Ficha técnica

- **Capa original:** `sernap:ap_nacional_wgs84_2014`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`sernap.ap_nacional_wgs84_2014`](https://archive.org/details/sernap.ap_nacional_wgs84_2014)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (sernap.ap_nacional_wgs84_2014) (`https://archive.org/details/sernap.ap_nacional_wgs84_2014`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
