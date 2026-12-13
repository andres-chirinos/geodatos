---
type: "Dataset"
title: "Mapa de Heladas de la Region del Chaco"
description: "Información geográfica de eventos de helada de la mancomunidad de municipios de la región del chaco boliviano"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.helada_granchaco_fin"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.helada_granchaco_fin)"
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
      es: "Mapa de Heladas de la Region del Chaco"
    alt_label:
      - "mdpdd:helada_granchaco_fin"
      - "geobolivia_mdpdd.helada_granchaco_fin"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.helada_granchaco_fin/mdpdd:helada_granchaco_fin.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4634340
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Heladas de la Region del Chaco

Información geográfica de eventos de helada de la mancomunidad de municipios de la región del chaco boliviano

## Ficha técnica

- **Capa original:** `mdpdd:helada_granchaco_fin`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.helada_granchaco_fin`](https://archive.org/details/geobolivia_mdpdd.helada_granchaco_fin)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.helada_granchaco_fin) (`https://archive.org/details/geobolivia_mdpdd.helada_granchaco_fin`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
