---
type: "Dataset"
title: "Mapa de Curvas de Nivel Indice del Municipio de La Paz"
description: "La información presenta datos de curvas de nivel índice que abarca el Municipio de La Paz, dato del GAMLP año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.curvas_indicewgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.curvas_indicewgs84)"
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
      es: "Mapa de Curvas de Nivel Indice del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:curvas_indicewgs84"
      - "geobolivia_GobMunicipal.curvas_indicewgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.curvas_indicewgs84/GobMunicipal:curvas_indicewgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40513381
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Curvas de Nivel Indice del Municipio de La Paz

La información presenta datos de curvas de nivel índice que abarca el Municipio de La Paz, dato del GAMLP año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:curvas_indicewgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.curvas_indicewgs84`](https://archive.org/details/geobolivia_GobMunicipal.curvas_indicewgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.curvas_indicewgs84) (`https://archive.org/details/geobolivia_GobMunicipal.curvas_indicewgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
