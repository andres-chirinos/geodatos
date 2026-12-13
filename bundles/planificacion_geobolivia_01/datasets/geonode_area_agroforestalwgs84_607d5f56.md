---
type: "Dataset"
title: "Agroforestal del Municipio de La Paz (2013)"
description: "Información geoespacial del área agroforestales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_agroforestalwgs84_607d5f56/metadata.json"
    title: "Metadatos de geonode:area_agroforestalwgs84_607d5f56 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_agroforestalwgs84_607d5f56/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Agroforestal del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:area_agroforestalwgs84_607d5f56"
      - "geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20342
      sha256: "fedc130e9a0eb78f17169e1211a97ffc65cd9aa0640a4e3ed24f60936d3a6e8c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63208
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42170
      sha256: "b2c836c7477c8003f33705e12245ade302324bf05fe3853d850e13b0de35bf68"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_agroforestalwgs84_607d5f56/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_agroforestalwgs84_607d5f56/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_agroforestalwgs84_607d5f56/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.881225, -15.948284, -67.623648, -15.497]
---

# Agroforestal del Municipio de La Paz (2013)

Información geoespacial del área agroforestales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:area_agroforestalwgs84_607d5f56`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-67.881225, -15.948284, -67.623648, -15.497]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_agroforestalwgs84_607d5f56/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_agroforestalwgs84_607d5f56`).
[^metadata]: Metadatos de geonode:area_agroforestalwgs84_607d5f56 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_agroforestalwgs84_607d5f56/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_agroforestalwgs84_607d5f56/datapackage.json`).
