---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Suelos, Bolivia"
description: "Muestra los suelos que existen en la Cuenca del Río Mizque, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioMizque_Suelo"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioMizque_Suelo)"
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
      es: "Plan Director Cuenca Río Mizque - Suelos, Bolivia"
    alt_label:
      - "mdmaya:CRioMizque_Suelo"
      - "geobolivia_mdmaya.CRioMizque_Suelo"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioMizque_Suelo/mdmaya:CRioMizque_Suelo.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1338304
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director Cuenca Río Mizque - Suelos, Bolivia

Muestra los suelos que existen en la Cuenca del Río Mizque, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CRioMizque_Suelo`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioMizque_Suelo`](https://archive.org/details/geobolivia_mdmaya.CRioMizque_Suelo)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioMizque_Suelo) (`https://archive.org/details/geobolivia_mdmaya.CRioMizque_Suelo`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
