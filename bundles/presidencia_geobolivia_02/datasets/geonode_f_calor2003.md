---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT_ 2003"
description: "Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2003, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios foresta…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2003/metadata.json"
    title: "Metadatos de geonode:f_calor2003 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2003/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de focos de calor en Bolivia - ABT_ 2003"
    alt_label:
      - "geonode:f_calor2003"
      - "geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3081701
      sha256: "a6ae6985dfabd2a7fceab16a73fc261d6913d965cbbe7803dfaaf8ec2922ab13"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41469532
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1985463
      sha256: "f830988179aef1b6c98e4283b59c64336cd323fa91f26b13b7a289a40539b08d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2003/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2003/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2003/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.543, -22.872, -57.54, -9.675]
---

# Monitoreo de focos de calor en Bolivia - ABT_ 2003

Este mapa muestra la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2003, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2003.

## Ficha técnica

- **Capa original:** `geonode:f_calor2003`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 78812
- **Extensión WGS84:** `[-69.543, -22.872, -57.54, -9.675]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2003/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor2003`).
[^metadata]: Metadatos de geonode:f_calor2003 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2003/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor2003/datapackage.json`).
