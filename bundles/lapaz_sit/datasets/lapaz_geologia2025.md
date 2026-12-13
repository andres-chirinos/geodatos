---
type: "Dataset"
title: "Mapa Geológico 2025"
description: "Mapa Geológico 2025, escalas 1:2500 urbano y 1:30000 rural, fuente SMRGV."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_geologia2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_geologia2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_geologia2025/metadata.json"
    title: "Metadatos de lapaz:geologia2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_geologia2025/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_lapaz_geologia2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_geologia2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7251968
      sha256: "0a1a5201575fe7fbda793f151974113bb25816dff4eb58e3da0cbd7981397251"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_geologia2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18399507
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_geologia2025/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1062504
      sha256: "28c663098771d59587d82528092b3d122b984849e579c2dc4f5d4760f27836ec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_geologia2025/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_geologia2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_geologia2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.253545, -16.667724, -67.622131, -15.587997]
---

# Mapa Geológico 2025

Mapa Geológico 2025, escalas 1:2500 urbano y 1:30000 rural, fuente SMRGV.

## Ficha técnica

- **Capa original:** `lapaz:geologia2025`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_geologia2025`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_geologia2025)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.253545, -16.667724, -67.622131, -15.587997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_geologia2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_geologia2025) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_geologia2025`).
[^metadata]: Metadatos de lapaz:geologia2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_geologia2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_geologia2025/datapackage.json`).
