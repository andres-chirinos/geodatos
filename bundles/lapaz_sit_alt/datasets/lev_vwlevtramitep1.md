---
type: "Dataset"
title: "vwlevtramitep1"
description: "Capa vectorial lev:vwlevtramitep1 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep1/metadata.json"
    title: "Metadatos de lev:vwlevtramitep1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwlevtramitep1"
    alt_label:
      - "lev:vwlevtramitep1"
      - "geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4318533
      sha256: "3884ca83183afb8cc4ea85809ca0b0723c46768e09314101cd63c7155533c1e4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30854325
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88469
      sha256: "d3895e6be5c82aace773a5cf0c8060f43d24658d309c504481c97e848014c7dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-159.232125, -85.527004, -68.011204, -16.418712]
---

# vwlevtramitep1

Capa vectorial lev:vwlevtramitep1 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:vwlevtramitep1`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 43767
- **Extensión WGS84:** `[-159.232125, -85.527004, -68.011204, -16.418712]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep1`).
[^metadata]: Metadatos de lev:vwlevtramitep1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep1/datapackage.json`).
