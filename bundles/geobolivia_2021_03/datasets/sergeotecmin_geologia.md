---
type: "Dataset"
title: "Geologia"
description: "Mapa geológico de Bolivia 2000"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/sergeotecmin.Geologia"
    title: "Ítem archivado en Archive.org (sergeotecmin.Geologia)"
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
      es: "Geologia"
    alt_label:
      - "sergeotecmin:Geologia"
      - "sergeotecmin.Geologia"
  distributions:
    - ref: "https://archive.org/download/sergeotecmin.Geologia/sergeotecmin:Geologia.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11542053
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Geologia

Mapa geológico de Bolivia 2000

## Ficha técnica

- **Capa original:** `sergeotecmin:Geologia`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`sergeotecmin.Geologia`](https://archive.org/details/sergeotecmin.Geologia)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (sergeotecmin.Geologia) (`https://archive.org/details/sergeotecmin.Geologia`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
