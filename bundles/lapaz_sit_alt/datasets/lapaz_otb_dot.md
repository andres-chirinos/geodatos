---
type: "Dataset"
title: "Organizaciones Territorial de Base 2013 - DOT"
description: "OTBs validadas por la Dirección de Ordenamiento Territorial, según estado."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_dot/metadata.json"
    title: "Metadatos de lapaz:otb_dot en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_dot/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Organizaciones Territorial de Base 2013 - DOT"
    alt_label:
      - "lapaz:otb_dot"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 402384
      sha256: "0724cadbf3a3859b11e59406c84f5ffabf06949f930d7a954fb8426be02db930"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1366058
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 278768
      sha256: "3a52cc64929b3500cf9a5b20bba84f525cb9ab7f1d63c052da14f7cd2b429127"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_dot/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_dot/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_dot/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.01973, -16.42464]
---

# Organizaciones Territorial de Base 2013 - DOT

OTBs validadas por la Dirección de Ordenamiento Territorial, según estado.

## Ficha técnica

- **Capa original:** `lapaz:otb_dot`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 611
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_dot/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_dot`).
[^metadata]: Metadatos de lapaz:otb_dot en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_dot/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_dot/datapackage.json`).
