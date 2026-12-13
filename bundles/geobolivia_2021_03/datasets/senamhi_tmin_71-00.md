---
type: "Dataset"
title: "Temperatura minima media anual"
description: "Información nacional de isotermas de la minima media anual - 2014 SENAMHI"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_senamhi.Tmin_71-00"
    title: "Ítem archivado en Archive.org (geobolivia_senamhi.Tmin_71-00)"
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
      es: "Temperatura minima media anual"
    alt_label:
      - "senamhi:Tmin_71-00"
      - "geobolivia_senamhi.Tmin_71-00"
  distributions:
    - ref: "https://archive.org/download/geobolivia_senamhi.Tmin_71-00/senamhi:Tmin_71-00.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1673803
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Temperatura minima media anual

Información nacional de isotermas de la minima media anual - 2014 SENAMHI

## Ficha técnica

- **Capa original:** `senamhi:Tmin_71-00`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_senamhi.Tmin_71-00`](https://archive.org/details/geobolivia_senamhi.Tmin_71-00)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_senamhi.Tmin_71-00) (`https://archive.org/details/geobolivia_senamhi.Tmin_71-00`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
