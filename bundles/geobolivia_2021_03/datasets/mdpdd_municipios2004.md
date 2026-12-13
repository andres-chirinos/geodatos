---
type: "Dataset"
title: "Municipios 2004 (327 Municipios)"
description: "Limites Municipales con 327 Municipios, publicados el año 2004 por UDAPE"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.Municipios2004"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.Municipios2004)"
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
      es: "Municipios 2004 (327 Municipios)"
    alt_label:
      - "mdpdd:Municipios2004"
      - "geobolivia_mdpdd.Municipios2004"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.Municipios2004/mdpdd:Municipios2004.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22644802
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios 2004 (327 Municipios)

Limites Municipales con 327 Municipios, publicados el año 2004 por UDAPE

## Ficha técnica

- **Capa original:** `mdpdd:Municipios2004`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.Municipios2004`](https://archive.org/details/geobolivia_mdpdd.Municipios2004)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.Municipios2004) (`https://archive.org/details/geobolivia_mdpdd.Municipios2004`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
