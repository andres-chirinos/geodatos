---
type: "Dataset"
title: "Monitoreo de focos de calor en Bolivia - ABT (2014)"
description: "Información geoespacial de la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2014 , realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2014_00dbec68/metadata.json"
    title: "Metadatos de geonode:f_calor2014_00dbec68 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2014_00dbec68/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de focos de calor en Bolivia - ABT (2014)"
    alt_label:
      - "geonode:f_calor2014_00dbec68"
      - "geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1011851
      sha256: "c85b8f88bc0edf5f704ccacffd469fd90e5e81df31ebc7140e945fdf09ed4202"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16372284
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 604657
      sha256: "3758e5ae36fc73f049a7d75f52b624a1d95daae06eda9784b919081f8d348dea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2014_00dbec68/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2014_00dbec68/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2014_00dbec68/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.523, -22.761, -57.72, -9.89]
---

# Monitoreo de focos de calor en Bolivia - ABT (2014)

Información geoespacial de la identificación y monitoreo a focos de calor en territorio nacional en la gestion 2014 , realizadas por medio de imagenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) con datos actualizados al 12 de diciembre del año 2014.

## Ficha técnica

- **Capa original:** `geonode:f_calor2014_00dbec68`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33546
- **Extensión WGS84:** `[-69.523, -22.761, -57.72, -9.89]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2014_00dbec68/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor2014_00dbec68`).
[^metadata]: Metadatos de geonode:f_calor2014_00dbec68 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2014_00dbec68/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor2014_00dbec68/datapackage.json`).
