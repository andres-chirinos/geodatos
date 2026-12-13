---
type: "Dataset"
title: "educacion publica"
description: "Capa vectorial sit:educacionpublica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionpublica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_educacionpublica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionpublica/metadata.json"
    title: "Metadatos de sit:educacionpublica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionpublica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "educacion publica"
    alt_label:
      - "sit:educacionpublica"
      - "geodatosbolivia_lapaz_sit_alt_sit_educacionpublica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionpublica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33406
      sha256: "e1d06522deea3045ca5a28d7cab1f24af11504047be1e2dc3fa7253af9b985b4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionpublica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 142317
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionpublica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27167
      sha256: "721a292fe768eeb30dc84e578f4d6a903a104a0e05b80397ab20dfa2cfed14c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionpublica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionpublica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionpublica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166801, -16.589425, -67.669947, -15.667771]
---

# educacion publica

Capa vectorial sit:educacionpublica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:educacionpublica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_educacionpublica`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionpublica)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 223
- **Extensión WGS84:** `[-68.166801, -16.589425, -67.669947, -15.667771]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionpublica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_educacionpublica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionpublica`).
[^metadata]: Metadatos de sit:educacionpublica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionpublica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionpublica/datapackage.json`).
