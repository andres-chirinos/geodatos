---
type: "Dataset"
title: "Cuenca Katari y Lago Menor del Titicaca - Caminos, Bolivia"
description: "Muestra los caminos en el área de intervención de la Cuenca, información actualizada en base a imágenes Bing Maps del año 2016. Dato del Viceministerio de Recursos Hídricos y Riego a julio del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CKyLMT_caminos"
    title: "Ítem archivado en Archive.org (mdmaya.CKyLMT_caminos)"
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
      es: "Cuenca Katari y Lago Menor del Titicaca - Caminos, Bolivia"
    alt_label:
      - "mdmaya:CKyLMT_caminos"
      - "mdmaya.CKyLMT_caminos"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CKyLMT_caminos/mdmaya:CKyLMT_caminos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2033107
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Katari y Lago Menor del Titicaca - Caminos, Bolivia

Muestra los caminos en el área de intervención de la Cuenca, información actualizada en base a imágenes Bing Maps del año 2016. Dato del Viceministerio de Recursos Hídricos y Riego a julio del 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CKyLMT_caminos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CKyLMT_caminos`](https://archive.org/details/mdmaya.CKyLMT_caminos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CKyLMT_caminos) (`https://archive.org/details/mdmaya.CKyLMT_caminos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
