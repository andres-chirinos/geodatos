---
type: "Dataset"
title: "Grandes regiones de Bolivia"
description: "Información geoespacial de las cinco grandes regiones que cubren el territorio nacional, definidas en función de sus características físicas, biológicas y climáticas. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) en el año 2012 a escala 1:…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grandes_regiones_47fa6b80/metadata.json"
    title: "Metadatos de geonode:grandes_regiones_47fa6b80 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grandes_regiones_47fa6b80/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grandes regiones de Bolivia"
    alt_label:
      - "geonode:grandes_regiones_47fa6b80"
      - "geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 478839
      sha256: "706a1931d2bf8f5ac63c743bbcb805ba5493b59625cbb4734d7e78211191f5af"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 962232
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97160
      sha256: "d376ebc026bd78146c3abbd756b718893c135502d9fd281821db240020ea0d43"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grandes_regiones_47fa6b80/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grandes_regiones_47fa6b80/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grandes_regiones_47fa6b80/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644495, -22.905969, -57.454167, -9.669053]
---

# Grandes regiones de Bolivia

Información geoespacial de las cinco grandes regiones que cubren el territorio nacional, definidas en función de sus características físicas, biológicas y climáticas. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) en el año 2012 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:grandes_regiones_47fa6b80`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.644495, -22.905969, -57.454167, -9.669053]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grandes_regiones_47fa6b80/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grandes_regiones_47fa6b80`).
[^metadata]: Metadatos de geonode:grandes_regiones_47fa6b80 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grandes_regiones_47fa6b80/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grandes_regiones_47fa6b80/datapackage.json`).
