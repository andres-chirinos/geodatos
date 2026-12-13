---
type: "Dataset"
title: "Vulnerabilidades por deslizamiento 2025"
description: "Mapa de vulnerabilidad por deslizamiento PRAV R.E. No. 1050/2025."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_vulnerabilidad2025/metadata.json"
    title: "Metadatos de sit:riesgo_vulnerabilidad2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_vulnerabilidad2025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidades por deslizamiento 2025"
    alt_label:
      - "sit:riesgo_vulnerabilidad2025"
      - "geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8610473
      sha256: "9970b34a722ac0546432044bd5c09d7881c806adedcdc669127eedbe822f20ae"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31629478
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2437201
      sha256: "b17ccbbf3be9020a1d3c575e0ccd9c6abd083ce0a42e7a048fbcc834af1ea700"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_vulnerabilidad2025/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_vulnerabilidad2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_vulnerabilidad2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.172659, -16.616911, -67.971996, -16.387745]
---

# Vulnerabilidades por deslizamiento 2025

Mapa de vulnerabilidad por deslizamiento PRAV R.E. No. 1050/2025.

## Ficha técnica

- **Capa original:** `sit:riesgo_vulnerabilidad2025`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5281
- **Extensión WGS84:** `[-68.172659, -16.616911, -67.971996, -16.387745]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_vulnerabilidad2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_vulnerabilidad2025`).
[^metadata]: Metadatos de sit:riesgo_vulnerabilidad2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_vulnerabilidad2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_vulnerabilidad2025/datapackage.json`).
