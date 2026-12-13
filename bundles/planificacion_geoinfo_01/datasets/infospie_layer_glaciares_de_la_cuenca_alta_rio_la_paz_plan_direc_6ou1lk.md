---
type: "Dataset"
title: "Glaciares de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
description: "El mapa muestra los polígonos de áreas glaciares en la cuenca alta del rio La Paz esta información fue generada en el marco del Plan Director de la Cuenca Alta del rio La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk/metadata.json"
    title: "Metadatos de infospie:layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Glaciares de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
    alt_label:
      - "infospie:layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 101222
      sha256: "46b2405e74c99446e75ed4645c87d4d111971d66d1e40bb7a8c57196acf1a043"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 292034
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63015
      sha256: "e28f0c79123a7a8c1e194adf74bf52309e683036f3b5639d04ac504da7e93f1a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.173323, -16.686223, -67.730833, -16.264167]
---

# Glaciares de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)

El mapa muestra los polígonos de áreas glaciares en la cuenca alta del rio La Paz esta información fue generada en el marco del Plan Director de la Cuenca Alta del rio La Paz.

## Ficha técnica

- **Capa original:** `infospie:layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.173323, -16.686223, -67.730833, -16.264167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_glaciares_de_la_cuenca_alta_rio_la_e2ed3393474e`).
[^metadata]: Metadatos de infospie:layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_glaciares_de_la_cuenca_alta_rio_la_paz_plan_direc_6ou1lk/datapackage.json`).
