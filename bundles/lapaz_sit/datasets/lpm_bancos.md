---
type: "Dataset"
title: "Bancos"
description: "Agencia La Paz Maravillosa, Bancos"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_bancos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_bancos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_bancos/metadata.json"
    title: "Metadatos de lpm:bancos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_bancos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bancos"
    alt_label:
      - "lpm:bancos"
      - "geodatosbolivia_lapaz_sit_lpm_bancos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_bancos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11555
      sha256: "08c7782e95e8a3080a3040eeb23184a7959047643e37aa2dd89cbafa4ba60721"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_bancos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45542
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_bancos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20822
      sha256: "d24cb9bcf1b217c8b9acaae3ac5d9f136a10b1c7c909e0895a544f50ae1a8224"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_bancos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_bancos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_bancos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152492, -16.54516, -68.046376, -16.477687]
---

# Bancos

Agencia La Paz Maravillosa, Bancos

## Ficha técnica

- **Capa original:** `lpm:bancos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_bancos`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_bancos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-68.152492, -16.54516, -68.046376, -16.477687]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_bancos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_bancos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_bancos`).
[^metadata]: Metadatos de lpm:bancos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_bancos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_bancos/datapackage.json`).
