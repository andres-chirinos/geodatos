---
type: "Dataset"
title: "Reservas de agua para la planta electrica HB"
description: "Reservas de agua destinadas al funcionamiento de las plantas HB en temporada de estiaje"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.Reservoirs"
    title: "Ítem archivado en Archive.org (geobolivia_ird.Reservoirs)"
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
      es: "Reservas de agua para la planta electrica HB"
    alt_label:
      - "ird:Reservoirs"
      - "geobolivia_ird.Reservoirs"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.Reservoirs/ird:Reservoirs.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1294
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Reservas de agua para la planta electrica HB

Reservas de agua destinadas al funcionamiento de las plantas HB en temporada de estiaje

## Ficha técnica

- **Capa original:** `ird:Reservoirs`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.Reservoirs`](https://archive.org/details/geobolivia_ird.Reservoirs)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.Reservoirs) (`https://archive.org/details/geobolivia_ird.Reservoirs`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
