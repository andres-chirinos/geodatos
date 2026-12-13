---
type: "Dataset"
title: "Mapa grandes regiones"
description: "Mapa grandes regiones, Unidad de Contingencia Rural"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.Grandes_regiones"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.Grandes_regiones)"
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
      es: "Mapa grandes regiones"
    alt_label:
      - "mddryt:Grandes_regiones"
      - "geobolivia_mddryt.Grandes_regiones"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.Grandes_regiones/mddryt:Grandes_regiones.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 892771
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa grandes regiones

Mapa grandes regiones, Unidad de Contingencia Rural

## Ficha técnica

- **Capa original:** `mddryt:Grandes_regiones`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.Grandes_regiones`](https://archive.org/details/geobolivia_mddryt.Grandes_regiones)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.Grandes_regiones) (`https://archive.org/details/geobolivia_mddryt.Grandes_regiones`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
