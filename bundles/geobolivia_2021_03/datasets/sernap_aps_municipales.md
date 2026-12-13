---
type: "Dataset"
title: "Areas Protegidas Municipales 2002"
description: "Áreas protegidas a nivel municipal, declaradas bajo protección mediante Ordenanza Municipal. (actualizado a 2002)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/sernap.APs_municipales"
    title: "Ítem archivado en Archive.org (sernap.APs_municipales)"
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
      es: "Areas Protegidas Municipales 2002"
    alt_label:
      - "sernap:APs_municipales"
      - "sernap.APs_municipales"
  distributions:
    - ref: "https://archive.org/download/sernap.APs_municipales/sernap:APs_municipales.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 241253
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas Protegidas Municipales 2002

Áreas protegidas a nivel municipal, declaradas bajo protección mediante Ordenanza Municipal. (actualizado a 2002)

## Ficha técnica

- **Capa original:** `sernap:APs_municipales`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`sernap.APs_municipales`](https://archive.org/details/sernap.APs_municipales)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (sernap.APs_municipales) (`https://archive.org/details/sernap.APs_municipales`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
