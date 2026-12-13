---
type: "Dataset"
title: "Localizacion de caida de meteoritos"
description: "Zonas de impacto de meteoritos caídos en Bolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_otros.meteoritos"
    title: "Ítem archivado en Archive.org (geobolivia_otros.meteoritos)"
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
      es: "Localizacion de caida de meteoritos"
    alt_label:
      - "otros:meteoritos"
      - "geobolivia_otros.meteoritos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_otros.meteoritos/otros:meteoritos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17448051
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localizacion de caida de meteoritos

Zonas de impacto de meteoritos caídos en Bolivia.

## Ficha técnica

- **Capa original:** `otros:meteoritos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_otros.meteoritos`](https://archive.org/details/geobolivia_otros.meteoritos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_otros.meteoritos) (`https://archive.org/details/geobolivia_otros.meteoritos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
