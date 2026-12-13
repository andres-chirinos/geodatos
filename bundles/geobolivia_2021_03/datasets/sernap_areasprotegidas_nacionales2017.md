---
type: "Dataset"
title: "Areas Protegidas Nacionales 2017"
description: "Áreas protegidas a nivel nacional, declaradas bajo protección del Estado por norma. (actualizada a marzo 2017) por el Servicio Nacional de Areas Protegidas (SERNAP)."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/sernap.areasprotegidas_nacionales2017"
    title: "Ítem archivado en Archive.org (sernap.areasprotegidas_nacionales2017)"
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
      es: "Areas Protegidas Nacionales 2017"
    alt_label:
      - "sernap:areasprotegidas_nacionales2017"
      - "sernap.areasprotegidas_nacionales2017"
  distributions:
    - ref: "https://archive.org/download/sernap.areasprotegidas_nacionales2017/sernap:areasprotegidas_nacionales2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1147750
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas Protegidas Nacionales 2017

Áreas protegidas a nivel nacional, declaradas bajo protección del Estado por norma. (actualizada a marzo 2017) por el Servicio Nacional de Areas Protegidas (SERNAP).

## Ficha técnica

- **Capa original:** `sernap:areasprotegidas_nacionales2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`sernap.areasprotegidas_nacionales2017`](https://archive.org/details/sernap.areasprotegidas_nacionales2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (sernap.areasprotegidas_nacionales2017) (`https://archive.org/details/sernap.areasprotegidas_nacionales2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
