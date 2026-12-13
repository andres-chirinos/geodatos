---
type: "Dataset"
title: "Humedales"
description: "Sistema de Informacion Territorial de Apoyo a la Produccion (SITAP 2009) - Publicado por la Universidad de Texas"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddpyep.humedales"
    title: "Ítem archivado en Archive.org (mddpyep.humedales)"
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
      es: "Humedales"
    alt_label:
      - "mddpyep:humedales"
      - "mddpyep.humedales"
  distributions:
    - ref: "https://archive.org/download/mddpyep.humedales/mddpyep:humedales.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 330465
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Humedales

Sistema de Informacion Territorial de Apoyo a la Produccion  (SITAP 2009) - Publicado por la Universidad de Texas

## Ficha técnica

- **Capa original:** `mddpyep:humedales`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddpyep.humedales`](https://archive.org/details/mddpyep.humedales)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddpyep.humedales) (`https://archive.org/details/mddpyep.humedales`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
