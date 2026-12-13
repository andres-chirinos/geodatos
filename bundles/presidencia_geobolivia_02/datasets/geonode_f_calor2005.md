---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT_ 2005"
description: "Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2005, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios foresta…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2005/metadata.json"
    title: "Metadatos de geonode:f_calor2005 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2005/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de focos de calor en Bolivia - ABT_ 2005"
    alt_label:
      - "geonode:f_calor2005"
      - "geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5245777
      sha256: "c54b213cf5b9e66a41c358b62b280b79a2cdfbf3f3e2ea4cd3826d34cfd5d394"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 72279041
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3847438
      sha256: "434f390d88c72beb864972127262f9cb9c0f616b7aea5e0fc71fb628c387f1de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2005/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2005/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2005/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.559, -22.87, -57.577, -9.644]
---

# Monitoreo de focos de calor en Bolivia - ABT_ 2005

Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2005, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2005.

## Ficha técnica

- **Capa original:** `geonode:f_calor2005`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 137199
- **Extensión WGS84:** `[-69.559, -22.87, -57.577, -9.644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2005/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2005`).
[^metadata]: Metadatos de geonode:f_calor2005 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2005/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2005/datapackage.json`).
