---
type: "Dataset"
title: "Oficinas de Impuestos Nacionales Bolivia (2017)"
description: "Información geoespacial de las oficinas de impuestos nacionales, muestra todas las oficinas en el territorio nacional, con direcciones donde el púbico puede realizar las consultas y los trámites respectivos. La misión institucional es recaudar los recursos provenientes de los impuestos nacionales q…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_impuestos2017_929f2d60/metadata.json"
    title: "Metadatos de geonode:impuestos2017_929f2d60 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_impuestos2017_929f2d60/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oficinas de Impuestos Nacionales Bolivia (2017)"
    alt_label:
      - "geonode:impuestos2017_929f2d60"
      - "geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7733
      sha256: "0137cfa62738e2f2499e7c44c348b4936af052b0d9deeb45cfdbf5c1e0bd05c7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16044
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22673
      sha256: "421cfb88705fe8c8ceb15f7376db05a86fc7b70326595e91da0e1d9b99eebd50"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_impuestos2017_929f2d60/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_impuestos2017_929f2d60/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_impuestos2017_929f2d60/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.08494, -22.73556, -57.79804, -10.8141]
---

# Oficinas de Impuestos Nacionales Bolivia (2017)

Información geoespacial de las oficinas de impuestos nacionales, muestra todas las oficinas en el territorio nacional, con direcciones donde el púbico puede realizar las consultas y los trámites respectivos. La misión institucional es recaudar los recursos provenientes de los impuestos nacionales que el Estado Plurinacional requiere para consolidar el Modelo Económico Social Comunitario Productivo para el Vivir Bien. Información elaborada hasta julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:impuestos2017_929f2d60`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-69.08494, -22.73556, -57.79804, -10.8141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_impuestos2017_929f2d60/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_impuestos2017_929f2d60`).
[^metadata]: Metadatos de geonode:impuestos2017_929f2d60 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_impuestos2017_929f2d60/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_impuestos2017_929f2d60/datapackage.json`).
