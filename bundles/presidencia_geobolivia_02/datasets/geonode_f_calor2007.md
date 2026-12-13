---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT_ 2007"
description: "Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2007, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios foresta…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2007/metadata.json"
    title: "Metadatos de geonode:f_calor2007 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2007/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de focos de calor en Bolivia - ABT_ 2007"
    alt_label:
      - "geonode:f_calor2007"
      - "geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4384617
      sha256: "5a6bbc01d18a9abd7173ef09fa9a659a4a300e99160c3266099bb23aa55da4a6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62774701
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3482786
      sha256: "de6f2e66e255488beb9d0aea02e09c88acd7d68e23e725bc7e77089354958bd2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2007/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2007/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2007/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.568, -22.86, -57.47, -9.65]
---

# Monitoreo de focos de calor en Bolivia - ABT_ 2007

Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2007, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2007.

## Ficha técnica

- **Capa original:** `geonode:f_calor2007`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 118368
- **Extensión WGS84:** `[-69.568, -22.86, -57.47, -9.65]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2007/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2007`).
[^metadata]: Metadatos de geonode:f_calor2007 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2007/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2007/datapackage.json`).
