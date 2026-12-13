---
type: "Dataset"
title: "Distribución Espacial de Vicuñas Bolivia, 2020"
description: "muestra la distribución espacial de las vicuñas en el territorio nacional, dato del Ministerio de Medio Ambiente y Agua."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.Distribucion_Vicuna_DGBAP"
    title: "Ítem archivado en Archive.org (mdmaya.Distribucion_Vicuna_DGBAP)"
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
      es: "Distribución Espacial de Vicuñas Bolivia, 2020"
    alt_label:
      - "mdmaya:Distribucion_Vicuna_DGBAP"
      - "mdmaya.Distribucion_Vicuna_DGBAP"
  distributions:
    - ref: "https://archive.org/download/mdmaya.Distribucion_Vicuna_DGBAP/mdmaya:Distribucion_Vicuna_DGBAP.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66104
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Distribución Espacial de Vicuñas Bolivia, 2020

muestra la distribución espacial de las vicuñas en el territorio nacional, dato del Ministerio de Medio Ambiente y Agua.

## Ficha técnica

- **Capa original:** `mdmaya:Distribucion_Vicuna_DGBAP`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.Distribucion_Vicuna_DGBAP`](https://archive.org/details/mdmaya.Distribucion_Vicuna_DGBAP)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.Distribucion_Vicuna_DGBAP) (`https://archive.org/details/mdmaya.Distribucion_Vicuna_DGBAP`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
