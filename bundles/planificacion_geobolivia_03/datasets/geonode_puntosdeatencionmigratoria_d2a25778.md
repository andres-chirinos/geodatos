---
type: "Dataset"
title: "Puntos de atención migratoria en Bolivia (2012)"
description: "Información geoespacial que muestra los puntos de atención migratoria a nivel nacional en el Estado Plurinacional de Bolivia, mismos que se encuentran bajo control de la Dirección General de Migración, destinados al registro de ingreso, permanencia y salida de ciudadanos nacionales y extranjeros en…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntosdeatencionmigratoria_d2a25778/metadata.json"
    title: "Metadatos de geonode:puntosdeatencionmigratoria_d2a25778 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntosdeatencionmigratoria_d2a25778/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de atención migratoria en Bolivia (2012)"
    alt_label:
      - "geonode:puntosdeatencionmigratoria_d2a25778"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5639
      sha256: "9080973af5be0f3bfb682466bdca986eb182b63734111d8047bb1f9d4822685a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11394
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21514
      sha256: "b8e79ec0da5be63d58ec86916d0d214d43377071cce876c74c7293cfb881dbc0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntosdeatencionmigratoria_d2a25778/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntosdeatencionmigratoria_d2a25778/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntosdeatencionmigratoria_d2a25778/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4787, -22.903594, -57.708739, -10.80825]
---

# Puntos de atención migratoria en Bolivia (2012)

Información geoespacial que muestra los puntos de atención migratoria a nivel nacional en el Estado Plurinacional de Bolivia, mismos que se encuentran bajo control de la Dirección General de Migración, destinados al registro de ingreso, permanencia y salida de ciudadanos nacionales y extranjeros en territorio boliviano. Procesada por técnicos de GeoBolivia en base a datos del Ministerio de Gobierno del año 2012.

## Ficha técnica

- **Capa original:** `geonode:puntosdeatencionmigratoria_d2a25778`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.4787, -22.903594, -57.708739, -10.80825]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntosdeatencionmigratoria_d2a25778/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntosdeatencionmigratoria_d2a25778`).
[^metadata]: Metadatos de geonode:puntosdeatencionmigratoria_d2a25778 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntosdeatencionmigratoria_d2a25778/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntosdeatencionmigratoria_d2a25778/datapackage.json`).
