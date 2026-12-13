---
type: "Dataset"
title: "Drenaje Urbano 2026"
description: "Mapa de Drenaje del Área Urbana del Municipio de La Paz 2026, escala 1:20.000, R.E. 0226/2026, SMRGV"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_urbano/metadata.json"
    title: "Metadatos de sit:drenaje_urbano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_urbano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Drenaje Urbano 2026"
    alt_label:
      - "sit:drenaje_urbano"
      - "geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1880609
      sha256: "d47ce18c793383c05d515ac62c64446241bc59d0c67bc0b6bfeb45449a455bba"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4403900
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 363522
      sha256: "14b295c0a2fb9ae7b96d22ede835c92b3d69ca491e56eb2db5b830e6772c2877"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_urbano/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_urbano/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_urbano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17035, -16.618346, -67.936657, -16.31443]
---

# Drenaje Urbano 2026

Mapa de Drenaje del Área Urbana del Municipio de La Paz 2026, escala 1:20.000, R.E. 0226/2026, SMRGV

## Ficha técnica

- **Capa original:** `sit:drenaje_urbano`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2138
- **Extensión WGS84:** `[-68.17035, -16.618346, -67.936657, -16.31443]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_urbano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_urbano`).
[^metadata]: Metadatos de sit:drenaje_urbano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_urbano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_urbano/datapackage.json`).
