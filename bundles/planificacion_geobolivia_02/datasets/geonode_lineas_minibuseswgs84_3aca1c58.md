---
type: "Dataset"
title: "Líneas de transporte de minibuses del Municipio de La Paz (2013)"
description: "Información geoespacial de la distribución de las líneas de transporte de minibuses que dan servicio a los ciudadanos, característica fundamental en el sistema de transporte del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Munic…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_minibuseswgs84_3aca1c58/metadata.json"
    title: "Metadatos de geonode:lineas_minibuseswgs84_3aca1c58 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_minibuseswgs84_3aca1c58/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de transporte de minibuses del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:lineas_minibuseswgs84_3aca1c58"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1752236
      sha256: "57df3700008714d43b8a6656191b0466c211001eb703e0d3db50b9dd7203cc6a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4567835
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 641705
      sha256: "360a2e883d3c4264ee950911ae52e88cd1d276d7fc462acf34f4b97eceea0b84"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_minibuseswgs84_3aca1c58/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_minibuseswgs84_3aca1c58/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_minibuseswgs84_3aca1c58/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171023, -16.608987, -68.030553, -16.442172]
---

# Líneas de transporte de minibuses del Municipio de La Paz (2013)

Información geoespacial de la distribución de las líneas de transporte de minibuses que dan servicio a los ciudadanos, característica fundamental en el sistema de transporte del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lineas_minibuseswgs84_3aca1c58`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 463
- **Extensión WGS84:** `[-68.171023, -16.608987, -68.030553, -16.442172]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_minibuseswgs84_3aca1c58/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_minibuseswgs84_3aca1c58`).
[^metadata]: Metadatos de geonode:lineas_minibuseswgs84_3aca1c58 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_minibuseswgs84_3aca1c58/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_minibuseswgs84_3aca1c58/datapackage.json`).
