---
type: "Dataset"
title: "TblPredio"
description: "Capa vectorial lapaz:TblPredio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblpredio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_tblpredio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblpredio/metadata.json"
    title: "Metadatos de lapaz:TblPredio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblpredio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TblPredio"
    alt_label:
      - "lapaz:TblPredio"
      - "geodatosbolivia_lapaz_sit_lapaz_tblpredio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblpredio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 707870
      sha256: "d1a34fc24a48359b7ca6b2f45ecc762c2aaa1bb59255d01d6c23971af91fa918"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblpredio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10350261
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblpredio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 139169
      sha256: "cee8ebfb042235f84ecedf859214b8066fccd68fd2e1b5442aa489a0e572e212"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblpredio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblpredio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblpredio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.138827, -16.537104, -68.084221, -16.493923]
---

# TblPredio

Capa vectorial lapaz:TblPredio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:TblPredio`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_tblpredio`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblpredio)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.138827, -16.537104, -68.084221, -16.493923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblpredio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_tblpredio) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblpredio`).
[^metadata]: Metadatos de lapaz:TblPredio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblpredio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblpredio/datapackage.json`).
