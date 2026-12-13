---
type: "Dataset"
title: "Mapa de Clasificación Climática del Municipio de La Paz - Según Koppen"
description: "La clasificación climática de Köppen, fue establecida en 1900 por el científico ruso de origen alemán, Wladimir Peter Köppen. La misma consiste en una clasificación que identifica cada tipo de clima con una serie de letras, que indican el comportamiento de temperaturas y precipitaciones. Elaborado…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climaticawgs84/metadata.json"
    title: "Metadatos de geonode:clasificacion_climaticawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climaticawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Clasificación Climática del Municipio de La Paz - Según Koppen"
    alt_label:
      - "geonode:clasificacion_climaticawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46161
      sha256: "8827ec39f6a870cb799d1d01f387142a6d8e696e41b7c6a639545ab4cd38d3f0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90268
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40781
      sha256: "dac7a7be0fba0573b8d8ce0ffbac3889cb2595b351ee10f9d57738a40bbcdc1a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climaticawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climaticawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climaticawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.661834, -67.623581, -15.496617]
---

# Mapa de Clasificación Climática del Municipio de La Paz - Según Koppen

La clasificación climática de Köppen, fue establecida en 1900 por el científico ruso de origen alemán, Wladimir Peter Köppen. La misma consiste en una clasificación que identifica cada tipo de clima con una serie de letras, que indican el comportamiento de temperaturas y precipitaciones.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:clasificacion_climaticawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.261256, -16.661834, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climaticawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climaticawgs84`).
[^metadata]: Metadatos de geonode:clasificacion_climaticawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climaticawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climaticawgs84/datapackage.json`).
