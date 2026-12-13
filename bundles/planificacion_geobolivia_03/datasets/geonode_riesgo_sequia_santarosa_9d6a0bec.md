---
type: "Dataset"
title: "Riesgo sequia Santa Rosa"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_santarosa_9d6a0bec/metadata.json"
    title: "Metadatos de geonode:riesgo_sequia_santarosa_9d6a0bec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_santarosa_9d6a0bec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo sequia Santa Rosa"
    alt_label:
      - "geonode:riesgo_sequia_santarosa_9d6a0bec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 122999
      sha256: "9941e85a5d4f68e1568090de068b617ce60a3d2e6b186d0312dae027149071d6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 313888
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51109
      sha256: "ccb4174d634c6834451dfbf30ecd404da02256945365f9ffe8dbb6350bdc79a2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_santarosa_9d6a0bec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_santarosa_9d6a0bec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_santarosa_9d6a0bec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.524878, -17.198099, -63.352597, -15.950099]
---

# Riesgo sequia Santa Rosa

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:riesgo_sequia_santarosa_9d6a0bec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.524878, -17.198099, -63.352597, -15.950099]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_santarosa_9d6a0bec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_sequia_santarosa_9d6a0bec`).
[^metadata]: Metadatos de geonode:riesgo_sequia_santarosa_9d6a0bec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_santarosa_9d6a0bec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_sequia_santarosa_9d6a0bec/datapackage.json`).
