---
type: "Dataset"
title: "Zonas Censales 2024"
description: "Zonas Censales del Municipio de La Paz, Instituto Nacional de Estadísticas INE, 2024"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonascensales2024/metadata.json"
    title: "Metadatos de lapaz:zonascensales2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonascensales2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Censales 2024"
    alt_label:
      - "lapaz:zonascensales2024"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 453169
      sha256: "0a88341e14f99a6bd7040bdec44ba6d7f1d08e647835673ee6e283adb0a5bcd4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1619335
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 238075
      sha256: "8cd4a1c4f8c02a47b2a7e32ff96044f1ff380f8563007a5c827dfc20f71f102d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonascensales2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonascensales2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonascensales2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171096, -16.609077, -67.99232, -16.421209]
---

# Zonas Censales 2024

Zonas Censales del Municipio de La Paz, Instituto Nacional de Estadísticas INE, 2024

## Ficha técnica

- **Capa original:** `lapaz:zonascensales2024`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 479
- **Extensión WGS84:** `[-68.171096, -16.609077, -67.99232, -16.421209]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonascensales2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zonascensales2024`).
[^metadata]: Metadatos de lapaz:zonascensales2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonascensales2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonascensales2024/datapackage.json`).
