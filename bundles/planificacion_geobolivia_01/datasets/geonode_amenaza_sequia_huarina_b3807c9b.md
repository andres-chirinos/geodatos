---
type: "Dataset"
title: "Amenaza sequia huarina"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_huarina_b3807c9b/metadata.json"
    title: "Metadatos de geonode:amenaza_sequia_huarina_b3807c9b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_huarina_b3807c9b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza sequia huarina"
    alt_label:
      - "geonode:amenaza_sequia_huarina_b3807c9b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 64346
      sha256: "447f223e2661f655b39899394b0bc01982d211613095a89e009c0ab7b11a820b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 188375
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45801
      sha256: "63942c0dd67a6eea8123a028f7fc79e4f7671d5db352a5d8e0761a9b0ea541c1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_huarina_b3807c9b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_huarina_b3807c9b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_huarina_b3807c9b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.701118, -16.254568, -68.509251, -16.081477]
---

# Amenaza sequia huarina

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenaza_sequia_huarina_b3807c9b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.701118, -16.254568, -68.509251, -16.081477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_huarina_b3807c9b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_huarina_b3807c9b`).
[^metadata]: Metadatos de geonode:amenaza_sequia_huarina_b3807c9b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_huarina_b3807c9b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_huarina_b3807c9b/datapackage.json`).
