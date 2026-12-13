---
type: "Dataset"
title: "Red de Agua Potable - EPSAS"
description: "Red de agua potable, actualizada al 2022, información remitida por SIREMU en 2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_aguapotable_epsas/metadata.json"
    title: "Metadatos de lapaz:red_aguapotable_epsas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_aguapotable_epsas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Agua Potable - EPSAS"
    alt_label:
      - "lapaz:red_aguapotable_epsas"
      - "geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 310088
      sha256: "ecafb83cc98780d090e188702c1020f09a74db6fc1a0f03a6e63a76fd50bb6d6"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1343748
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 162950
      sha256: "ccf779fed60a8b57ebbdce986bdc202f8d7e07703396e4d309a48bafd14c076b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_aguapotable_epsas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_aguapotable_epsas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_aguapotable_epsas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17046, -16.599976, -68.027102, -16.436141]
---

# Red de Agua Potable - EPSAS

Red de agua potable, actualizada al 2022, información remitida por SIREMU en 2025

## Ficha técnica

- **Capa original:** `lapaz:red_aguapotable_epsas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.17046, -16.599976, -68.027102, -16.436141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_aguapotable_epsas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_aguapotable_epsas`).
[^metadata]: Metadatos de lapaz:red_aguapotable_epsas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_aguapotable_epsas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_aguapotable_epsas/datapackage.json`).
