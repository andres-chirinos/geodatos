---
type: "Dataset"
title: "Red eléctrica de alta tensión 2016"
description: "Elaborado por la Autoridad de fiscalización y control de Electricidad (AE) con datos actualizados a marzo del año 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.lineas_AT"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.lineas_AT)"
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
      es: "Red eléctrica de alta tensión 2016"
    alt_label:
      - "autoridadelectricidad:lineas_AT"
      - "geobolivia_autoridadelectricidad.lineas_AT"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.lineas_AT/autoridadelectricidad:lineas_AT.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 541093
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red eléctrica de alta tensión 2016

Elaborado por la Autoridad de fiscalización y control de Electricidad (AE) con datos actualizados a marzo del año 2016.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:lineas_AT`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.lineas_AT`](https://archive.org/details/geobolivia_autoridadelectricidad.lineas_AT)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.lineas_AT) (`https://archive.org/details/geobolivia_autoridadelectricidad.lineas_AT`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
