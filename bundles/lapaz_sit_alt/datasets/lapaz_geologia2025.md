---
type: "Dataset"
title: "Mapa Geológico 2025"
description: "Mapa Geológico 2025, escalas 1:2500 urbano y 1:30000 rural, fuente SMRGV."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_geologia2025/metadata.json"
    title: "Metadatos de lapaz:geologia2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_geologia2025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Geológico 2025"
    alt_label:
      - "lapaz:geologia2025"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30239593
      sha256: "fdf12fdd93765d4489ad8eb288b4c34ee0a9bcd3901965da164ce90bd57f363e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 111595139
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7255248
      sha256: "05015c4e85cad5b789ea6dcea0f64cd7ea8a45d4c00932e1d27cfeb26704d8d4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_geologia2025/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_geologia2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_geologia2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.668797, -67.622131, -15.495132]
---

# Mapa Geológico 2025

Mapa Geológico 2025, escalas 1:2500 urbano y 1:30000 rural, fuente SMRGV.

## Ficha técnica

- **Capa original:** `lapaz:geologia2025`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 16150
- **Extensión WGS84:** `[-68.261104, -16.668797, -67.622131, -15.495132]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_geologia2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_geologia2025`).
[^metadata]: Metadatos de lapaz:geologia2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_geologia2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_geologia2025/datapackage.json`).
