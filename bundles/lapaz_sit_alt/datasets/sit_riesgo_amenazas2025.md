---
type: "Dataset"
title: "Amenaza por deslizamiento 2025"
description: "Mapa de amenaza por deslizamiento 2025, PRAV, R.E. No. 1050/2025."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_amenazas2025/metadata.json"
    title: "Metadatos de sit:riesgo_amenazas2025 en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza por deslizamiento 2025"
    alt_label:
      - "sit:riesgo_amenazas2025"
      - "geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 180773782
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 382985570
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-68.266516, -16.668154, -67.615363, -15.489592]
---

# Amenaza por deslizamiento 2025

Mapa de amenaza por deslizamiento 2025, PRAV, R.E. No. 1050/2025.

## Ficha técnica

- **Capa original:** `sit:riesgo_amenazas2025`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.266516, -16.668154, -67.615363, -15.489592]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_amenazas2025`).
[^metadata]: Metadatos de sit:riesgo_amenazas2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_amenazas2025/metadata.json`).
