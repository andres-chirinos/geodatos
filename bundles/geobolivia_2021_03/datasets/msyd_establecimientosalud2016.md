---
type: "Dataset"
title: "Establecimientos de Salud 2016"
description: "Localizada los establecimientos de salud en todo el territorio boliviano. Elaborado por el Ministerio de Salud con datos actualizados al año 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/msyd.establecimientosalud2016"
    title: "Ítem archivado en Archive.org (msyd.establecimientosalud2016)"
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
      es: "Establecimientos de Salud 2016"
    alt_label:
      - "msyd:establecimientosalud2016"
      - "msyd.establecimientosalud2016"
  distributions:
    - ref: "https://archive.org/download/msyd.establecimientosalud2016/msyd:establecimientosalud2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1854890
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Establecimientos de Salud 2016

Localizada los establecimientos de salud en todo el territorio boliviano. Elaborado por el Ministerio de Salud con datos actualizados al año 2016.

## Ficha técnica

- **Capa original:** `msyd:establecimientosalud2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`msyd.establecimientosalud2016`](https://archive.org/details/msyd.establecimientosalud2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (msyd.establecimientosalud2016) (`https://archive.org/details/msyd.establecimientosalud2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
