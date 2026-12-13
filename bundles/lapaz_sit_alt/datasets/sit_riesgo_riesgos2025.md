---
type: "Dataset"
title: "Riesgo por deslizamiento 2025"
description: "Mapa de riesgo por delizamiento zonas urbana y de expansion, PRAV R.E. No. 1050/2025"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025/metadata.json"
    title: "Metadatos de sit:riesgo_riesgos2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo por deslizamiento 2025"
    alt_label:
      - "sit:riesgo_riesgos2025"
      - "geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25827772
      sha256: "a9a0b6d9a1e7f67aa27edc69f00a60bece6c7fcb50d203465f1faa461081f68c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90024332
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6824897
      sha256: "0c58044d1a1664aaf203e89209505935e6ac408f999783597d40b2b526863f4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.172659, -16.616911, -67.971996, -16.387745]
---

# Riesgo por deslizamiento 2025

Mapa de riesgo por delizamiento zonas urbana y de expansion, PRAV R.E.  No. 1050/2025

## Ficha técnica

- **Capa original:** `sit:riesgo_riesgos2025`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 20916
- **Extensión WGS84:** `[-68.172659, -16.616911, -67.971996, -16.387745]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025`).
[^metadata]: Metadatos de sit:riesgo_riesgos2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025/datapackage.json`).
