---
type: "Dataset"
title: "Fisiografia 2002"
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
    resource: "https://archive.org/details/mdpdd.Fisiografia"
    title: "Ítem archivado en Archive.org (mdpdd.Fisiografia)"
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
      es: "Fisiografia 2002"
    alt_label:
      - "mdpdd:Fisiografia"
      - "mdpdd.Fisiografia"
  distributions:
    - ref: "https://archive.org/download/mdpdd.Fisiografia/mdpdd:Fisiografia.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26284311
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Fisiografia 2002

Unidad de Administracion Territorial - Mapa Fisiografico del año 2002

## Ficha técnica

- **Capa original:** `mdpdd:Fisiografia`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdpdd.Fisiografia`](https://archive.org/details/mdpdd.Fisiografia)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdpdd.Fisiografia) (`https://archive.org/details/mdpdd.Fisiografia`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
