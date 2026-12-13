---
type: "Dataset"
title: "Ecoregiones FAN"
description: "Ecoregiones publicadas por la Fundacion Amigos De La Naturaleza"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/otros.Ecoregiones_FAN"
    title: "Ítem archivado en Archive.org (otros.Ecoregiones_FAN)"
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
      es: "Ecoregiones FAN"
    alt_label:
      - "otros:Ecoregiones_FAN"
      - "otros.Ecoregiones_FAN"
  distributions:
    - ref: "https://archive.org/download/otros.Ecoregiones_FAN/otros:Ecoregiones_FAN.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50960313
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Ecoregiones FAN

Ecoregiones publicadas por la Fundacion Amigos De La Naturaleza

## Ficha técnica

- **Capa original:** `otros:Ecoregiones_FAN`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`otros.Ecoregiones_FAN`](https://archive.org/details/otros.Ecoregiones_FAN)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (otros.Ecoregiones_FAN) (`https://archive.org/details/otros.Ecoregiones_FAN`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
