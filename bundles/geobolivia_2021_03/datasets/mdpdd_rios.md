---
type: "Dataset"
title: "Rios"
description: "Unidad de Administracion Territorial - Mapa Fisiografico del año 2002"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.Rios"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.Rios)"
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
      es: "Rios"
    alt_label:
      - "mdpdd:Rios"
      - "geobolivia_mdpdd.Rios"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.Rios/mdpdd:Rios.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5153950
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Rios

Unidad de Administracion Territorial - Mapa Fisiografico del año 2002

## Ficha técnica

- **Capa original:** `mdpdd:Rios`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.Rios`](https://archive.org/details/geobolivia_mdpdd.Rios)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.Rios) (`https://archive.org/details/geobolivia_mdpdd.Rios`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
