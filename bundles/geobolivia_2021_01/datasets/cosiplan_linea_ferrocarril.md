---
type: "Dataset"
title: "Mapa Linea de Ferrocarril Suramerica, 2015"
description: "Líneas que representan una o mas vías de ferrocarril que comprende una red utilizada para el transporte de pasajeros y/o bienes."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.linea_ferrocarril"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.linea_ferrocarril)"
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
      es: "Mapa Linea de Ferrocarril Suramerica, 2015"
    alt_label:
      - "cosiplan:linea_ferrocarril"
      - "geobolivia_cosiplan.linea_ferrocarril"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.linea_ferrocarril/cosiplan:linea_ferrocarril.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10300380
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Linea de Ferrocarril Suramerica, 2015

Líneas que representan una o mas vías de ferrocarril que comprende una red utilizada para el transporte de pasajeros y/o bienes.

## Ficha técnica

- **Capa original:** `cosiplan:linea_ferrocarril`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.linea_ferrocarril`](https://archive.org/details/geobolivia_cosiplan.linea_ferrocarril)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.linea_ferrocarril) (`https://archive.org/details/geobolivia_cosiplan.linea_ferrocarril`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
