---
type: "Dataset"
title: "Aire de rio hasta coronamiento"
description: "Capa vectorial sit:ar_airederiohastacor de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_airederiohastacor/metadata.json"
    title: "Metadatos de sit:ar_airederiohastacor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_airederiohastacor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aire de rio hasta coronamiento"
    alt_label:
      - "sit:ar_airederiohastacor"
      - "geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5950515
      sha256: "e32781ddbcf5eeca3906a92c691fe8cb1a5d0ea87e9dee72b48b367c59810d23"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14144685
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 937303
      sha256: "523eda28b06ec12ccfff5b9c6f609707436b0df4c2e474ecaf7a24bf2bde4976"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_airederiohastacor/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_airederiohastacor/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_airederiohastacor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16777, -16.609493, -68.006101, -16.403372]
---

# Aire de rio hasta coronamiento

Capa vectorial sit:ar_airederiohastacor de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ar_airederiohastacor`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3505
- **Extensión WGS84:** `[-68.16777, -16.609493, -68.006101, -16.403372]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_airederiohastacor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_airederiohastacor`).
[^metadata]: Metadatos de sit:ar_airederiohastacor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_airederiohastacor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_airederiohastacor/datapackage.json`).
