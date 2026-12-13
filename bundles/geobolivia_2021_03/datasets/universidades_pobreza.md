---
type: "Dataset"
title: "Indicadores de pobreza por comunidades, 2001"
description: "Indicadores de pobreza según el método de las Necesidades Básicas Insatisfechas (NBI), por comunidad, según datos del INE/UDAPE (CNPV 2001). Las categorías se definen de acuerdo al Índice de Necesidades Básicas Insatisfechas (INBI)."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_universidades.pobreza"
    title: "Ítem archivado en Archive.org (geobolivia_universidades.pobreza)"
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
      es: "Indicadores de pobreza por comunidades, 2001"
    alt_label:
      - "universidades:pobreza"
      - "geobolivia_universidades.pobreza"
  distributions:
    - ref: "https://archive.org/download/geobolivia_universidades.pobreza/universidades:pobreza.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28436091
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Indicadores de pobreza por comunidades, 2001

Indicadores de pobreza según el método de las Necesidades Básicas Insatisfechas (NBI), por comunidad, según datos del INE/UDAPE (CNPV 2001). Las categorías se definen de acuerdo al Índice de Necesidades Básicas Insatisfechas (INBI).

## Ficha técnica

- **Capa original:** `universidades:pobreza`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_universidades.pobreza`](https://archive.org/details/geobolivia_universidades.pobreza)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_universidades.pobreza) (`https://archive.org/details/geobolivia_universidades.pobreza`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
