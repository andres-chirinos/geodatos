---
type: "Dataset"
title: "Número Fiestas Zonales del Municipio de La Paz (2013)"
description: "Información geoespacial del número de fiestas zonales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_fiestas_zonaleswgs84_5d519b2b/metadata.json"
    title: "Metadatos de geonode:numero_fiestas_zonaleswgs84_5d519b2b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_fiestas_zonaleswgs84_5d519b2b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Número Fiestas Zonales del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:numero_fiestas_zonaleswgs84_5d519b2b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 68014
      sha256: "82c70d571746670c97b5cfab98b72d09e4465e89507b12e0d1e07ba042b73a1f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 224569
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67357
      sha256: "2d58dfd142c49adb0a60a5386439427a2fde61172b88b0b9ffa5ef90eaad580b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_fiestas_zonaleswgs84_5d519b2b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_fiestas_zonaleswgs84_5d519b2b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_fiestas_zonaleswgs84_5d519b2b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.608977, -68.01973, -16.42464]
---

# Número Fiestas Zonales del Municipio de La Paz (2013)

Información geoespacial del número de fiestas zonales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:numero_fiestas_zonaleswgs84_5d519b2b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.17166, -16.608977, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_fiestas_zonaleswgs84_5d519b2b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_numero_fiestas_zonaleswgs84_5d519b2b`).
[^metadata]: Metadatos de geonode:numero_fiestas_zonaleswgs84_5d519b2b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_fiestas_zonaleswgs84_5d519b2b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_numero_fiestas_zonaleswgs84_5d519b2b/datapackage.json`).
