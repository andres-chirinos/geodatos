---
type: "Dataset"
title: "Plan de Manejo Integral de Bosques"
description: "El mapa presenta información geoespacial de los Planes de Manejo Integral de Bosques (PMIB)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_manejo_integral_de_bosques_35sz6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Manejo Integral de Bosques"
    alt_label:
      - "infospie:layer_plan_de_manejo_integral_de_bosques_35sz6"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 116211
      sha256: "b4802d25debda1bd40e4831d4640b32048c3ab6985a25bd97ceebe4c5bcbba43"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 309844
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28896
      sha256: "37e462e8ac9ba13aefd66fcddc27c5e8856b7df07d11e1de6c46da9b79ddd81e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.419126, -20.581975, -59.102066, -10.669596]
---

# Plan de Manejo Integral de Bosques

El mapa presenta información geoespacial de los Planes de Manejo Integral de Bosques (PMIB).

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_manejo_integral_de_bosques_35sz6`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.419126, -20.581975, -59.102066, -10.669596]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_manejo_integral_de_bosques_35sz6`).
[^metadata]: Metadatos de infospie:layer_plan_de_manejo_integral_de_bosques_35sz6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_manejo_integral_de_bosques_35sz6/datapackage.json`).
