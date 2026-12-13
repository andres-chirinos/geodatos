---
type: "Dataset"
title: "Red Hidrometrica"
description: "Ubicación de estaciones hidrométricas administradas por el Servicio Nacional De Hidrografia Naval 2012"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_snhn.RED_HIDROMETRICA_SNHN"
    title: "Ítem archivado en Archive.org (geobolivia_snhn.RED_HIDROMETRICA_SNHN)"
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
      es: "Red Hidrometrica"
    alt_label:
      - "snhn:RED_HIDROMETRICA_SNHN"
      - "geobolivia_snhn.RED_HIDROMETRICA_SNHN"
  distributions:
    - ref: "https://archive.org/download/geobolivia_snhn.RED_HIDROMETRICA_SNHN/snhn:RED_HIDROMETRICA_SNHN.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23198
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red Hidrometrica

Ubicación de estaciones hidrométricas administradas por el Servicio Nacional De Hidrografia Naval 2012

## Ficha técnica

- **Capa original:** `snhn:RED_HIDROMETRICA_SNHN`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_snhn.RED_HIDROMETRICA_SNHN`](https://archive.org/details/geobolivia_snhn.RED_HIDROMETRICA_SNHN)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_snhn.RED_HIDROMETRICA_SNHN) (`https://archive.org/details/geobolivia_snhn.RED_HIDROMETRICA_SNHN`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
