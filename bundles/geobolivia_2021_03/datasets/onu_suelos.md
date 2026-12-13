---
type: "Dataset"
title: "Suelos FAO -2003"
description: "Mapa de suelos - FAO 2003"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_onu.suelos"
    title: "Ítem archivado en Archive.org (geobolivia_onu.suelos)"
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
      es: "Suelos FAO -2003"
    alt_label:
      - "onu:suelos"
      - "geobolivia_onu.suelos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_onu.suelos/onu:suelos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1128064
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Suelos FAO -2003

Mapa de suelos - FAO 2003

## Ficha técnica

- **Capa original:** `onu:suelos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_onu.suelos`](https://archive.org/details/geobolivia_onu.suelos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_onu.suelos) (`https://archive.org/details/geobolivia_onu.suelos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
