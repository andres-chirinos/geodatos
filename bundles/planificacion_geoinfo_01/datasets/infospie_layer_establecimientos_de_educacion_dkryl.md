---
type: "Dataset"
title: "Establecimientos de Educación"
description: "El mapa muestra la ubicación de los establecimientos educativos (Escuelas, colegios y centros educativos) en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_educacion_dkryl/metadata.json"
    title: "Metadatos de infospie:layer_establecimientos_de_educacion_dkryl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_educacion_dkryl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de Educación"
    alt_label:
      - "infospie:layer_establecimientos_de_educacion_dkryl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 674186
      sha256: "56ab7de628389c0a72d258df25b6922ec240c1fbc4fb909e0356a504e2e56f32"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6612302
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 308488
      sha256: "7b4da4055306cbee7045aecbf722a61d42af10786de6ec7eb61e0aac9e478eea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_educacion_dkryl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_educacion_dkryl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_educacion_dkryl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -22.851732, -57.705265, -10.032903]
---

# Establecimientos de Educación

El mapa muestra la ubicación de los establecimientos educativos (Escuelas, colegios y centros educativos) en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_establecimientos_de_educacion_dkryl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15986
- **Extensión WGS84:** `[-69.564774, -22.851732, -57.705265, -10.032903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_educacion_dkryl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_educacion_dkryl`).
[^metadata]: Metadatos de infospie:layer_establecimientos_de_educacion_dkryl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_educacion_dkryl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_educacion_dkryl/datapackage.json`).
