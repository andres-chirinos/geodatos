---
type: "Dataset"
title: "Mapa de las lineas de transporte de minibuses del Municipio de La Paz_ 2013"
description: "El mapa muestra información de la distribución de las líneas de transporte de minibuses que dan servicio a los ciudadanos, característica fundamental en el sistema de transporte del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo M…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_minibuseswgs84/metadata.json"
    title: "Metadatos de geonode:lineas_minibuseswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_minibuseswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de las lineas de transporte de minibuses del Municipio de La Paz_ 2013"
    alt_label:
      - "geonode:lineas_minibuseswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1933127
      sha256: "5002aaa80fef5a26950d026b4cc5eb65465bb48afe7034f2c0c8d984445ef4b1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4560998
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 641705
      sha256: "360a2e883d3c4264ee950911ae52e88cd1d276d7fc462acf34f4b97eceea0b84"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_minibuseswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_minibuseswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_minibuseswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171023, -16.608987, -68.030553, -16.442172]
---

# Mapa de las lineas de transporte de minibuses del Municipio de La Paz_ 2013

El mapa muestra información de la distribución de las líneas de transporte de minibuses que dan servicio a los ciudadanos, característica fundamental en el sistema de transporte del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lineas_minibuseswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 463
- **Extensión WGS84:** `[-68.171023, -16.608987, -68.030553, -16.442172]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_minibuseswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_minibuseswgs84`).
[^metadata]: Metadatos de geonode:lineas_minibuseswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_minibuseswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_minibuseswgs84/datapackage.json`).
