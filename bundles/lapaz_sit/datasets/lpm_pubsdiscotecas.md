---
type: "Dataset"
title: "Pubs y Discotecas"
description: "Capa vectorial lpm:pubsdiscotecas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_pubsdiscotecas/metadata.json"
    title: "Metadatos de lpm:pubsdiscotecas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_pubsdiscotecas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pubs y Discotecas"
    alt_label:
      - "lpm:pubsdiscotecas"
      - "geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3567
      sha256: "0203f9f740d21e425c8bcd71c3dfbd2d2ad7222e8df3f0acf89caff362bd8ea1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3228
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19740
      sha256: "ad9e76a704e8c6158243256c84740a2c22eb420bb1f26bb2ed09239219bee414"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_pubsdiscotecas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_pubsdiscotecas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_pubsdiscotecas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.138949, -16.517435, -68.127816, -16.49341]
---

# Pubs y Discotecas

Capa vectorial lpm:pubsdiscotecas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lpm:pubsdiscotecas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.138949, -16.517435, -68.127816, -16.49341]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_pubsdiscotecas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_pubsdiscotecas`).
[^metadata]: Metadatos de lpm:pubsdiscotecas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_pubsdiscotecas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_pubsdiscotecas/datapackage.json`).
