---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT (2013)"
description: "Información geoespacial de la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2012, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendio…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2013_a5f3de9a/metadata.json"
    title: "Metadatos de geonode:f_calor2013_a5f3de9a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2013_a5f3de9a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de focos de calor en Bolivia - ABT (2013)"
    alt_label:
      - "geonode:f_calor2013_a5f3de9a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 623145
      sha256: "d400774b6301fc2b2c9e1c839c2c65450c2db90a9edfdb402e1cd84836363553"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8812936
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 521233
      sha256: "041eae4fa0d9055b27d2869c5812ee73b7c180e10e3e03021b06a3210fd79f65"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2013_a5f3de9a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2013_a5f3de9a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2013_a5f3de9a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.526, -22.869, -57.563, -9.672]
---

# Monitoreo de focos de calor en Bolivia - ABT (2013)

Información geoespacial de la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2012, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2012.

## Ficha técnica

- **Capa original:** `geonode:f_calor2013_a5f3de9a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19646
- **Extensión WGS84:** `[-69.526, -22.869, -57.563, -9.672]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2013_a5f3de9a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2013_a5f3de9a`).
[^metadata]: Metadatos de geonode:f_calor2013_a5f3de9a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2013_a5f3de9a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2013_a5f3de9a/datapackage.json`).
