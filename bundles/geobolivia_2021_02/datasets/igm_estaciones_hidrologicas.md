---
type: "Dataset"
title: "Estaciones Hidrológicas del Estado Plurinacional de Bolivia, 2016"
description: "Localización de las estaciones hidrológicas que son instalaciones destinadas a medir y registrar regularmente diversas variables hidrologicas de los ríos del territorio nacional. Elaborado por el Servicio Nacional de Metereología e Hidrología, hasta el 2015."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/igm.ESTACIONES_HIDROLOGICAS"
    title: "Ítem archivado en Archive.org (igm.ESTACIONES_HIDROLOGICAS)"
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
      es: "Estaciones Hidrológicas del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:ESTACIONES_HIDROLOGICAS"
      - "igm.ESTACIONES_HIDROLOGICAS"
  distributions:
    - ref: "https://archive.org/download/igm.ESTACIONES_HIDROLOGICAS/igm:ESTACIONES_HIDROLOGICAS.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18851
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estaciones Hidrológicas del Estado Plurinacional de Bolivia, 2016

Localización de las estaciones hidrológicas que son instalaciones destinadas a medir y registrar regularmente diversas variables hidrologicas de los ríos del territorio nacional. Elaborado por el Servicio Nacional de Metereología e Hidrología, hasta el 2015.

## Ficha técnica

- **Capa original:** `igm:ESTACIONES_HIDROLOGICAS`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`igm.ESTACIONES_HIDROLOGICAS`](https://archive.org/details/igm.ESTACIONES_HIDROLOGICAS)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (igm.ESTACIONES_HIDROLOGICAS) (`https://archive.org/details/igm.ESTACIONES_HIDROLOGICAS`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
