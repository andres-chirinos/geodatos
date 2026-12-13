---
type: "Dataset"
title: "Red hidrográfica de tercer orden"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_3erorden_hidro_1ce78381/metadata.json"
    title: "Metadatos de geonode:layer_3erorden_hidro_1ce78381 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_3erorden_hidro_1ce78381/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red hidrográfica de tercer orden"
    alt_label:
      - "geonode:layer_3erorden_hidro_1ce78381"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6557
      sha256: "e3524105ec94803015e987953d1bddf6db710e7ae7547f55dcf0132b1aef4aa8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13440
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21085
      sha256: "f928d609148f7c5941b2096002256707eee2020b9dd2d9f3406341f4f54bff7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_3erorden_hidro_1ce78381/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_3erorden_hidro_1ce78381/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_3erorden_hidro_1ce78381/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4539, -21.5617, -63.4653, -9.7042]
---

# Red hidrográfica de tercer orden

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_3erorden_hidro_1ce78381`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-69.4539, -21.5617, -63.4653, -9.7042]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_3erorden_hidro_1ce78381/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_3erorden_hidro_1ce78381`).
[^metadata]: Metadatos de geonode:layer_3erorden_hidro_1ce78381 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_3erorden_hidro_1ce78381/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_3erorden_hidro_1ce78381/datapackage.json`).
