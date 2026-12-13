---
type: "Dataset"
title: "Líneas de Transporte de Buses del Municipio de La Paz"
description: "La configuración topográfica del Municipio de La Paz,ocasionó que la consolidación urbana se asiente en los mapa de descripción de recorrido de los buses en la ciudad de La Paz, sectores denominados \"laderas\", a estos lugares es donde con mayor afluencia llegan las lineas de transporte de Buuses. S…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_buseswgs84_e6957c7b/metadata.json"
    title: "Metadatos de geonode:lineas_buseswgs84_e6957c7b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_buseswgs84_e6957c7b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transporte de Buses del Municipio de La Paz"
    alt_label:
      - "geonode:lineas_buseswgs84_e6957c7b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 110768
      sha256: "ec049ce7fbf604585e77ddecfd1f5c8fcb142059df8aea810836d3d5050f934f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 361877
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63273
      sha256: "8669e8cea93bb50bfa259780841fc9349eb24208f4584def677e58a35ea338bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_buseswgs84_e6957c7b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_buseswgs84_e6957c7b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_buseswgs84_e6957c7b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169579, -16.577175, -68.031352, -16.437691]
---

# Líneas de Transporte de Buses del Municipio de La Paz

La configuración topográfica del Municipio de La Paz,ocasionó que la consolidación urbana se asiente en los mapa de descripción de recorrido de los buses en la ciudad de La Paz, sectores denominados "laderas", a estos lugares es donde con mayor afluencia llegan las lineas de transporte de Buuses. Sin embargo estas modalidades se transporte atienes rutas de largo recorrido. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lineas_buseswgs84_e6957c7b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.169579, -16.577175, -68.031352, -16.437691]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_buseswgs84_e6957c7b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_buseswgs84_e6957c7b`).
[^metadata]: Metadatos de geonode:lineas_buseswgs84_e6957c7b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_buseswgs84_e6957c7b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_buseswgs84_e6957c7b/datapackage.json`).
