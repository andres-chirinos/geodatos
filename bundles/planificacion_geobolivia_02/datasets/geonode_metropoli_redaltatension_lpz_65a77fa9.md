---
type: "Dataset"
title: "Red de Alta Tensión de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geoespacial de la red de alta tensión para el suministro de energía en la Región Metropolitana del Departamento de La Paz. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, C…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redaltatension_lpz_65a77fa9/metadata.json"
    title: "Metadatos de geonode:metropoli_redaltatension_lpz_65a77fa9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redaltatension_lpz_65a77fa9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Alta Tensión de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_redaltatension_lpz_65a77fa9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48765
      sha256: "4c53e9c04c44d279919dbbb6536ee4b0fd934720aa345425d671d06ba524ab4a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 129263
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50540
      sha256: "9907a23822a452ca60587149c3369f671b106b12e567d63a23bbaf64490aeabb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redaltatension_lpz_65a77fa9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redaltatension_lpz_65a77fa9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redaltatension_lpz_65a77fa9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.95789, -17.26346, -66.878847, -15.285063]
---

# Red de Alta Tensión de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geoespacial de la red de alta tensión para el suministro de energía en la Región Metropolitana del Departamento de La Paz. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_redaltatension_lpz_65a77fa9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-68.95789, -17.26346, -66.878847, -15.285063]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redaltatension_lpz_65a77fa9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redaltatension_lpz_65a77fa9`).
[^metadata]: Metadatos de geonode:metropoli_redaltatension_lpz_65a77fa9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redaltatension_lpz_65a77fa9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redaltatension_lpz_65a77fa9/datapackage.json`).
