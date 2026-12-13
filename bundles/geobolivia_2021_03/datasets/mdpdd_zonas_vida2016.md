---
type: "Dataset"
title: "Mapa de Zonas de Vida de Bolivia, 2016"
description: "Localización de las Zonas de Vida del territorial nacional, información elaborada por el Viceministerio de Planificación y Coordinación, actualizado hasta 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.zonas_vida2016"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.zonas_vida2016)"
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
      es: "Mapa de Zonas de Vida de Bolivia, 2016"
    alt_label:
      - "mdpdd:zonas_vida2016"
      - "geobolivia_mdpdd.zonas_vida2016"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.zonas_vida2016/mdpdd:zonas_vida2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48055813
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Zonas de Vida de Bolivia, 2016

Localización de las Zonas de Vida del territorial nacional, información elaborada por el Viceministerio de Planificación y Coordinación, actualizado hasta 2016.

## Ficha técnica

- **Capa original:** `mdpdd:zonas_vida2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.zonas_vida2016`](https://archive.org/details/geobolivia_mdpdd.zonas_vida2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.zonas_vida2016) (`https://archive.org/details/geobolivia_mdpdd.zonas_vida2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
