---
type: "Dataset"
title: "Riesgo sequia tiwanaku"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_tiwanaku_6fd7026c/metadata.json"
    title: "Metadatos de geonode:riesgo_sequia_tiwanaku_6fd7026c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_tiwanaku_6fd7026c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo sequia tiwanaku"
    alt_label:
      - "geonode:riesgo_sequia_tiwanaku_6fd7026c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38002
      sha256: "c61eadba1a526b4c51f674997026a377f55dbb2c3cddd6b6b8a5dbc09d2ef61c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 119732
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63732
      sha256: "d03f9244b7f5aad68b5466c481c995e13dd76dcb1982c1da9f22875ff79c8186"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_tiwanaku_6fd7026c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_tiwanaku_6fd7026c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_tiwanaku_6fd7026c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.805751, -16.684913, -68.587784, -16.417277]
---

# Riesgo sequia tiwanaku

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:riesgo_sequia_tiwanaku_6fd7026c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.805751, -16.684913, -68.587784, -16.417277]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_tiwanaku_6fd7026c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_tiwanaku_6fd7026c`).
[^metadata]: Metadatos de geonode:riesgo_sequia_tiwanaku_6fd7026c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_tiwanaku_6fd7026c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_tiwanaku_6fd7026c/datapackage.json`).
