---
type: "Dataset"
title: "Lagunas en el Municipio de La Paz (2013)"
description: "Información geoespacial de localización de laguna existentes en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lagunaswgs84_5696dd79/metadata.json"
    title: "Metadatos de geonode:lagunaswgs84_5696dd79 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lagunaswgs84_5696dd79/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lagunas en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:lagunaswgs84_5696dd79"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32957
      sha256: "1a67e3d6bd9b4b1a953afa8d139712582fd6d027db0d1e3de1aba59c4209ee2f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 89640
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40359
      sha256: "55f278d4a0e8c4d92034102610f03947775869f8fea83b62b7ac1f797f16a883"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lagunaswgs84_5696dd79/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lagunaswgs84_5696dd79/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lagunaswgs84_5696dd79/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.173885, -16.456431, -67.941696, -16.234713]
---

# Lagunas en el Municipio de La Paz (2013)

Información geoespacial de localización de laguna existentes en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lagunaswgs84_5696dd79`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 72
- **Extensión WGS84:** `[-68.173885, -16.456431, -67.941696, -16.234713]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lagunaswgs84_5696dd79/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lagunaswgs84_5696dd79`).
[^metadata]: Metadatos de geonode:lagunaswgs84_5696dd79 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lagunaswgs84_5696dd79/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lagunaswgs84_5696dd79/datapackage.json`).
