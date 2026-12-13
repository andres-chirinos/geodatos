---
type: "Dataset"
title: "Áreas Verdes (buffer) del Municipio de La Paz"
description: "Información geoespacial de la identificación de buffers (áreas de influencia) de áreas verdes de 20, 40 y 80 metros de distancia, localizados en la Ciudad de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_verdes_bufferinwgs84_ebef4c31/metadata.json"
    title: "Metadatos de geonode:areas_verdes_bufferinwgs84_ebef4c31 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_verdes_bufferinwgs84_ebef4c31/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Verdes (buffer) del Municipio de La Paz"
    alt_label:
      - "geonode:areas_verdes_bufferinwgs84_ebef4c31"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1004274
      sha256: "255a1b530d57a2bf4724efd9a8b3b09ccbb4373a38ddb41153fbb2f6db7b4db0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3131873
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 237903
      sha256: "2b108a0d95118eedc29119984239dda351976154aaa52470eaa2e1f3c8ee0438"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_verdes_bufferinwgs84_ebef4c31/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_verdes_bufferinwgs84_ebef4c31/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_verdes_bufferinwgs84_ebef4c31/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170496, -16.591095, -68.050205, -16.455879]
---

# Áreas Verdes (buffer) del Municipio de La Paz

Información geoespacial de la identificación de buffers (áreas de influencia) de áreas verdes de 20, 40 y 80 metros de distancia, localizados en la Ciudad de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:areas_verdes_bufferinwgs84_ebef4c31`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.170496, -16.591095, -68.050205, -16.455879]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_verdes_bufferinwgs84_ebef4c31/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_verdes_bufferinwgs84_ebef4c31`).
[^metadata]: Metadatos de geonode:areas_verdes_bufferinwgs84_ebef4c31 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_verdes_bufferinwgs84_ebef4c31/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_verdes_bufferinwgs84_ebef4c31/datapackage.json`).
