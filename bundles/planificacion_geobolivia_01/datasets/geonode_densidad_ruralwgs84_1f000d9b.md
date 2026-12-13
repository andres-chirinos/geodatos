---
type: "Dataset"
title: "Densidad de Unidades Habitacional Rurales en el Municipio de La Paz (2013)"
description: "Información geoespacial de la relación de densidad que se tiene en el área rural a fin de evaluar y garantizar las condiciones adecuadas de habitabilidad, relacionadas con la dotación de servicios públicos, movilidad y espacio públic Municipio de La Paz. Elaborado por Oficialía Mayor de Planificaci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_ruralwgs84_1f000d9b/metadata.json"
    title: "Metadatos de geonode:densidad_ruralwgs84_1f000d9b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_ruralwgs84_1f000d9b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad de Unidades Habitacional Rurales en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:densidad_ruralwgs84_1f000d9b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 461983
      sha256: "3e82c5f9a3cd7320033b618143448e34c617c41f1b9d9bec6d7b6e676f3abc94"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1234463
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101584
      sha256: "fda355240fe190bd78ec4722c41c48cae6b6e653748f83e2e9cf3a161ff11696"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_ruralwgs84_1f000d9b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_ruralwgs84_1f000d9b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_ruralwgs84_1f000d9b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164939, -16.580125, -67.384193, -15.574789]
---

# Densidad de Unidades Habitacional Rurales en el Municipio de La Paz (2013)

Información geoespacial de la relación de densidad que se tiene en el área rural a fin de evaluar y garantizar las condiciones adecuadas de habitabilidad, relacionadas con la dotación de servicios públicos, movilidad y espacio públic Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:densidad_ruralwgs84_1f000d9b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.164939, -16.580125, -67.384193, -15.574789]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_ruralwgs84_1f000d9b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_ruralwgs84_1f000d9b`).
[^metadata]: Metadatos de geonode:densidad_ruralwgs84_1f000d9b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_ruralwgs84_1f000d9b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_ruralwgs84_1f000d9b/datapackage.json`).
