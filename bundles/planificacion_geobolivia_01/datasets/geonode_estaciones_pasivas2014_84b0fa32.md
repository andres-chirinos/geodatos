---
type: "Dataset"
title: "Estaciones pasivas2014"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_pasivas2014_84b0fa32/metadata.json"
    title: "Metadatos de geonode:estaciones_pasivas2014_84b0fa32 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_pasivas2014_84b0fa32/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones pasivas2014"
    alt_label:
      - "geonode:estaciones_pasivas2014_84b0fa32"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11653
      sha256: "fd387e6dfbbed65b8cc138e7afbabbd0f17e7373d516dda38c2641c0be140ee3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38141
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29811
      sha256: "f5d59605fd0cd0c783d14623d20be3ad639fb639e8a00d7593b28b5783f552af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_pasivas2014_84b0fa32/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_pasivas2014_84b0fa32/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_pasivas2014_84b0fa32/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.43557, -22.32286, -57.75522, -10.38847]
---

# Estaciones pasivas2014

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:estaciones_pasivas2014_84b0fa32`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 127
- **Extensión WGS84:** `[-69.43557, -22.32286, -57.75522, -10.38847]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_pasivas2014_84b0fa32/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_pasivas2014_84b0fa32`).
[^metadata]: Metadatos de geonode:estaciones_pasivas2014_84b0fa32 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_pasivas2014_84b0fa32/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_pasivas2014_84b0fa32/datapackage.json`).
