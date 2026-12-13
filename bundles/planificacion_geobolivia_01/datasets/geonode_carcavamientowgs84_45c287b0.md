---
type: "Dataset"
title: "Áreas con Procesos de Carcavamiento del Municipio de La Paz (2013)"
description: "Información geoespacial de áreas que presentan cárcavas que son los socavones producidos en rocas y suelos de lugares con pendiente a causa de las avenidas de agua de lluvia. Estas producen la llamada erosión remontante. Se producen tan sólo en el sustrato de tipo arcilloso, si hay dos o más cárcav…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carcavamientowgs84_45c287b0/metadata.json"
    title: "Metadatos de geonode:carcavamientowgs84_45c287b0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carcavamientowgs84_45c287b0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas con Procesos de Carcavamiento del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:carcavamientowgs84_45c287b0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2264757
      sha256: "e4d714cf76e22767e42465427e89c3dbe379408eefac0f28b39af904bb503f25"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7280574
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 446579
      sha256: "98fe3ee35f4935762c69946216e538b46bee0943c76caff7e917eab4728afc88"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carcavamientowgs84_45c287b0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carcavamientowgs84_45c287b0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carcavamientowgs84_45c287b0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1643, -16.562908, -68.025269, -16.431562]
---

# Áreas con Procesos de Carcavamiento del Municipio de La Paz (2013)

Información geoespacial de áreas que presentan cárcavas que son los socavones producidos en rocas y suelos de lugares con pendiente a causa de las avenidas de agua de lluvia. Estas producen la llamada erosión remontante. Se producen tan sólo en el sustrato de tipo arcilloso, si hay dos o más cárcavas que avanzan paralelas en línea recta se llama rills. Se concretan, normalmente, en abarrancamientos formados en los materiales blandos por el agua de arroyada que, cuando falta una cobertura vegetal suficiente, ataca las pendientes excavando largos surcos de bordes vivos,en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:carcavamientowgs84_45c287b0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9717
- **Extensión WGS84:** `[-68.1643, -16.562908, -68.025269, -16.431562]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carcavamientowgs84_45c287b0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carcavamientowgs84_45c287b0`).
[^metadata]: Metadatos de geonode:carcavamientowgs84_45c287b0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carcavamientowgs84_45c287b0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carcavamientowgs84_45c287b0/datapackage.json`).
