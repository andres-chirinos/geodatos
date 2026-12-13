---
type: "Dataset"
title: "Terminales de teleférico en el Municipio de La Paz (2013)"
description: "Información geoespacial de la localización de las terminales de teleférico de las Lineas Roja y Amarilla en la ciudad de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_telefericowgs84_01f77467/metadata.json"
    title: "Metadatos de geonode:terminales_telefericowgs84_01f77467 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_telefericowgs84_01f77467/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Terminales de teleférico en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:terminales_telefericowgs84_01f77467"
      - "geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2039
      sha256: "d17248c3d7ec1b0b2a3a3671ebb68a7c4b8c5df41db9e937149ef06841181348"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 985
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16900
      sha256: "ef5e85b3d6d671d564768903ae16bfc2248c209b27ab9992afb783b74f1f578d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_telefericowgs84_01f77467/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_telefericowgs84_01f77467/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_telefericowgs84_01f77467/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165161, -16.518671, -68.150578, -16.49759]
---

# Terminales de teleférico en el Municipio de La Paz (2013)

Información geoespacial de la localización de las terminales de teleférico de las Lineas Roja y Amarilla en la ciudad de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:terminales_telefericowgs84_01f77467`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.165161, -16.518671, -68.150578, -16.49759]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_telefericowgs84_01f77467/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terminales_telefericowgs84_01f77467`).
[^metadata]: Metadatos de geonode:terminales_telefericowgs84_01f77467 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_telefericowgs84_01f77467/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terminales_telefericowgs84_01f77467/datapackage.json`).
