---
type: "Dataset"
title: "Cuenca Katari y Lago Menor del Titicaca - Centros de Salud, Bolivia"
description: "Muestra los centros de salud que se localizan en la Cuenca. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CKyLMT_centros_salud"
    title: "Ítem archivado en Archive.org (mdmaya.CKyLMT_centros_salud)"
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
      es: "Cuenca Katari y Lago Menor del Titicaca - Centros de Salud, Bolivia"
    alt_label:
      - "mdmaya:CKyLMT_centros_salud"
      - "mdmaya.CKyLMT_centros_salud"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CKyLMT_centros_salud/mdmaya:CKyLMT_centros_salud.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33361
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Katari y Lago Menor del Titicaca - Centros de Salud, Bolivia

Muestra los centros de salud que se localizan en la Cuenca. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CKyLMT_centros_salud`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CKyLMT_centros_salud`](https://archive.org/details/mdmaya.CKyLMT_centros_salud)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CKyLMT_centros_salud) (`https://archive.org/details/mdmaya.CKyLMT_centros_salud`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
