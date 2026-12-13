---
type: "Dataset"
title: "Plan de ordenamiento predial"
description: "El mapa presenta información geoespacial de Planes de Ordenamiento Predial (POP)."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_ordenamiento_predial_yoyyx/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_ordenamiento_predial_yoyyx en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_ordenamiento_predial_yoyyx/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de ordenamiento predial"
    alt_label:
      - "infospie:layer_plan_de_ordenamiento_predial_yoyyx"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7016272
      sha256: "a6443a7a853d3b5a0ff860fa7f06d61d98bf935c7f83aa55e206c4e36ed0d846"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19937956
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 966615
      sha256: "f0fc08d5231488900591475125f632d3c630b1a8624efb5fb3df311e3cfb10ec"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_ordenamiento_predial_yoyyx/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_ordenamiento_predial_yoyyx/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_ordenamiento_predial_yoyyx/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.494027, -21.921027, -57.578833, -10.459082]
---

# Plan de ordenamiento predial

El mapa presenta información geoespacial de Planes de Ordenamiento Predial (POP).

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_ordenamiento_predial_yoyyx`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4700
- **Extensión WGS84:** `[-69.494027, -21.921027, -57.578833, -10.459082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_ordenamiento_predial_yoyyx/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_ordenamiento_predial_yoyyx`).
[^metadata]: Metadatos de infospie:layer_plan_de_ordenamiento_predial_yoyyx en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_ordenamiento_predial_yoyyx/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_ordenamiento_predial_yoyyx/datapackage.json`).
