---
type: "Dataset"
title: "Humedales de Bolivia (2009)"
description: "Información geoespacial sobre la distribución y ubicación de los humedales en Bolivia. Generalmente identificados como áreas que se inundan temporariamente, donde la napa freática aflora en la superficie o en suelos de baja permeabilidad cubiertos por agua poco profunda. Publicado por la Universida…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_humedales_7c4968f1/metadata.json"
    title: "Metadatos de geonode:humedales_7c4968f1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_humedales_7c4968f1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Humedales de Bolivia (2009)"
    alt_label:
      - "geonode:humedales_7c4968f1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 162464
      sha256: "a8ce5ec1456f807d696ab72969787f8113501a076a56a161a75388257c13a715"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 358779
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 69000
      sha256: "f83bfd50ab5a18f2e812ee771c00a5ae27009efcde0221e265bb734b01cc6df9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_humedales_7c4968f1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_humedales_7c4968f1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_humedales_7c4968f1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.800568, -20.155348, -57.639321, -10.8821]
---

# Humedales de Bolivia (2009)

Información geoespacial sobre la distribución y ubicación de los humedales en Bolivia. Generalmente identificados como áreas que se inundan temporariamente, donde la napa freática aflora en la superficie o en suelos de baja permeabilidad cubiertos por agua poco profunda. Publicado por la Universidad de Texas y elaborado por el Sistema de Información Territorial de Apoyo a la Producción SITAP es el subsistema dependiente de la Unidad de Análisis Productivo UDAPRO que administra y gestiona las bases de información geográfica en el año 2009.

## Ficha técnica

- **Capa original:** `geonode:humedales_7c4968f1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 123
- **Extensión WGS84:** `[-68.800568, -20.155348, -57.639321, -10.8821]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_humedales_7c4968f1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_humedales_7c4968f1`).
[^metadata]: Metadatos de geonode:humedales_7c4968f1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_humedales_7c4968f1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_humedales_7c4968f1/datapackage.json`).
