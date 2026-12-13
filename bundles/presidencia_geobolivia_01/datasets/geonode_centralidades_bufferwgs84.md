---
type: "Dataset"
title: "Mapa de Centralidades del Municipio de La Paz"
description: "El mapa presenta información de centralidades con buffer de 50, 100 y 200 metros en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centralidades_bufferwgs84/metadata.json"
    title: "Metadatos de geonode:centralidades_bufferwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centralidades_bufferwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Centralidades del Municipio de La Paz"
    alt_label:
      - "geonode:centralidades_bufferwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 290429
      sha256: "97d3ac748e861301fc453b7cdc19594d0733d682b16e3b806f0fdae4e66d268c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 719493
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 94321
      sha256: "10ee29a9b0f56b45a082d735bb653331ebc51610a29c4479e1200f2bae474f44"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centralidades_bufferwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centralidades_bufferwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centralidades_bufferwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171539, -16.588349, -68.038756, -16.454285]
---

# Mapa de Centralidades del Municipio de La Paz

El mapa presenta información de centralidades con buffer de 50, 100 y 200 metros en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:centralidades_bufferwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.171539, -16.588349, -68.038756, -16.454285]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centralidades_bufferwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centralidades_bufferwgs84`).
[^metadata]: Metadatos de geonode:centralidades_bufferwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centralidades_bufferwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centralidades_bufferwgs84/datapackage.json`).
