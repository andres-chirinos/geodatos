---
type: "Dataset"
title: "Indice del Mosaico de Imagenes del Satelite SPOT"
description: "Otras fuentes de Informacion - Indice del Mosaico de Imagenes del Satelite SPOT"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/otros.Spot"
    title: "Ítem archivado en Archive.org (otros.Spot)"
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
      es: "Indice del Mosaico de Imagenes del Satelite SPOT"
    alt_label:
      - "otros:Spot"
      - "otros.Spot"
  distributions:
    - ref: "https://archive.org/download/otros.Spot/otros:Spot.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 230702
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Indice del Mosaico de Imagenes del Satelite SPOT

Otras fuentes de Informacion - Indice del Mosaico de Imagenes del Satelite SPOT

## Ficha técnica

- **Capa original:** `otros:Spot`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`otros.Spot`](https://archive.org/details/otros.Spot)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (otros.Spot) (`https://archive.org/details/otros.Spot`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
