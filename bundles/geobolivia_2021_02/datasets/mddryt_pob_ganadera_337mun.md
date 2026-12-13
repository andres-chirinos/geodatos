---
type: "Dataset"
title: "Población de ganado bovino por municipios"
description: "Población de ganado bovino por municipios - UCR"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.Pob_ganadera_337mun"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.Pob_ganadera_337mun)"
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
      es: "Población de ganado bovino por municipios"
    alt_label:
      - "mddryt:Pob_ganadera_337mun"
      - "geobolivia_mddryt.Pob_ganadera_337mun"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.Pob_ganadera_337mun/mddryt:Pob_ganadera_337mun.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25209445
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Población de ganado bovino por municipios

Población de ganado bovino por municipios - UCR

## Ficha técnica

- **Capa original:** `mddryt:Pob_ganadera_337mun`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.Pob_ganadera_337mun`](https://archive.org/details/geobolivia_mddryt.Pob_ganadera_337mun)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.Pob_ganadera_337mun) (`https://archive.org/details/geobolivia_mddryt.Pob_ganadera_337mun`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
