---
type: "Dataset"
title: "Caudales de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
description: "El mapa presenta la capa de caudales modelados en los rios generada en el marco del Plan Director de la Cuenca Alta del rio La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v/metadata.json"
    title: "Metadatos de infospie:layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Caudales de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
    alt_label:
      - "infospie:layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33099
      sha256: "c7083bb4ebf0a716d96deef14a164030ebb8c3ef493543e2e45326ee95587fc3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 272622
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58753
      sha256: "41cfff3f5a1c81f18e8b0c65028fdb1eb0ad8967c6f512c114d15ae0cae1979b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.182917, -16.82375, -67.62625, -16.30125]
---

# Caudales de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)

El mapa presenta la capa de caudales modelados en los rios generada en el marco del Plan Director de la Cuenca Alta del rio La Paz.

## Ficha técnica

- **Capa original:** `infospie:layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 278
- **Extensión WGS84:** `[-68.182917, -16.82375, -67.62625, -16.30125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudales_de_la_cuenca_alta_rio_la_4f9679d86e77`).
[^metadata]: Metadatos de infospie:layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudales_de_la_cuenca_alta_rio_la_paz_plan_direct_gw95v/datapackage.json`).
