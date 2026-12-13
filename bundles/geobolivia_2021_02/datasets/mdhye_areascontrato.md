---
type: "Dataset"
title: "Areas de Contrato"
description: "Mapa de Areas de contrato"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdhye.AreasContrato"
    title: "Ítem archivado en Archive.org (mdhye.AreasContrato)"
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
      es: "Areas de Contrato"
    alt_label:
      - "mdhye:AreasContrato"
      - "mdhye.AreasContrato"
  distributions:
    - ref: "https://archive.org/download/mdhye.AreasContrato/mdhye:AreasContrato.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6876
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas de Contrato

Mapa de Areas de contrato

## Ficha técnica

- **Capa original:** `mdhye:AreasContrato`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdhye.AreasContrato`](https://archive.org/details/mdhye.AreasContrato)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdhye.AreasContrato) (`https://archive.org/details/mdhye.AreasContrato`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
