---
type: "Dataset"
title: "Mapa Proyectos Suramerica, 2015"
description: "Puntos que representan la ubicación geográfica de Proyectos de Infraestructura de la Cartera COSIPLAN en los sectores de transporte, energía y comunicaciones."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.proyectos"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.proyectos)"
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
      es: "Mapa Proyectos Suramerica, 2015"
    alt_label:
      - "cosiplan:proyectos"
      - "geobolivia_cosiplan.proyectos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.proyectos/cosiplan:proyectos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 250286
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Proyectos Suramerica, 2015

Puntos que representan la ubicación geográfica de Proyectos de Infraestructura de la Cartera COSIPLAN en los sectores de transporte, energía y comunicaciones.

## Ficha técnica

- **Capa original:** `cosiplan:proyectos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.proyectos`](https://archive.org/details/geobolivia_cosiplan.proyectos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.proyectos) (`https://archive.org/details/geobolivia_cosiplan.proyectos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
