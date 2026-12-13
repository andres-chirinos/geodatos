---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT, 2001"
description: "Muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestión 2001, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elabo…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abt.f_calor2001"
    title: "Ítem archivado en Archive.org (geobolivia_abt.f_calor2001)"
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
      es: "Monitoreo de focos de calor en Bolivia - ABT, 2001"
    alt_label:
      - "abt:f_calor2001"
      - "geobolivia_abt.f_calor2001"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abt.f_calor2001/abt:f_calor2001.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13991369
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Monitoreo de focos de calor en Bolivia - ABT, 2001

Muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestión 2001, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales.
Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2001.

## Ficha técnica

- **Capa original:** `abt:f_calor2001`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abt.f_calor2001`](https://archive.org/details/geobolivia_abt.f_calor2001)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abt.f_calor2001) (`https://archive.org/details/geobolivia_abt.f_calor2001`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
