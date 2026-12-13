---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT_ 2012"
description: "Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2012, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios foresta…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2012/metadata.json"
    title: "Metadatos de geonode:f_calor2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de focos de calor en Bolivia - ABT_ 2012"
    alt_label:
      - "geonode:f_calor2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3684187
      sha256: "2e184efea9be93324c907f3cf715dd37056a59e903797bcee753ab424d0bf638"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57292268
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1873708
      sha256: "5841939faf19d56be391e25eeae6b1bbdf0a02b4726a9bbb4e5d66601a2f7ead"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.72, -22.851667, -57.504, -9.67]
---

# Monitoreo de focos de calor en Bolivia - ABT_ 2012

Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2012, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2012.

## Ficha técnica

- **Capa original:** `geonode:f_calor2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 111084
- **Extensión WGS84:** `[-69.72, -22.851667, -57.504, -9.67]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2012`).
[^metadata]: Metadatos de geonode:f_calor2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2012/datapackage.json`).
