---
type: "Dataset"
title: "Líneas de Transporte de Micros del Municipio de La Paz"
description: "La configuración topográfica del Municipio de La Paz,ocasionó que la consolidación urbana se asiente en los mapa de descripción de recorrido de los micros en la ciudad de La Paz, sectores denominados \"laderas\", a estos lugares es donde con mayor afluencia llegan las lineas de transporte de Micros.…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_microswgs84_5a93c419/metadata.json"
    title: "Metadatos de geonode:lineas_microswgs84_5a93c419 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_microswgs84_5a93c419/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transporte de Micros del Municipio de La Paz"
    alt_label:
      - "geonode:lineas_microswgs84_5a93c419"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 462738
      sha256: "0d041e6138a3f08c31cf873d7d73c4b248569021f1cf8de05cf70a87deeddcae"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1152303
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 171939
      sha256: "41512143b87b1447b1f4511f2c79ba2d24d843d015b4adade7483c5bfa443e35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_microswgs84_5a93c419/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_microswgs84_5a93c419/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_microswgs84_5a93c419/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170949, -16.577173, -68.032762, -16.437691]
---

# Líneas de Transporte de Micros del Municipio de La Paz

La configuración topográfica del Municipio de La Paz,ocasionó que la consolidación urbana se asiente en los mapa de descripción de recorrido de los micros en la ciudad de La Paz, sectores denominados "laderas", a estos lugares es donde con mayor afluencia llegan las lineas de transporte de Micros. Sin embargo estas modalidades se transporte atienes rutas de largo recorrido. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lineas_microswgs84_5a93c419`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 93
- **Extensión WGS84:** `[-68.170949, -16.577173, -68.032762, -16.437691]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_microswgs84_5a93c419/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_microswgs84_5a93c419`).
[^metadata]: Metadatos de geonode:lineas_microswgs84_5a93c419 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_microswgs84_5a93c419/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_microswgs84_5a93c419/datapackage.json`).
