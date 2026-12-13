---
type: "Dataset"
title: "chukuta_online_2025"
description: "Capa vectorial chukuta_online:chukuta_online_2025 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/chukuta_online_chukuta_online_2025/metadata.json"
    title: "Metadatos de chukuta_online:chukuta_online_2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/chukuta_online_chukuta_online_2025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "chukuta_online_2025"
    alt_label:
      - "chukuta_online:chukuta_online_2025"
      - "geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4957
      sha256: "77c57706b27e44f5c933a510e05b9d3daa829ac769d367791bd67a8eb2bfa1b3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15921
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18890
      sha256: "decd6f31eeb6eeb6ff9d4c8382880092bf9aa5f56adc7cab1cbec9fd8e3d4140"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/chukuta_online_chukuta_online_2025/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/chukuta_online_chukuta_online_2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/chukuta_online_chukuta_online_2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165731, -16.572019, -68.077833, -16.469082]
---

# chukuta_online_2025

Capa vectorial chukuta_online:chukuta_online_2025 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `chukuta_online:chukuta_online_2025`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025`](https://archive.org/details/geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-68.165731, -16.572019, -68.077833, -16.469082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/chukuta_online_chukuta_online_2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_chukuta_online_chukuta_online_2025`).
[^metadata]: Metadatos de chukuta_online:chukuta_online_2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/chukuta_online_chukuta_online_2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/chukuta_online_chukuta_online_2025/datapackage.json`).
