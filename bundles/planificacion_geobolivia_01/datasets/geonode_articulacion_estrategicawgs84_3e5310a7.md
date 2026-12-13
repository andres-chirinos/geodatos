---
type: "Dataset"
title: "Articulación Estratégica del Municipio de La Paz (2013)"
description: "Información geoespacial sobre la articulación estratégica de tipo principal y secundario en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_articulacion_estrategicawgs84_3e5310a7/metadata.json"
    title: "Metadatos de geonode:articulacion_estrategicawgs84_3e5310a7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_articulacion_estrategicawgs84_3e5310a7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Articulación Estratégica del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:articulacion_estrategicawgs84_3e5310a7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3404
      sha256: "9d71151934bccecc99f1406725ad7500a85c0a0b1ea9316fc201058be4c1bc76"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4905
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22080
      sha256: "e4c4c52898f1d9aa86a13476eb903e2a6c2b1e40fda341227415f32284a5d736"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_articulacion_estrategicawgs84_3e5310a7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_articulacion_estrategicawgs84_3e5310a7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_articulacion_estrategicawgs84_3e5310a7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17588, -16.279009, -67.669435, -15.672756]
---

# Articulación Estratégica del Municipio de La Paz (2013)

Información geoespacial sobre la articulación estratégica de tipo principal y secundario en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:articulacion_estrategicawgs84_3e5310a7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.17588, -16.279009, -67.669435, -15.672756]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_articulacion_estrategicawgs84_3e5310a7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_articulacion_estrategicawgs84_3e5310a7`).
[^metadata]: Metadatos de geonode:articulacion_estrategicawgs84_3e5310a7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_articulacion_estrategicawgs84_3e5310a7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_articulacion_estrategicawgs84_3e5310a7/datapackage.json`).
