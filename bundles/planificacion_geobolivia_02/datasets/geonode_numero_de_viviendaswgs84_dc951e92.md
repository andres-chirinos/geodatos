---
type: "Dataset"
title: "Número de Viviendas en el Municipio de La Paz"
description: "Información geoespacial del número de viviendas existentes en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_de_viviendaswgs84_dc951e92/metadata.json"
    title: "Metadatos de geonode:numero_de_viviendaswgs84_dc951e92 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_de_viviendaswgs84_dc951e92/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Número de Viviendas en el Municipio de La Paz"
    alt_label:
      - "geonode:numero_de_viviendaswgs84_dc951e92"
      - "geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10334
      sha256: "17c1c5a6f9a10040bbdef09e02b96e87ddea6bba4741003d16471484371e520d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39947
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35367
      sha256: "0f98aaa627df1c655d3fa5503ea66838476a4f3e70d61ae931fc15bf90926d25"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_de_viviendaswgs84_dc951e92/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_de_viviendaswgs84_dc951e92/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_de_viviendaswgs84_dc951e92/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.146208, -16.562051, -67.402916, -15.592866]
---

# Número de Viviendas en el Municipio de La Paz

Información geoespacial del número de viviendas existentes en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:numero_de_viviendaswgs84_dc951e92`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 85
- **Extensión WGS84:** `[-68.146208, -16.562051, -67.402916, -15.592866]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_de_viviendaswgs84_dc951e92/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_numero_de_viviendaswgs84_dc951e92`).
[^metadata]: Metadatos de geonode:numero_de_viviendaswgs84_dc951e92 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_de_viviendaswgs84_dc951e92/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_de_viviendaswgs84_dc951e92/datapackage.json`).
