---
type: "Dataset"
title: "Límite de la Cuenca Alta Río La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
description: "El mapa representa el límite de la Cuenca Alta Rio La Paz, generado en el marco del Plan Director de la Cuenca Alta del rio La Paz (PDC)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9/metadata.json"
    title: "Metadatos de infospie:layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite de la Cuenca Alta Río La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
    alt_label:
      - "infospie:layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13118
      sha256: "f010bdd570a4806c9a5d41602f15d8848605e6d4742c20c91f8aebe11d4f0f47"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 106509
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32508
      sha256: "db95883ad4b41b9a9b46ff5f5000240a0f018bd422b6c3bd5da5d0ffd2b995c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.191667, -16.835, -67.6625, -16.264167]
---

# Límite de la Cuenca Alta Río La Paz (Plan Director de la Cuenca Alta del Río La Paz)

El mapa representa el límite de la Cuenca Alta Rio La Paz, generado en el marco del Plan Director de la Cuenca Alta del rio La Paz (PDC).

## Ficha técnica

- **Capa original:** `infospie:layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.191667, -16.835, -67.6625, -16.264167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_limite_de_la_cuenca_alta_rio_la_pa_7a88425a45d4`).
[^metadata]: Metadatos de infospie:layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_limite_de_la_cuenca_alta_rio_la_paz_plan_director_jnbc9/datapackage.json`).
