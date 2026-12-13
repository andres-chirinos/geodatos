---
type: "Dataset"
title: "Disponibilidad de agua de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
description: "El mapa presenta el reporte de valores adimensionales de la relacion Escorrentia/Precipitacion generado en el marco del Plan Director de la Cuenca Alta del Río La Paz. Los factores desencadenantes de la condición de disponibilidad hídrica en la cuenca como el Clima en sus diferentes variables [prec…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz/metadata.json"
    title: "Metadatos de infospie:layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Disponibilidad de agua de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
    alt_label:
      - "infospie:layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1024728
      sha256: "3ab7f5e31a187f4ab65246edfdbb3ef5b83f316c9354b9813200bfbc29cbf8fb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8114064
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1939227
      sha256: "5289fdd54eb330b0ed0745a3e49d442ad1ea4ff22a6279276b967642ff96b7de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.186667, -16.835, -67.6625, -16.299167]
---

# Disponibilidad de agua de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)

El mapa presenta el reporte de valores adimensionales de la relacion Escorrentia/Precipitacion generado en el marco del Plan Director de la Cuenca Alta del Río La Paz. Los factores desencadenantes de la condición de disponibilidad hídrica en la cuenca como el Clima
en sus diferentes variables [precipitación, temperatura y derivados como granizos, sequia entre otro], a través
del régimen de precipitación y evapotranspiración, condicionan la disponibilidad de agua en toda la
superficie y subsuelo disponible para los diferentes usos por parte de la ciudad y las diferentes comunidades
de la cuenca.

## Ficha técnica

- **Capa original:** `infospie:layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1314
- **Extensión WGS84:** `[-68.186667, -16.835, -67.6625, -16.299167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_disponibilidad_de_agua_de_la_cuenc_a3c79395e214`).
[^metadata]: Metadatos de infospie:layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_disponibilidad_de_agua_de_la_cuenca_alta_rio_la_p_ag5qz/datapackage.json`).
