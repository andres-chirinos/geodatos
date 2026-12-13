---
type: "Dataset"
title: "Indice DEM ASTER 30m"
description: "Indice del Modelo Digital de Elevación de ASTER 30m"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/otros.indice_aster_dem_30m"
    title: "Ítem archivado en Archive.org (otros.indice_aster_dem_30m)"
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
      es: "Indice DEM ASTER 30m"
    alt_label:
      - "otros:indice_aster_dem_30m"
      - "otros.indice_aster_dem_30m"
  distributions:
    - ref: "https://archive.org/download/otros.indice_aster_dem_30m/otros:indice_aster_dem_30m.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42299
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Indice DEM ASTER 30m

Indice del Modelo Digital de Elevación de ASTER 30m

## Ficha técnica

- **Capa original:** `otros:indice_aster_dem_30m`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`otros.indice_aster_dem_30m`](https://archive.org/details/otros.indice_aster_dem_30m)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (otros.indice_aster_dem_30m) (`https://archive.org/details/otros.indice_aster_dem_30m`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
