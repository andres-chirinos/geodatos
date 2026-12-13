---
type: "Dataset"
title: "Precipitación media anual"
description: "Mapa de la distribución de precipitaciones media anuales - SENAMHI"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_senamhi.pcpn_anual_71_00"
    title: "Ítem archivado en Archive.org (geobolivia_senamhi.pcpn_anual_71_00)"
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
      es: "Precipitación media anual"
    alt_label:
      - "senamhi:pcpn_anual_71_00"
      - "geobolivia_senamhi.pcpn_anual_71_00"
  distributions:
    - ref: "https://archive.org/download/geobolivia_senamhi.pcpn_anual_71_00/senamhi:pcpn_anual_71_00.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 745594
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Precipitación media anual

Mapa de la distribución de precipitaciones media anuales - SENAMHI

## Ficha técnica

- **Capa original:** `senamhi:pcpn_anual_71_00`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_senamhi.pcpn_anual_71_00`](https://archive.org/details/geobolivia_senamhi.pcpn_anual_71_00)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_senamhi.pcpn_anual_71_00) (`https://archive.org/details/geobolivia_senamhi.pcpn_anual_71_00`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
