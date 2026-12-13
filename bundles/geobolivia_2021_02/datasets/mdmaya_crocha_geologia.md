---
type: "Dataset"
title: "Geología - Cuenca Río Rocha, Bolivia"
description: "Muestra la georreferenciación y la información relevante de la geológica del área del Plan Director de la Cuenca del Río Rocha a escala 1:50.000, con datos del Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN), información obtenida del Viceministerio de Recursos Hídricos y Riego, ha m…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CRocha_Geologia"
    title: "Ítem archivado en Archive.org (mdmaya.CRocha_Geologia)"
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
      es: "Geología - Cuenca Río Rocha, Bolivia"
    alt_label:
      - "mdmaya:CRocha_Geologia"
      - "mdmaya.CRocha_Geologia"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CRocha_Geologia/mdmaya:CRocha_Geologia.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4534042
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Geología - Cuenca Río Rocha, Bolivia

Muestra la georreferenciación y la información relevante de la geológica del área del Plan Director de la Cuenca del Río Rocha a escala 1:50.000, con datos del Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN), información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CRocha_Geologia`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CRocha_Geologia`](https://archive.org/details/mdmaya.CRocha_Geologia)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CRocha_Geologia) (`https://archive.org/details/mdmaya.CRocha_Geologia`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
