---
type: "Dataset"
title: "Levantamiento tramite"
description: "Capa vectorial lev:vwlevtramitep2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep2/metadata.json"
    title: "Metadatos de lev:vwlevtramitep2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamiento tramite"
    alt_label:
      - "lev:vwlevtramitep2"
      - "geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 174646
      sha256: "961cff06c6c90d894e225c60db0b975d1a9fa87743bd20adb05bca1bf2e34055"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1061929
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100731
      sha256: "e974b8c40ebea513158f4d755c269c6900f2d2e2fcb9147fe9ef425170b60f5e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170997, -16.638982, -68.011204, -16.430159]
---

# Levantamiento tramite

Capa vectorial lev:vwlevtramitep2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:vwlevtramitep2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1203
- **Extensión WGS84:** `[-68.170997, -16.638982, -68.011204, -16.430159]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep2`).
[^metadata]: Metadatos de lev:vwlevtramitep2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep2/datapackage.json`).
