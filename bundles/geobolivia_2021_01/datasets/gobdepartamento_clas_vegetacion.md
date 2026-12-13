---
type: "Dataset"
title: "Chuquisaca - Clasificación de vegetación"
description: "Mapa de Clasificación de Suelos (PLUS)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobDepartamento.clas_vegetacion"
    title: "Ítem archivado en Archive.org (GobDepartamento.clas_vegetacion)"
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
      es: "Chuquisaca - Clasificación de vegetación"
    alt_label:
      - "GobDepartamento:clas_vegetacion"
      - "GobDepartamento.clas_vegetacion"
  distributions:
    - ref: "https://archive.org/download/GobDepartamento.clas_vegetacion/GobDepartamento:clas_vegetacion.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2774534
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Chuquisaca - Clasificación de vegetación

Mapa de Clasificación de Suelos (PLUS)

## Ficha técnica

- **Capa original:** `GobDepartamento:clas_vegetacion`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobDepartamento.clas_vegetacion`](https://archive.org/details/GobDepartamento.clas_vegetacion)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobDepartamento.clas_vegetacion) (`https://archive.org/details/GobDepartamento.clas_vegetacion`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
