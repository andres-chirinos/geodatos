---
type: "Dataset"
title: "Puntos de Monitoreo SAT (Sistema de Alerta Temprana) y repetidoras"
description: "Distribucion de los puntos de minitoreo del Sistema de Alerta Temprana y sus estaciones repetidoras dentro del municipio de La Paz"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.SAT"
    title: "Ítem archivado en Archive.org (geobolivia_ird.SAT)"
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
      es: "Puntos de Monitoreo SAT (Sistema de Alerta Temprana) y repetidoras"
    alt_label:
      - "ird:SAT"
      - "geobolivia_ird.SAT"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.SAT/ird:SAT.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12375
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puntos de Monitoreo SAT (Sistema de Alerta Temprana) y repetidoras

Distribucion de los puntos de minitoreo del Sistema de Alerta Temprana y sus estaciones repetidoras dentro del municipio de La Paz

## Ficha técnica

- **Capa original:** `ird:SAT`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.SAT`](https://archive.org/details/geobolivia_ird.SAT)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.SAT) (`https://archive.org/details/geobolivia_ird.SAT`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
