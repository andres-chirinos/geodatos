---
type: "Dataset"
title: "Indice del Mosaico de Imagenes del Satelite LANDSAT"
description: "Otras fuentes de Informacion - Indice del Mosaico de Imagenes del Satelite LANDSAT"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/otros.mosaico_landsat"
    title: "Ítem archivado en Archive.org (otros.mosaico_landsat)"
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
      es: "Indice del Mosaico de Imagenes del Satelite LANDSAT"
    alt_label:
      - "otros:mosaico_landsat"
      - "otros.mosaico_landsat"
  distributions:
    - ref: "https://archive.org/download/otros.mosaico_landsat/otros:mosaico_landsat.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27407
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Indice del Mosaico de Imagenes del Satelite LANDSAT

Otras fuentes de Informacion - Indice del Mosaico de Imagenes del Satelite LANDSAT

## Ficha técnica

- **Capa original:** `otros:mosaico_landsat`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`otros.mosaico_landsat`](https://archive.org/details/otros.mosaico_landsat)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (otros.mosaico_landsat) (`https://archive.org/details/otros.mosaico_landsat`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
