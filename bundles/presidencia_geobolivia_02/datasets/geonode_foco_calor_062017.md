---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia - ABT_ 2017"
description: "Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional hasta junio del 2017, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios fores…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_calor_062017/metadata.json"
    title: "Metadatos de geonode:foco_calor_062017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_calor_062017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia - ABT_ 2017"
    alt_label:
      - "geonode:foco_calor_062017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1064507
      sha256: "929e7de99978765d8bbdef9658329fe80a4fa7dd57dbacfabb28443d64b80625"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24648507
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 449197
      sha256: "7b1873952de8bdf5c43f2a0a7267a103480a9d1a281fe942397f2235708af496"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_calor_062017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_calor_062017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_calor_062017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.546, -22.74, -57.53, -9.82621]
---

# Monitoreo de Focos de Calor en Bolivia - ABT_ 2017

Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional hasta junio del 2017, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2017.

## Ficha técnica

- **Capa original:** `geonode:foco_calor_062017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53752
- **Extensión WGS84:** `[-69.546, -22.74, -57.53, -9.82621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_calor_062017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_foco_calor_062017`).
[^metadata]: Metadatos de geonode:foco_calor_062017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_calor_062017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_calor_062017/datapackage.json`).
