---
type: "Dataset"
title: "Mapa de autoidentificación mojeña por comunidades 2001"
description: "Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas (datos del Censo Nacional de Población y Vivienda 2001), elaborado por la Universidad de Ginebra y la UMSA"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_universidades.aut_mojeno"
    title: "Ítem archivado en Archive.org (geobolivia_universidades.aut_mojeno)"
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
      es: "Mapa de autoidentificación mojeña por comunidades 2001"
    alt_label:
      - "universidades:aut_mojeno"
      - "geobolivia_universidades.aut_mojeno"
  distributions:
    - ref: "https://archive.org/download/geobolivia_universidades.aut_mojeno/universidades:aut_mojeno.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28644506
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de autoidentificación mojeña por comunidades 2001

Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas (datos del Censo Nacional de Población y Vivienda 2001), elaborado por la Universidad de Ginebra y la UMSA

## Ficha técnica

- **Capa original:** `universidades:aut_mojeno`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_universidades.aut_mojeno`](https://archive.org/details/geobolivia_universidades.aut_mojeno)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_universidades.aut_mojeno) (`https://archive.org/details/geobolivia_universidades.aut_mojeno`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
