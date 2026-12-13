---
type: "Dataset"
title: "Concesiones Forestales"
description: "Publicado por el Sistema Nacional de Informacion para el Desarrollo"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdpdd.Concesiones_Forestales"
    title: "Ítem archivado en Archive.org (mdpdd.Concesiones_Forestales)"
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
      es: "Concesiones Forestales"
    alt_label:
      - "mdpdd:Concesiones_Forestales"
      - "mdpdd.Concesiones_Forestales"
  distributions:
    - ref: "https://archive.org/download/mdpdd.Concesiones_Forestales/mdpdd:Concesiones_Forestales.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98033
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Concesiones Forestales

Publicado por el Sistema Nacional de Informacion para el Desarrollo

## Ficha técnica

- **Capa original:** `mdpdd:Concesiones_Forestales`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdpdd.Concesiones_Forestales`](https://archive.org/details/mdpdd.Concesiones_Forestales)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdpdd.Concesiones_Forestales) (`https://archive.org/details/mdpdd.Concesiones_Forestales`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
