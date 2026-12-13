---
type: "Dataset"
title: "Ecoregiones WWF"
description: "Ecoregiones publicadas por World wide fund for nature (WWF)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/otros.Ecoregiones_WWF"
    title: "Ítem archivado en Archive.org (otros.Ecoregiones_WWF)"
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
      es: "Ecoregiones WWF"
    alt_label:
      - "otros:Ecoregiones_WWF"
      - "otros.Ecoregiones_WWF"
  distributions:
    - ref: "https://archive.org/download/otros.Ecoregiones_WWF/otros:Ecoregiones_WWF.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2482081
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Ecoregiones WWF

Ecoregiones publicadas por World wide fund for nature (WWF)

## Ficha técnica

- **Capa original:** `otros:Ecoregiones_WWF`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`otros.Ecoregiones_WWF`](https://archive.org/details/otros.Ecoregiones_WWF)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (otros.Ecoregiones_WWF) (`https://archive.org/details/otros.Ecoregiones_WWF`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
