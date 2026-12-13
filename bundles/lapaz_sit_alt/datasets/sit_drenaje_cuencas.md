---
type: "Dataset"
title: "Drenaje Cuendas 2026"
description: "Mapa de Drenaje del Área Urbana del Municipio de La Paz 2026, R.E. 0226/2026, SMRGV."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_cuencas/metadata.json"
    title: "Metadatos de sit:drenaje_cuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_cuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Drenaje Cuendas 2026"
    alt_label:
      - "sit:drenaje_cuencas"
      - "geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60139
      sha256: "e69ab89782fe0ec9d98bf46c9b02b26900de33bb5c34140c6686b547dc80d02e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 187284
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 64746
      sha256: "8a846517a64ba8e517ae573d3eb68d325e65413e1fdb6ac6de967f055eca175a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_cuencas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_cuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_cuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.185329, -16.621556, -67.935628, -16.301288]
---

# Drenaje Cuendas 2026

Mapa de Drenaje del Área Urbana del Municipio de La Paz 2026, R.E. 0226/2026, SMRGV.

## Ficha técnica

- **Capa original:** `sit:drenaje_cuencas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.185329, -16.621556, -67.935628, -16.301288]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_cuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_cuencas`).
[^metadata]: Metadatos de sit:drenaje_cuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_cuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_cuencas/datapackage.json`).
