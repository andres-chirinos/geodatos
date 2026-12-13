---
type: "Dataset"
title: "Luminarias"
description: "Base de datos de luminarias administrado por al Unidad de Servicios Electricos"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_luminarias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_luminarias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_luminarias/metadata.json"
    title: "Metadatos de lapaz:luminarias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_luminarias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luminarias"
    alt_label:
      - "lapaz:luminarias"
      - "geodatosbolivia_lapaz_sit_lapaz_luminarias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_luminarias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 258971
      sha256: "bb0efb4e04899fbbd4a258d3c0415a5011bdf01e1a13045052e63a38d7ae7e7c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_luminarias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3079751
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_luminarias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101610
      sha256: "112df56ef0fec1b436f699d6121e6970f6f79e986b70d6ed2fa1c059531454dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_luminarias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_luminarias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_luminarias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16738, -16.599463, -68.003324, -16.046883]
---

# Luminarias

Base de datos de luminarias administrado por al Unidad de Servicios Electricos

## Ficha técnica

- **Capa original:** `lapaz:luminarias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_luminarias`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_luminarias)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.16738, -16.599463, -68.003324, -16.046883]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_luminarias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_luminarias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_luminarias`).
[^metadata]: Metadatos de lapaz:luminarias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_luminarias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_luminarias/datapackage.json`).
