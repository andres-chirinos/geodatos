---
type: "Dataset"
title: "Localización de Proyectos Mi Agua I Bolivia (2017)"
description: "Información geoespacial de la ubicación de los proyectos de agua potable y riego del Programa MIAGUA I ejecutados a través del Fondo Nacional de Inversión Productiva y Social (FPS), en sus programas de inversión."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_i_1f207a55/metadata.json"
    title: "Metadatos de geonode:miagua_i_1f207a55 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_i_1f207a55/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Proyectos Mi Agua I Bolivia (2017)"
    alt_label:
      - "geonode:miagua_i_1f207a55"
      - "geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38677
      sha256: "c8f781f9b3db8281e4fbf1ff47dfdece50a9dfcce2f17abd10b11a119acda2b6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 367242
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34200
      sha256: "7c92adcb88a42d44378ab6cf63d527e3cbdeeee9564f5751c3f7e23ee06aae3a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_i_1f207a55/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_i_1f207a55/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_i_1f207a55/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567222, -22.733056, -57.7975, -10.059167]
---

# Localización de Proyectos Mi Agua I Bolivia (2017)

Información geoespacial de la ubicación de los proyectos de agua potable y riego del Programa MIAGUA I ejecutados a través del Fondo Nacional de Inversión Productiva y Social (FPS), en sus programas de inversión.

## Ficha técnica

- **Capa original:** `geonode:miagua_i_1f207a55`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000
- **Extensión WGS84:** `[-69.567222, -22.733056, -57.7975, -10.059167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_i_1f207a55/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_miagua_i_1f207a55`).
[^metadata]: Metadatos de geonode:miagua_i_1f207a55 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_i_1f207a55/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_i_1f207a55/datapackage.json`).
