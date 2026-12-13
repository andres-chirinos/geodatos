---
type: "Dataset"
title: "Mapa de etnicidad y la tenencia de la tierra, 2001"
description: "Clasificación de unidades socioculturales en unidades socioculturales agregadas en base a la etnicidad y la tenencia de la tierra"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_universidades.usca_final"
    title: "Ítem archivado en Archive.org (geobolivia_universidades.usca_final)"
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
      es: "Mapa de etnicidad y la tenencia de la tierra, 2001"
    alt_label:
      - "universidades:usca_final"
      - "geobolivia_universidades.usca_final"
  distributions:
    - ref: "https://archive.org/download/geobolivia_universidades.usca_final/universidades:usca_final.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30351087
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de etnicidad y la tenencia de la tierra, 2001

Clasificación de unidades socioculturales en unidades socioculturales agregadas en base a la etnicidad y la tenencia de la tierra

## Ficha técnica

- **Capa original:** `universidades:usca_final`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_universidades.usca_final`](https://archive.org/details/geobolivia_universidades.usca_final)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_universidades.usca_final) (`https://archive.org/details/geobolivia_universidades.usca_final`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
