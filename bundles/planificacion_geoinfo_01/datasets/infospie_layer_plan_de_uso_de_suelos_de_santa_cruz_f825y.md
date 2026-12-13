---
type: "Dataset"
title: "Plan de uso de suelos de Santa Cruz"
description: "El mapa presenta el plan de uso de suelos del departamento de Santa Cruz, el cual es un instrumento técnico normativo del ordenamiento territorial que determina las opciones de uso de suelo."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_uso_de_suelos_de_santa_cruz_f825y en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de uso de suelos de Santa Cruz"
    alt_label:
      - "infospie:layer_plan_de_uso_de_suelos_de_santa_cruz_f825y"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 903131
      sha256: "800943968a3c435b62ca8b10d37bf7f6119e37ecd25d32ebc79cfb38639751b9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2921274
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 383415
      sha256: "43e2e852ce8b8c9cb4edc06e3b02bdb2f14ea266d6bc02099a1fec8b89257e13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.841328, -20.468015, -57.452321, -13.492231]
---

# Plan de uso de suelos de Santa Cruz

El mapa presenta el plan de uso de suelos del departamento de Santa Cruz, el cual es un instrumento técnico normativo del ordenamiento territorial que determina las opciones de uso de suelo.

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_uso_de_suelos_de_santa_cruz_f825y`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 332
- **Extensión WGS84:** `[-64.841328, -20.468015, -57.452321, -13.492231]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y`).
[^metadata]: Metadatos de infospie:layer_plan_de_uso_de_suelos_de_santa_cruz_f825y en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_santa_cruz_f825y/datapackage.json`).
