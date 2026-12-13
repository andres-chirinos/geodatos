---
type: "Dataset"
title: "Area de inundación Ciudad de Riberalta 14/02/2014"
description: "Identificación de las áreas de inundación de la Ciudad de Riberalta mediante productos remotos de TSX (Apertuta Sintétita)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/onu.Flood_Water_TSX_20140214_Riberalta"
    title: "Ítem archivado en Archive.org (onu.Flood_Water_TSX_20140214_Riberalta)"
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
      es: "Area de inundación Ciudad de Riberalta 14/02/2014"
    alt_label:
      - "onu:Flood_Water_TSX_20140214_Riberalta"
      - "onu.Flood_Water_TSX_20140214_Riberalta"
  distributions:
    - ref: "https://archive.org/download/onu.Flood_Water_TSX_20140214_Riberalta/onu:Flood_Water_TSX_20140214_Riberalta.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14385944
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Area de inundación Ciudad de Riberalta 14/02/2014

Identificación de las áreas de inundación de la Ciudad de Riberalta mediante productos remotos de TSX (Apertuta Sintétita)

## Ficha técnica

- **Capa original:** `onu:Flood_Water_TSX_20140214_Riberalta`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`onu.Flood_Water_TSX_20140214_Riberalta`](https://archive.org/details/onu.Flood_Water_TSX_20140214_Riberalta)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (onu.Flood_Water_TSX_20140214_Riberalta) (`https://archive.org/details/onu.Flood_Water_TSX_20140214_Riberalta`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
