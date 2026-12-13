---
type: "Dataset"
title: "Centralidades del Municipio de La Paz (2013)"
description: "Información geoespacial de centralidades con buffer de 50, 100 y 200 metros en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centralidades_bufferwgs84_20d0d8f2/metadata.json"
    title: "Metadatos de geonode:centralidades_bufferwgs84_20d0d8f2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centralidades_bufferwgs84_20d0d8f2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centralidades del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:centralidades_bufferwgs84_20d0d8f2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 242458
      sha256: "e135fcbc33da33e9a20013637f14d665563b8f876d952e98b3596f5d4a85d208"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 719532
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 94321
      sha256: "10ee29a9b0f56b45a082d735bb653331ebc51610a29c4479e1200f2bae474f44"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centralidades_bufferwgs84_20d0d8f2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centralidades_bufferwgs84_20d0d8f2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centralidades_bufferwgs84_20d0d8f2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171539, -16.588349, -68.038756, -16.454285]
---

# Centralidades del Municipio de La Paz (2013)

Información geoespacial de centralidades con buffer de 50, 100 y 200 metros en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:centralidades_bufferwgs84_20d0d8f2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.171539, -16.588349, -68.038756, -16.454285]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centralidades_bufferwgs84_20d0d8f2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centralidades_bufferwgs84_20d0d8f2`).
[^metadata]: Metadatos de geonode:centralidades_bufferwgs84_20d0d8f2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centralidades_bufferwgs84_20d0d8f2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centralidades_bufferwgs84_20d0d8f2/datapackage.json`).
