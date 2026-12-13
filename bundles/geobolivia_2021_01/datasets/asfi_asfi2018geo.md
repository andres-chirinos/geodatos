---
type: "Dataset"
title: "Entidades Bancarias en Bolivia, 2018"
description: "Localización de las entidades bancarias del ASFI en el territorio nacional, dato actualizado hasta mayo del 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/asfi.asfi2018geo"
    title: "Ítem archivado en Archive.org (asfi.asfi2018geo)"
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
      es: "Entidades Bancarias en Bolivia, 2018"
    alt_label:
      - "asfi:asfi2018geo"
      - "asfi.asfi2018geo"
  distributions:
    - ref: "https://archive.org/download/asfi.asfi2018geo/asfi:asfi2018geo.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6013581
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Entidades Bancarias en Bolivia, 2018

Localización de las entidades bancarias del ASFI en el territorio  nacional, dato actualizado hasta mayo del 2018.

## Ficha técnica

- **Capa original:** `asfi:asfi2018geo`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`asfi.asfi2018geo`](https://archive.org/details/asfi.asfi2018geo)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (asfi.asfi2018geo) (`https://archive.org/details/asfi.asfi2018geo`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
