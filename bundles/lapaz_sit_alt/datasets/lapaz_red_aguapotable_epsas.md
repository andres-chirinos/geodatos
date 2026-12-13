---
type: "Dataset"
title: "Red de Agua Potable - EPSAS"
description: "Red de agua potable, actualizada al 2022, información remitida por SIREMU en 2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_aguapotable_epsas/metadata.json"
    title: "Metadatos de lapaz:red_aguapotable_epsas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_aguapotable_epsas/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3676711
      sha256: "049105eeed39555f01e7cb044bdee62a0a0404f2d5ab0e61270230eec5993db0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16159229
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1489495
      sha256: "557aad41d0bb5c328cecb1896de920eb36f03ba493b7bfa2b341d67faeeb6aca"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_aguapotable_epsas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_aguapotable_epsas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_aguapotable_epsas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.174855, -16.626532, -68.016841, -16.406808]
---

# Red de Agua Potable - EPSAS

Red de agua potable, actualizada al 2022, información remitida por SIREMU en 2025

## Ficha técnica

- **Capa original:** `lapaz:red_aguapotable_epsas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 57323
- **Extensión WGS84:** `[-68.174855, -16.626532, -68.016841, -16.406808]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_aguapotable_epsas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_aguapotable_epsas`).
[^metadata]: Metadatos de lapaz:red_aguapotable_epsas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_aguapotable_epsas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_aguapotable_epsas/datapackage.json`).
