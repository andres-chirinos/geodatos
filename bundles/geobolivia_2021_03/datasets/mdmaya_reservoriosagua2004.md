---
type: "Dataset"
title: "Reservorios Agua 2004"
description: "Localización de reservorios de agua a nivel nacional (2004)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.ReservoriosAgua2004"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.ReservoriosAgua2004)"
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
      es: "Reservorios Agua 2004"
    alt_label:
      - "mdmaya:ReservoriosAgua2004"
      - "geobolivia_mdmaya.ReservoriosAgua2004"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.ReservoriosAgua2004/mdmaya:ReservoriosAgua2004.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 201752
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Reservorios Agua 2004

Localización de reservorios de agua a nivel nacional (2004)

## Ficha técnica

- **Capa original:** `mdmaya:ReservoriosAgua2004`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.ReservoriosAgua2004`](https://archive.org/details/geobolivia_mdmaya.ReservoriosAgua2004)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.ReservoriosAgua2004) (`https://archive.org/details/geobolivia_mdmaya.ReservoriosAgua2004`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
