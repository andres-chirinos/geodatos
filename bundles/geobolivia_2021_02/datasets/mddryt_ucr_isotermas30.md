---
type: "Dataset"
title: "Mapa de isotermas, temperatura media anual"
description: "Mapa de isotermas, temperatura media anual"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.ucr_Isotermas30"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.ucr_Isotermas30)"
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
      es: "Mapa de isotermas, temperatura media anual"
    alt_label:
      - "mddryt:ucr_Isotermas30"
      - "geobolivia_mddryt.ucr_Isotermas30"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.ucr_Isotermas30/mddryt:ucr_Isotermas30.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 108970
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de isotermas, temperatura media anual

Mapa de isotermas, temperatura media anual

## Ficha técnica

- **Capa original:** `mddryt:ucr_Isotermas30`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.ucr_Isotermas30`](https://archive.org/details/geobolivia_mddryt.ucr_Isotermas30)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.ucr_Isotermas30) (`https://archive.org/details/geobolivia_mddryt.ucr_Isotermas30`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
