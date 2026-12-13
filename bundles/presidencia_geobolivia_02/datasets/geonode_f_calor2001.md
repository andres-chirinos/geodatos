---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT_ 2001"
description: "Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2001, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios foresta…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2001/metadata.json"
    title: "Metadatos de geonode:f_calor2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de focos de calor en Bolivia - ABT_ 2001"
    alt_label:
      - "geonode:f_calor2001"
      - "geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1147862
      sha256: "386bbcde8262f76421fc1a8081d10783f616d43f714e819c076230eb536faea9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13274786
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 558071
      sha256: "bd091de3a7db76d0daf015a8dfa5fb2113e3eb862f41e699fefc6cccec858691"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2001/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.633333, -22.86, -57.541667, -9.641]
---

# Monitoreo de focos de calor en Bolivia - ABT_ 2001

Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2001, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2001.

## Ficha técnica

- **Capa original:** `geonode:f_calor2001`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25173
- **Extensión WGS84:** `[-69.633333, -22.86, -57.541667, -9.641]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2001`).
[^metadata]: Metadatos de geonode:f_calor2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2001/datapackage.json`).
