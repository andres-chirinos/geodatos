---
type: "Dataset"
title: "Pozos petroleros"
description: "Mapa de pozos petroleros de Bolivia"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdhye.Pozos"
    title: "Ítem archivado en Archive.org (geobolivia_mdhye.Pozos)"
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
      es: "Pozos petroleros"
    alt_label:
      - "mdhye:Pozos"
      - "geobolivia_mdhye.Pozos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdhye.Pozos/mdhye:Pozos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2651
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Pozos petroleros

Mapa de pozos petroleros de Bolivia

## Ficha técnica

- **Capa original:** `mdhye:Pozos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdhye.Pozos`](https://archive.org/details/geobolivia_mdhye.Pozos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdhye.Pozos) (`https://archive.org/details/geobolivia_mdhye.Pozos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
