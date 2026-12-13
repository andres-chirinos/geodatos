---
type: "Dataset"
title: "Lagos y lagunas"
description: "Publicado por el Sistema Unico Nacional de Información de la Tierra (SUNIT)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.Lagos"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.Lagos)"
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
      es: "Lagos y lagunas"
    alt_label:
      - "mddryt:Lagos"
      - "geobolivia_mddryt.Lagos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.Lagos/mddryt:Lagos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 914023
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Lagos y lagunas

Publicado por el Sistema Unico Nacional de Información de la Tierra (SUNIT)

## Ficha técnica

- **Capa original:** `mddryt:Lagos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.Lagos`](https://archive.org/details/geobolivia_mddryt.Lagos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.Lagos) (`https://archive.org/details/geobolivia_mddryt.Lagos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
