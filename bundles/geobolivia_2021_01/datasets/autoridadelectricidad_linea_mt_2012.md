---
type: "Dataset"
title: "Red electrica de media tensión 2012"
description: "Elaborado por la Autoridad de fiscalización y control de Electricidad (AE) con datos actualizados a diciembre del año 2012."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.LINEA_MT_2012"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.LINEA_MT_2012)"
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
      es: "Red electrica de media tensión 2012"
    alt_label:
      - "autoridadelectricidad:LINEA_MT_2012"
      - "geobolivia_autoridadelectricidad.LINEA_MT_2012"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.LINEA_MT_2012/autoridadelectricidad:LINEA_MT_2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59795079
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red electrica de media tensión 2012

Elaborado por la Autoridad de fiscalización y control de Electricidad (AE) con datos actualizados a diciembre del año 2012.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:LINEA_MT_2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.LINEA_MT_2012`](https://archive.org/details/geobolivia_autoridadelectricidad.LINEA_MT_2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.LINEA_MT_2012) (`https://archive.org/details/geobolivia_autoridadelectricidad.LINEA_MT_2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
