---
type: "Dataset"
title: "Ubicación de entidades bancarias en Bolivia (2013)"
description: "Información geoespacial de la distribución espacial de oficinas, agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de S…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_2013_2ccbf9de/metadata.json"
    title: "Metadatos de geonode:asfi_iefs_2013_2ccbf9de en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_2013_2ccbf9de/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de entidades bancarias en Bolivia (2013)"
    alt_label:
      - "geonode:asfi_iefs_2013_2ccbf9de"
      - "geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 291325
      sha256: "95348261c23c4e3effcfcde7bde245d2e1c1de25e57a13c46334f8379d3fed3f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2060682
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72036
      sha256: "148162c8351db5dba270400bc95a8baa82e49e82020f953479094cb3d5e9936a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_2013_2ccbf9de/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_2013_2ccbf9de/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_2013_2ccbf9de/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.735189, -57.708011, -10.808228]
---

# Ubicación de entidades bancarias en Bolivia (2013)

Información geoespacial de la distribución espacial de oficinas, agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:asfi_iefs_2013_2ccbf9de`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3900
- **Extensión WGS84:** `[-69.448425, -22.735189, -57.708011, -10.808228]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_2013_2ccbf9de/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_2013_2ccbf9de`).
[^metadata]: Metadatos de geonode:asfi_iefs_2013_2ccbf9de en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_2013_2ccbf9de/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_2013_2ccbf9de/datapackage.json`).
