---
type: "Dataset"
title: "Estaciones Meteorológicas - Cuenca Río Rocha"
description: "Localiza las 75 estaciones meteorológicas de la Cuenca del Río Rocha que se halla en el departamento de Cochabamba, datos del SENAMHI, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CRocha_EstMetereologicas"
    title: "Ítem archivado en Archive.org (mdmaya.CRocha_EstMetereologicas)"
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
      es: "Estaciones Meteorológicas - Cuenca Río Rocha"
    alt_label:
      - "mdmaya:CRocha_EstMetereologicas"
      - "mdmaya.CRocha_EstMetereologicas"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CRocha_EstMetereologicas/mdmaya:CRocha_EstMetereologicas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30699
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estaciones Meteorológicas - Cuenca Río Rocha

Localiza las 75 estaciones meteorológicas de la Cuenca del Río Rocha que se halla en el departamento de Cochabamba, datos del SENAMHI, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CRocha_EstMetereologicas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CRocha_EstMetereologicas`](https://archive.org/details/mdmaya.CRocha_EstMetereologicas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CRocha_EstMetereologicas) (`https://archive.org/details/mdmaya.CRocha_EstMetereologicas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
