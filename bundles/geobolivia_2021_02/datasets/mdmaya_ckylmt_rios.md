---
type: "Dataset"
title: "Cuenca Katari y Lago Menor del Titicaca - Ríos Bolivia"
description: "Muestra los ríos que conforman la Cuenca, a escala 1:50.000, información actualizada en base a imágenes satelitales Bing Maps 2016, dato proporcionado por el Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CKyLMT_rios"
    title: "Ítem archivado en Archive.org (mdmaya.CKyLMT_rios)"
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
      es: "Cuenca Katari y Lago Menor del Titicaca - Ríos Bolivia"
    alt_label:
      - "mdmaya:CKyLMT_rios"
      - "mdmaya.CKyLMT_rios"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CKyLMT_rios/mdmaya:CKyLMT_rios.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13016094
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Katari y Lago Menor del Titicaca - Ríos Bolivia

Muestra los ríos que conforman la Cuenca, a escala 1:50.000, información actualizada en base a imágenes satelitales Bing Maps 2016, dato proporcionado por el Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CKyLMT_rios`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CKyLMT_rios`](https://archive.org/details/mdmaya.CKyLMT_rios)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CKyLMT_rios) (`https://archive.org/details/mdmaya.CKyLMT_rios`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
