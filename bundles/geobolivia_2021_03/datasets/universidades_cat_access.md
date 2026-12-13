---
type: "Dataset"
title: "Categoria de accesibilidad de comunidades a centros poblados"
description: "Identificación de niveles de acceso de las comunidades a centros poblados, según el modelo de accesibilidad 2013"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/universidades.cat_access"
    title: "Ítem archivado en Archive.org (universidades.cat_access)"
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
      es: "Categoria de accesibilidad de comunidades a centros poblados"
    alt_label:
      - "universidades:cat_access"
      - "universidades.cat_access"
  distributions:
    - ref: "https://archive.org/download/universidades.cat_access/universidades:cat_access.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29600556
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Categoria de accesibilidad de comunidades a centros poblados

Identificación de niveles de acceso de las comunidades a centros poblados, según el modelo de accesibilidad 2013

## Ficha técnica

- **Capa original:** `universidades:cat_access`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`universidades.cat_access`](https://archive.org/details/universidades.cat_access)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (universidades.cat_access) (`https://archive.org/details/universidades.cat_access`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
