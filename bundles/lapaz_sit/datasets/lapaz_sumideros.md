---
type: "Dataset"
title: "Sumideros"
description: "Sumideros Dirección de Mantenimiento"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_sumideros"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_sumideros)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_sumideros/metadata.json"
    title: "Metadatos de lapaz:sumideros en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_sumideros/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sumideros"
    alt_label:
      - "lapaz:sumideros"
      - "geodatosbolivia_lapaz_sit_lapaz_sumideros"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_sumideros/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 347785
      sha256: "01103e0fff74f21cde2a312d11185b562b8f7029ffe527c6fb335c48733364a3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_sumideros/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5014400
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_sumideros/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 116049
      sha256: "2b744a346b702828c7a8b7de3c5789c609339e31e0eb9cf9f6ff197bf8ebfde9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_sumideros/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_sumideros/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_sumideros/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.158019, -16.557839, -68.023657, -16.459953]
---

# Sumideros

Sumideros Dirección de Mantenimiento

## Ficha técnica

- **Capa original:** `lapaz:sumideros`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_sumideros`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_sumideros)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.158019, -16.557839, -68.023657, -16.459953]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_sumideros/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_sumideros) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_sumideros`).
[^metadata]: Metadatos de lapaz:sumideros en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_sumideros/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_sumideros/datapackage.json`).
