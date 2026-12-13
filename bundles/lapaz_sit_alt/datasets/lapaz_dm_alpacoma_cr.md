---
type: "Dataset"
title: "Cobertura Radio Alpacoma"
description: "Direccion de Mantenimiento, cobertura de radio Alpacoma"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_alpacoma_cr/metadata.json"
    title: "Metadatos de lapaz:dm_alpacoma_cr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_alpacoma_cr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura Radio Alpacoma"
    alt_label:
      - "lapaz:dm_alpacoma_cr"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96191
      sha256: "c4ce19f7568cb5cb37172a4d59d63e28bf15b3c12721bd97eb3a4244f832e3d2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 531424
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135058
      sha256: "0f1421ea3d8ef2c968327d5a3c8c4e0f211111d210a834bb7c6cac009325ec36"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_alpacoma_cr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_alpacoma_cr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_alpacoma_cr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.282842, -16.662212, -68.005524, -16.394563]
---

# Cobertura Radio Alpacoma

Direccion de Mantenimiento, cobertura de radio Alpacoma

## Ficha técnica

- **Capa original:** `lapaz:dm_alpacoma_cr`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 649
- **Extensión WGS84:** `[-68.282842, -16.662212, -68.005524, -16.394563]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_alpacoma_cr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_alpacoma_cr`).
[^metadata]: Metadatos de lapaz:dm_alpacoma_cr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_alpacoma_cr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_alpacoma_cr/datapackage.json`).
