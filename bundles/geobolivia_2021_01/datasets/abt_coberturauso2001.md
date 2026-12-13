---
type: "Dataset"
title: "Cobertura y Uso Actual de la Tierra - 2001"
description: "Mapa de Cobertura y Uso Actual de la Tierra 2001 - Publicado por la Supertintendencia Agraria"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/abt.CoberturaUso2001"
    title: "Ítem archivado en Archive.org (abt.CoberturaUso2001)"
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
      es: "Cobertura y Uso Actual de la Tierra - 2001"
    alt_label:
      - "abt:CoberturaUso2001"
      - "abt.CoberturaUso2001"
  distributions:
    - ref: "https://archive.org/download/abt.CoberturaUso2001/abt:CoberturaUso2001.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 570568856
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cobertura y Uso Actual de la Tierra - 2001

Mapa de Cobertura y Uso Actual de la Tierra 2001 - Publicado por la Supertintendencia Agraria

## Ficha técnica

- **Capa original:** `abt:CoberturaUso2001`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`abt.CoberturaUso2001`](https://archive.org/details/abt.CoberturaUso2001)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (abt.CoberturaUso2001) (`https://archive.org/details/abt.CoberturaUso2001`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
