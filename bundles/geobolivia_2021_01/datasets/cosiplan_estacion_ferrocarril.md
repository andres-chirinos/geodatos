---
type: "Dataset"
title: "Mapa Estación de Ferrocarril Suramerica, 2015"
description: "Puntos que representan la ubicación geográfica de estaciones de ferrocarril que forman parte de una red utilizada para el transporte de pasajeros y/o bienes."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.estacion_ferrocarril"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.estacion_ferrocarril)"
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
      es: "Mapa Estación de Ferrocarril Suramerica, 2015"
    alt_label:
      - "cosiplan:estacion_ferrocarril"
      - "geobolivia_cosiplan.estacion_ferrocarril"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.estacion_ferrocarril/cosiplan:estacion_ferrocarril.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1527768
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Estación de Ferrocarril Suramerica, 2015

Puntos que representan la ubicación geográfica de estaciones de ferrocarril que forman parte de una red utilizada para el transporte de pasajeros y/o bienes.

## Ficha técnica

- **Capa original:** `cosiplan:estacion_ferrocarril`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.estacion_ferrocarril`](https://archive.org/details/geobolivia_cosiplan.estacion_ferrocarril)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.estacion_ferrocarril) (`https://archive.org/details/geobolivia_cosiplan.estacion_ferrocarril`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
