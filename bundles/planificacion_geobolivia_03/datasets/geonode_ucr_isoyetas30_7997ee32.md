---
type: "Dataset"
title: "Precipitación en Bolivia"
description: "Información geoespacial de la distribución de precipitaciones a nivel nacionla, fue elaborado por la Unidad de Contingencia Rural del Ministerio de Desarrollo Rural y Tierras"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isoyetas30_7997ee32/metadata.json"
    title: "Metadatos de geonode:ucr_isoyetas30_7997ee32 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isoyetas30_7997ee32/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Precipitación en Bolivia"
    alt_label:
      - "geonode:ucr_isoyetas30_7997ee32"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 172096
      sha256: "cc6b39d917abeef1902ccf627c0a75464a1ba7036fc1a2ddc5f276209e5c7007"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 355363
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 122904
      sha256: "69a8c44d96d10d82940718da6669164b79c848bc3e6c6c30e68c6000cdcfafad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isoyetas30_7997ee32/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isoyetas30_7997ee32/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isoyetas30_7997ee32/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56928, -22.600813, -57.620391, -10.468843]
---

# Precipitación en Bolivia

Información geoespacial de la distribución de precipitaciones a nivel nacionla, fue elaborado por la Unidad de Contingencia Rural del Ministerio de Desarrollo Rural y Tierras

## Ficha técnica

- **Capa original:** `geonode:ucr_isoyetas30_7997ee32`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-69.56928, -22.600813, -57.620391, -10.468843]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isoyetas30_7997ee32/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isoyetas30_7997ee32`).
[^metadata]: Metadatos de geonode:ucr_isoyetas30_7997ee32 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isoyetas30_7997ee32/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isoyetas30_7997ee32/datapackage.json`).
