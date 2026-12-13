---
type: "Dataset"
title: "Riesgo de Incendios Forestales (Cuenca del Río Coroico)"
description: "El mapa muestra el riesgo de incendios forestales en la cuenca Coroico, clasificado en cinco niveles, permite identificar las zonas más vulnerables a incendios. Esta información contribuye al análisis y gestión ambiental del territorio."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de Incendios Forestales (Cuenca del Río Coroico)"
    alt_label:
      - "infospie:layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9106586
      sha256: "48d425648778c313ad42b8e62f5b1d3f45e8ca354285f8a9596a7be805c20b47"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29162454
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1406403
      sha256: "8821faaa29d2ae9ad2d1c9e0d80df737e63e78aab725088bf8d40d0d431b2007"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.53821, -16.413124, -67.227248, -15.102748]
---

# Riesgo de Incendios Forestales (Cuenca del Río Coroico)

El mapa muestra el riesgo de incendios forestales en la cuenca Coroico, clasificado en cinco niveles, permite identificar las zonas más vulnerables a incendios. Esta información contribuye al análisis y gestión ambiental del territorio.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 959
- **Extensión WGS84:** `[-68.53821, -16.413124, -67.227248, -15.102748]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_cue_9c44f1279cdd`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_cuenca_del_rio_cor_gtsaw/datapackage.json`).
