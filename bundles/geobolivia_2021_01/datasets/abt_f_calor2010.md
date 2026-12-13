---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia - ABT, 2010"
description: "Localización de focos de calor en territorio nacional en la gestion 2010, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2010."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abt.f_calor2010"
    title: "Ítem archivado en Archive.org (geobolivia_abt.f_calor2010)"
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
      es: "Monitoreo de Focos de Calor en Bolivia - ABT, 2010"
    alt_label:
      - "abt:f_calor2010"
      - "geobolivia_abt.f_calor2010"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abt.f_calor2010/abt:f_calor2010.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 132719989
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Monitoreo de Focos de Calor en Bolivia - ABT, 2010

Localización de focos de calor en territorio nacional en la gestion 2010, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2010.

## Ficha técnica

- **Capa original:** `abt:f_calor2010`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abt.f_calor2010`](https://archive.org/details/geobolivia_abt.f_calor2010)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abt.f_calor2010) (`https://archive.org/details/geobolivia_abt.f_calor2010`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
