---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT (2001)"
description: "Información geoespacial de la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2001, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2001_15ed74d3/metadata.json"
    title: "Metadatos de geonode:f_calor2001_15ed74d3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2001_15ed74d3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de focos de calor en Bolivia - ABT (2001)"
    alt_label:
      - "geonode:f_calor2001_15ed74d3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1075517
      sha256: "9d74021b4a71cdbe3e5c4a89cb67259dd368bedab75c300fb0eb469ecebeceb2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13741967
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 455722
      sha256: "7b81a18376a43d3f669b0b675b13fe1e790c0dd764904c2593fee68f8ab2d75f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2001_15ed74d3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2001_15ed74d3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2001_15ed74d3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.633333, -22.86, -57.541667, -9.641]
---

# Monitoreo de focos de calor en Bolivia - ABT (2001)

Información geoespacial de la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2001, realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos del año 2001.

## Ficha técnica

- **Capa original:** `geonode:f_calor2001_15ed74d3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25173
- **Extensión WGS84:** `[-69.633333, -22.86, -57.541667, -9.641]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2001_15ed74d3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2001_15ed74d3`).
[^metadata]: Metadatos de geonode:f_calor2001_15ed74d3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2001_15ed74d3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2001_15ed74d3/datapackage.json`).
