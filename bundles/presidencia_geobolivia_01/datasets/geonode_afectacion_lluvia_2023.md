---
type: "Dataset"
title: "Cantidad de Familias afectadas por lluvia el año 2023"
description: "Representa la cantidad de viviendas afectadas por lluvias el año 2023, esta información fue generada por el Viceministerio de Defensa Civil."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_afectacion_lluvia_2023/metadata.json"
    title: "Metadatos de geonode:afectacion_lluvia_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_afectacion_lluvia_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cantidad de Familias afectadas por lluvia el año 2023"
    alt_label:
      - "geonode:afectacion_lluvia_2023"
      - "geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10584100
      sha256: "20bdc4131d0e07f6dfca59b84489979e4039980dfb5d544b3f6d98d35fae2c90"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27794678
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1976177
      sha256: "f5590f248a492e5b88732b7290de1574608c64f44a37fad40945a2e15044ebb0"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_afectacion_lluvia_2023/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_afectacion_lluvia_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_afectacion_lluvia_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cantidad de Familias afectadas por lluvia el año 2023

Representa la cantidad de viviendas afectadas por lluvias el año 2023, esta información fue generada por el Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `geonode:afectacion_lluvia_2023`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_afectacion_lluvia_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_afectacion_lluvia_2023`).
[^metadata]: Metadatos de geonode:afectacion_lluvia_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_afectacion_lluvia_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_afectacion_lluvia_2023/datapackage.json`).
