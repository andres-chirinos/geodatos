---
type: "Dataset"
title: "Riesgo del Sector Agua a la Sequía Agrícola"
description: "El mapa describe el nivel de riesgo del sector agua a la sequía agrícola a nivel nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo del Sector Agua a la Sequía Agrícola"
    alt_label:
      - "infospie:layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6811390
      sha256: "1fd2437ae3197497585efc3d11734574b067f562a3be75324f9d15784332f065"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22059688
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1208604
      sha256: "fafe34b35573a0324a62acc98b4d90f5631a533c5e5122a1cb0df33a2536ee6d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Riesgo del Sector Agua a la Sequía Agrícola

El mapa describe el nivel de riesgo del sector agua a la sequía agrícola a nivel nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_del_sector_agua_a_la_sequia_f6f2280c0e0c`).
[^metadata]: Metadatos de infospie:layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_del_sector_agua_a_la_sequia_agricola_gcqsw/datapackage.json`).
