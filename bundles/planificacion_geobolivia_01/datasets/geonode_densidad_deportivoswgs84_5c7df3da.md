---
type: "Dataset"
title: "Densidad Deportiva en el Municipio de La Paz (2013)"
description: "Información geoespacial sobre la densidad deportiva que hay en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_deportivoswgs84_5c7df3da/metadata.json"
    title: "Metadatos de geonode:densidad_deportivoswgs84_5c7df3da en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_deportivoswgs84_5c7df3da/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad Deportiva en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:densidad_deportivoswgs84_5c7df3da"
      - "geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12173
      sha256: "168fb14dfca6fd0c17315ce64e2b67e3cded895466d3090d1fd1f95b44a5d0b0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40721
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31986
      sha256: "3c3b7a50dde0e222531ba54aefa3b63d140c0115b0a931172bc6826046246744"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_deportivoswgs84_5c7df3da/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_deportivoswgs84_5c7df3da/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_deportivoswgs84_5c7df3da/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.174103, -16.589137, -67.826745, -16.008126]
---

# Densidad Deportiva en el Municipio de La Paz (2013)

Información geoespacial sobre la densidad deportiva que hay en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:densidad_deportivoswgs84_5c7df3da`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-68.174103, -16.589137, -67.826745, -16.008126]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_deportivoswgs84_5c7df3da/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_deportivoswgs84_5c7df3da`).
[^metadata]: Metadatos de geonode:densidad_deportivoswgs84_5c7df3da en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_deportivoswgs84_5c7df3da/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_deportivoswgs84_5c7df3da/datapackage.json`).
