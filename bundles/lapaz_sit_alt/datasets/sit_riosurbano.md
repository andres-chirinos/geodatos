---
type: "Dataset"
title: "Rios urbano"
description: "Rios del área urbana del Municipio de La Paz, fuente SMRGV 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riosurbano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riosurbano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosurbano/metadata.json"
    title: "Metadatos de sit:riosurbano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosurbano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rios urbano"
    alt_label:
      - "sit:riosurbano"
      - "geodatosbolivia_lapaz_sit_alt_sit_riosurbano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riosurbano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1990181
      sha256: "e5c35af8a31fbbe402ed8c2ce4e6269a829a9993a839652d2050658d2fae97b9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riosurbano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4251319
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riosurbano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 277900
      sha256: "6d5f58490accd1acc02ea7bacf3ead6b1465fd1a5d0c3722eae6a76e91e707df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosurbano/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosurbano/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosurbano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17035, -16.618346, -67.936657, -16.308441]
---

# Rios urbano

Rios del área urbana del Municipio de La Paz, fuente SMRGV 2025

## Ficha técnica

- **Capa original:** `sit:riosurbano`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riosurbano`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riosurbano)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1860
- **Extensión WGS84:** `[-68.17035, -16.618346, -67.936657, -16.308441]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosurbano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riosurbano) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riosurbano`).
[^metadata]: Metadatos de sit:riosurbano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosurbano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riosurbano/datapackage.json`).
