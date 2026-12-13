---
type: "Dataset"
title: "Salinidad de Suelos 2020 (30-100 cm)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/metadata.json"
    title: "Metadatos de infospie:layer_salinidad_de_suelos_2020_30100_cm_v2pelg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Salinidad de Suelos 2020 (30-100 cm)"
    alt_label:
      - "infospie:layer_salinidad_de_suelos_2020_30100_cm_v2pelg"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1214510
      sha256: "fcdcc89cfc6e07e1a48047a8f5434dd96713422eebd85c5fd85d4e2df079f7bc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7843101
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 644362
      sha256: "0ead65574b0a96828468460df73b7f3b9b7cac2dd7d2e112b16be235c349614b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.458349, -9.668627]
---

# Salinidad de Suelos 2020 (30-100 cm)

Los suelos afectados por sales consisten en suelos salinos y sódicos, su distribución es 
relativamente más extensa en las regiones áridas y semiáridas en comparación con las 
regiones húmedas.

## Ficha técnica

- **Capa original:** `infospie:layer_salinidad_de_suelos_2020_30100_cm_v2pelg`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9450
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.458349, -9.668627]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg`).
[^metadata]: Metadatos de infospie:layer_salinidad_de_suelos_2020_30100_cm_v2pelg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_salinidad_de_suelos_2020_30100_cm_v2pelg/datapackage.json`).
