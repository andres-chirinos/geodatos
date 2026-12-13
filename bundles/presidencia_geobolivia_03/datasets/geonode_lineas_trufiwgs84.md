---
type: "Dataset"
title: "Mapa de las Lineas de Transporte de Trufi del Municipio de La Paz"
description: "El Mapa muestra información de las lineas de transporte de la modalidad de taxi de ruta fija (Trufi), la cual se extiende por el territorio urbano, para brindar el servicio a diferentes barrios del Municipio de La Paz, Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gob…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_trufiwgs84/metadata.json"
    title: "Metadatos de geonode:lineas_trufiwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_trufiwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de las Lineas de Transporte de Trufi del Municipio de La Paz"
    alt_label:
      - "geonode:lineas_trufiwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 649417
      sha256: "e4b69a21ace34a12f92b8909fa7d2c785d3f7725f31b29159ba13670e8dde0ef"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1506220
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 196713
      sha256: "81510940afd7d65e735670ae8b630bb7124d00e7601c904abffc087edd833a0b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_trufiwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_trufiwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_trufiwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.159867, -16.611373, -68.035927, -16.457117]
---

# Mapa de las Lineas de Transporte de Trufi del Municipio de La Paz

El Mapa muestra información de las lineas de transporte de la modalidad de taxi de ruta fija (Trufi), la cual se extiende por el territorio urbano, para brindar el servicio a diferentes barrios del Municipio de La Paz, Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lineas_trufiwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 101
- **Extensión WGS84:** `[-68.159867, -16.611373, -68.035927, -16.457117]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_trufiwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_trufiwgs84`).
[^metadata]: Metadatos de geonode:lineas_trufiwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_trufiwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_trufiwgs84/datapackage.json`).
