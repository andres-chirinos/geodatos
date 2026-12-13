---
type: "Dataset"
title: "Quemas San Juan"
description: "Capa vectorial lapaz:quemassanjuan de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan/metadata.json"
    title: "Metadatos de lapaz:quemassanjuan en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Quemas San Juan"
    alt_label:
      - "lapaz:quemassanjuan"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16363
      sha256: "3772a07d59779f5bc4bc7ec792a2bf819df6e25a15c2b697a283527784d51aac"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95543
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37220
      sha256: "13cbe333754b2d0e5c551f4ce1d6cc113185a66af721bdaa61f9c8cf9cfafab8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.160817, -16.608647, -68.041693, -16.444779]
---

# Quemas San Juan

Capa vectorial lapaz:quemassanjuan de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:quemassanjuan`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 299
- **Extensión WGS84:** `[-68.160817, -16.608647, -68.041693, -16.444779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan`).
[^metadata]: Metadatos de lapaz:quemassanjuan en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan/datapackage.json`).
