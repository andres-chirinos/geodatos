---
type: "Dataset"
title: "Pasarela"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasarela_cfa770c6/metadata.json"
    title: "Metadatos de geonode:pasarela_cfa770c6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasarela_cfa770c6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pasarela"
    alt_label:
      - "geonode:pasarela_cfa770c6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2049
      sha256: "0f0fb0b6b1df011e6a4f9e0af0ca94e4e38ed6135a2ce20ad42a7b26a4d972d1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1311
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16967
      sha256: "f433febc8ed6a4e36ce8b1253128408f4fec0b22375a76f177117327225627e8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasarela_cfa770c6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasarela_cfa770c6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasarela_cfa770c6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.118615, -17.968299, -67.106624, -17.961225]
---

# Pasarela

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pasarela_cfa770c6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-67.118615, -17.968299, -67.106624, -17.961225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasarela_cfa770c6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pasarela_cfa770c6`).
[^metadata]: Metadatos de geonode:pasarela_cfa770c6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasarela_cfa770c6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasarela_cfa770c6/datapackage.json`).
