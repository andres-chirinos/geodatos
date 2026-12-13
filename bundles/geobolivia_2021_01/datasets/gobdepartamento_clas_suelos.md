---
type: "Dataset"
title: "Chuquisaca - Clasificación de suelos"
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
    resource: "https://archive.org/details/GobDepartamento.clas_suelos"
    title: "Ítem archivado en Archive.org (GobDepartamento.clas_suelos)"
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
      es: "Chuquisaca - Clasificación de suelos"
    alt_label:
      - "GobDepartamento:clas_suelos"
      - "GobDepartamento.clas_suelos"
  distributions:
    - ref: "https://archive.org/download/GobDepartamento.clas_suelos/GobDepartamento:clas_suelos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1145661
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Chuquisaca - Clasificación de suelos

Mapa de Clasificación de Suelos (PLUS)

## Ficha técnica

- **Capa original:** `GobDepartamento:clas_suelos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobDepartamento.clas_suelos`](https://archive.org/details/GobDepartamento.clas_suelos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobDepartamento.clas_suelos) (`https://archive.org/details/GobDepartamento.clas_suelos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
