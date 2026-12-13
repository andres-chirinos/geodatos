---
type: "Dataset"
title: "Contenedores de basura"
description: "Contenedores de basura de las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.contenedores_LPEA"
    title: "Ítem archivado en Archive.org (ird.contenedores_LPEA)"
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
      es: "Contenedores de basura"
    alt_label:
      - "ird:contenedores_LPEA"
      - "ird.contenedores_LPEA"
  distributions:
    - ref: "https://archive.org/download/ird.contenedores_LPEA/ird:contenedores_LPEA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59844
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Contenedores de basura

Contenedores de basura de las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:contenedores_LPEA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.contenedores_LPEA`](https://archive.org/details/ird.contenedores_LPEA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.contenedores_LPEA) (`https://archive.org/details/ird.contenedores_LPEA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
