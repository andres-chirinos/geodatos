---
type: "Dataset"
title: "Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto, 2015."
description: "Localizacion de proyectos de vivienda hasta abril 2015"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/aev.Proyectos_AEVivienda_2015"
    title: "Ítem archivado en Archive.org (aev.Proyectos_AEVivienda_2015)"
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
      es: "Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto, 2015."
    alt_label:
      - "aev:Proyectos_AEVivienda_2015"
      - "aev.Proyectos_AEVivienda_2015"
  distributions:
    - ref: "https://archive.org/download/aev.Proyectos_AEVivienda_2015/aev:Proyectos_AEVivienda_2015.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 126099
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto, 2015.

Localizacion de proyectos de vivienda hasta abril 2015

## Ficha técnica

- **Capa original:** `aev:Proyectos_AEVivienda_2015`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`aev.Proyectos_AEVivienda_2015`](https://archive.org/details/aev.Proyectos_AEVivienda_2015)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (aev.Proyectos_AEVivienda_2015) (`https://archive.org/details/aev.Proyectos_AEVivienda_2015`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
