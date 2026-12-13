---
type: "Dataset"
title: "Estaciones Hidrológicas del Estado Plurinacional de Bolivia (2015)"
description: "Información geoespacial de la distribución de las estaciones hidrológicas que son instalaciones destinadas a medir y registrar regularmente diversas variables hidrologicas de los ríos del territorio nacional. Elaborado por el Servicio Nacional de Metereología e Hidrología, hasta el 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_hidrologicas_1d5676f0/metadata.json"
    title: "Metadatos de geonode:estaciones_hidrologicas_1d5676f0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_hidrologicas_1d5676f0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Hidrológicas del Estado Plurinacional de Bolivia (2015)"
    alt_label:
      - "geonode:estaciones_hidrologicas_1d5676f0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7852
      sha256: "b088f9c7d8cfdd1efc9d9862250eb30eb3823ddf4d6754d68291300063780c23"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18619
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23166
      sha256: "f84ad762bc6ff79ed459aa92cee902d0e0f987e01c784b8e877b6110476f6f52"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_hidrologicas_1d5676f0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_hidrologicas_1d5676f0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_hidrologicas_1d5676f0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4539, -21.5617, -57.7194, -10.5372]
---

# Estaciones Hidrológicas del Estado Plurinacional de Bolivia (2015)

Información geoespacial de la distribución de las estaciones hidrológicas que son instalaciones destinadas a medir y registrar regularmente diversas variables hidrologicas de los ríos del territorio nacional. Elaborado por el Servicio Nacional de Metereología e Hidrología, hasta el 2015.

## Ficha técnica

- **Capa original:** `geonode:estaciones_hidrologicas_1d5676f0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-69.4539, -21.5617, -57.7194, -10.5372]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_hidrologicas_1d5676f0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_hidrologicas_1d5676f0`).
[^metadata]: Metadatos de geonode:estaciones_hidrologicas_1d5676f0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_hidrologicas_1d5676f0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_hidrologicas_1d5676f0/datapackage.json`).
