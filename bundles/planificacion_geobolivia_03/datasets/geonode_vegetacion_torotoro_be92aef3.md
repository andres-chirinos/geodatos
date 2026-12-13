---
type: "Dataset"
title: "Vegetacion torotoro"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_torotoro_be92aef3/metadata.json"
    title: "Metadatos de geonode:vegetacion_torotoro_be92aef3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_torotoro_be92aef3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vegetacion torotoro"
    alt_label:
      - "geonode:vegetacion_torotoro_be92aef3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87160
      sha256: "7e9f8b667f7e56b3103c394c466e92633dc45604eb5a1683e1d542e2ac0051c1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 267833
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80757
      sha256: "ce2a4ca73e91402e64958fb7ffd3e97cd1e2c56fa7262c2a490788a5657cd2c0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_torotoro_be92aef3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_torotoro_be92aef3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_torotoro_be92aef3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.95447, -18.437193, -65.345781, -17.971108]
---

# Vegetacion torotoro

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vegetacion_torotoro_be92aef3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-65.95447, -18.437193, -65.345781, -17.971108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_torotoro_be92aef3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vegetacion_torotoro_be92aef3`).
[^metadata]: Metadatos de geonode:vegetacion_torotoro_be92aef3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_torotoro_be92aef3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vegetacion_torotoro_be92aef3/datapackage.json`).
