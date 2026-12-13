---
type: "Dataset"
title: "Identificación de Focos de Calor en el Municipio de La Paz"
description: "Información geoespacial de la identificación y monitoreo a focos de calor, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales en el Municipio de La Paz. El…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_de_calorwgs84_35ad290e/metadata.json"
    title: "Metadatos de geonode:focos_de_calorwgs84_35ad290e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_de_calorwgs84_35ad290e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Identificación de Focos de Calor en el Municipio de La Paz"
    alt_label:
      - "geonode:focos_de_calorwgs84_35ad290e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52258
      sha256: "c8204c44f3e5c138d74bbc6dfde1142f2c3ad37e400ef46481091e4f97233273"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 130262
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28110
      sha256: "d904df7b73c3d4ccec0da971ea0e16ed5a739f1727d1eae2b2b4d44b544acac0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_de_calorwgs84_35ad290e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_de_calorwgs84_35ad290e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_de_calorwgs84_35ad290e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.109364, -16.405706, -67.675658, -15.582628]
---

# Identificación de Focos de Calor en el Municipio de La Paz

Información geoespacial de la identificación y monitoreo a focos de calor, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:focos_de_calorwgs84_35ad290e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.109364, -16.405706, -67.675658, -15.582628]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_de_calorwgs84_35ad290e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_de_calorwgs84_35ad290e`).
[^metadata]: Metadatos de geonode:focos_de_calorwgs84_35ad290e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_de_calorwgs84_35ad290e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_de_calorwgs84_35ad290e/datapackage.json`).
