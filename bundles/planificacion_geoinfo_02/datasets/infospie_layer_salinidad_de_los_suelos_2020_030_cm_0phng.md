---
type: "Dataset"
title: "Salinidad de los Suelos 2020 (0-30 cm)"
description: "Los suelos afectados por sales consisten en suelos salinos y sódicos, su distribución es relativamente más extensa en las regiones áridas y semiáridas en comparación con las regiones húmedas."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/metadata.json"
    title: "Metadatos de infospie:layer_salinidad_de_los_suelos_2020_030_cm_0phng en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Salinidad de los Suelos 2020 (0-30 cm)"
    alt_label:
      - "infospie:layer_salinidad_de_los_suelos_2020_030_cm_0phng"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1110602
      sha256: "73433678a0a4348a4648e83de7a6c2f79459074d97a844ed70a7b0334e08511a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6136465
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 492008
      sha256: "e919005fce8d41993ea59827c97aa9e32ac460a67d509c135775abf3db07022c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.458349, -9.668627]
---

# Salinidad de los Suelos 2020 (0-30 cm)

Los suelos afectados por sales consisten en suelos salinos y sódicos, su distribución es 
relativamente más extensa en las regiones áridas y semiáridas en comparación con las 
regiones húmedas.

## Ficha técnica

- **Capa original:** `infospie:layer_salinidad_de_los_suelos_2020_030_cm_0phng`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6587
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.458349, -9.668627]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng`).
[^metadata]: Metadatos de infospie:layer_salinidad_de_los_suelos_2020_030_cm_0phng en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_los_suelos_2020_030_cm_0phng/datapackage.json`).
