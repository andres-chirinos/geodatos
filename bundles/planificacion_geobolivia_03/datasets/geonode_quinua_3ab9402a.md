---
type: "Dataset"
title: "Quinua"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_3ab9402a/metadata.json"
    title: "Metadatos de geonode:quinua_3ab9402a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_3ab9402a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Quinua"
    alt_label:
      - "geonode:quinua_3ab9402a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2212308
      sha256: "c857f1530901dc11a2c0826ae1e95ce52e1bbf8ef8f76716112150259a5180f3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5790949
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 452943
      sha256: "15546d94962265fe2a54016ff2025ba6304e8725bacf0852f5e6c39b612464e4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_3ab9402a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_3ab9402a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_3ab9402a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.469058, -22.906453, -64.707607, -15.534784]
---

# Quinua

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:quinua_3ab9402a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 80
- **Extensión WGS84:** `[-69.469058, -22.906453, -64.707607, -15.534784]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_3ab9402a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_3ab9402a`).
[^metadata]: Metadatos de geonode:quinua_3ab9402a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_3ab9402a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_3ab9402a/datapackage.json`).
