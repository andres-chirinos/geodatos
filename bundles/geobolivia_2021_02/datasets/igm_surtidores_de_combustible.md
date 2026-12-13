---
type: "Dataset"
title: "Localización de Surtidores y Combustibles del Estado Plurinacional de Bolivia, 2016"
description: "Este mapa muestra la localización de surtidores y combustibles en el territorio boliviano, son puntos de venta de combustible y lubricantes para vehículos de motor. información actualizada y proporcionada por la Agencia Nacional de Hidrocarburos."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_igm.SURTIDORES_DE_COMBUSTIBLE"
    title: "Ítem archivado en Archive.org (geobolivia_igm.SURTIDORES_DE_COMBUSTIBLE)"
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
      es: "Localización de Surtidores y Combustibles del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:SURTIDORES_DE_COMBUSTIBLE"
      - "geobolivia_igm.SURTIDORES_DE_COMBUSTIBLE"
  distributions:
    - ref: "https://archive.org/download/geobolivia_igm.SURTIDORES_DE_COMBUSTIBLE/igm:SURTIDORES_DE_COMBUSTIBLE.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 113990
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Surtidores y Combustibles del Estado Plurinacional de Bolivia, 2016

Este mapa muestra la localización de surtidores y combustibles en el territorio boliviano, son puntos de venta de combustible y lubricantes para vehículos de motor. información actualizada y proporcionada por la Agencia Nacional de Hidrocarburos.

## Ficha técnica

- **Capa original:** `igm:SURTIDORES_DE_COMBUSTIBLE`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_igm.SURTIDORES_DE_COMBUSTIBLE`](https://archive.org/details/geobolivia_igm.SURTIDORES_DE_COMBUSTIBLE)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_igm.SURTIDORES_DE_COMBUSTIBLE) (`https://archive.org/details/geobolivia_igm.SURTIDORES_DE_COMBUSTIBLE`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
