---
type: "Dataset"
title: "Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia (2013)"
description: "Información geoespacial de la distribución espacial de los puntos de atención (Agencias, oficinas, ventanillas de atención y cajeros automáticos) de las entidades financieras conocidas como \"Mutuales\" las cuales ofrecen servicios de ahorro y préstamo para viviendas en Bolivia. Elaborado por la Auto…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_mutuales_2013_3091ee2d/metadata.json"
    title: "Metadatos de geonode:asfi_mutuales_2013_3091ee2d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_mutuales_2013_3091ee2d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia (2013)"
    alt_label:
      - "geonode:asfi_mutuales_2013_3091ee2d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14613
      sha256: "26d00d60ad899e5db225b18d5eb6d0c59365e7f56c5426004418a8fa4f4be47e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56354
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25453
      sha256: "5ef05dcd690bebff0747b05162fbcfd57b4bc960a7a3253ad1351bd9f9f0b753"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_mutuales_2013_3091ee2d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_mutuales_2013_3091ee2d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_mutuales_2013_3091ee2d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.754239, -22.089606, -63.134817, -10.810592]
---

# Ubicación de mutuales de ahorro y préstamo para la vivienda en Bolivia (2013)

Información geoespacial de la distribución espacial de los puntos de atención (Agencias, oficinas, ventanillas de atención y cajeros automáticos) de las entidades financieras conocidas como "Mutuales" las cuales ofrecen servicios de ahorro y préstamo para viviendas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:asfi_mutuales_2013_3091ee2d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 111
- **Extensión WGS84:** `[-68.754239, -22.089606, -63.134817, -10.810592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_mutuales_2013_3091ee2d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_mutuales_2013_3091ee2d`).
[^metadata]: Metadatos de geonode:asfi_mutuales_2013_3091ee2d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_mutuales_2013_3091ee2d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_mutuales_2013_3091ee2d/datapackage.json`).
