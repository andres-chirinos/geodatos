---
type: "Dataset"
title: "Riesgo sequia batallas"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_batallas_9ad824e7/metadata.json"
    title: "Metadatos de geonode:riesgo_sequia_batallas_9ad824e7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_batallas_9ad824e7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo sequia batallas"
    alt_label:
      - "geonode:riesgo_sequia_batallas_9ad824e7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 76951
      sha256: "f60092c1815c47b5370fafa20a3d267c862e4afd046c293e1430e72477f7c29f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290650
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82469
      sha256: "a2f0d1b170291a6366399e095a0de9c830b6cc8d3ad3e8f97b5e40dd90691a21"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_batallas_9ad824e7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_batallas_9ad824e7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_batallas_9ad824e7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.621695, -16.383316, -68.206499, -16.004865]
---

# Riesgo sequia batallas

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:riesgo_sequia_batallas_9ad824e7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-68.621695, -16.383316, -68.206499, -16.004865]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_batallas_9ad824e7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_batallas_9ad824e7`).
[^metadata]: Metadatos de geonode:riesgo_sequia_batallas_9ad824e7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_batallas_9ad824e7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_batallas_9ad824e7/datapackage.json`).
