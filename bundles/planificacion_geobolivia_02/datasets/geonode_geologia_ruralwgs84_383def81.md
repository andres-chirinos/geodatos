---
type: "Dataset"
title: "Geológico del área Rural del Municipio de La Paz (2013)"
description: "Información geoespacial de las características geológicas en el área rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_ruralwgs84_383def81/metadata.json"
    title: "Metadatos de geonode:geologia_ruralwgs84_383def81 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_ruralwgs84_383def81/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Geológico del área Rural del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:geologia_ruralwgs84_383def81"
      - "geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46246
      sha256: "b5069fa8f6aa233e76bfaf6b10dd7810c21cebbf825e64c54563534de30399e9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 131468
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42779
      sha256: "038776e4830ef27ad24f73b499061eaae821c0409c2978c4b251a6a98db82433"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_ruralwgs84_383def81/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_ruralwgs84_383def81/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_ruralwgs84_383def81/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.661834, -67.623581, -15.496617]
---

# Geológico del área Rural del Municipio de La Paz (2013)

Información geoespacial de las características geológicas en el área rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:geologia_ruralwgs84_383def81`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.261256, -16.661834, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_ruralwgs84_383def81/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geologia_ruralwgs84_383def81`).
[^metadata]: Metadatos de geonode:geologia_ruralwgs84_383def81 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_ruralwgs84_383def81/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_ruralwgs84_383def81/datapackage.json`).
