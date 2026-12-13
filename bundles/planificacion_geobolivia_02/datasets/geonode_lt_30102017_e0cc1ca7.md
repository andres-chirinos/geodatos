---
type: "Dataset"
title: "Lt 30/10/2017"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_30102017_e0cc1ca7/metadata.json"
    title: "Metadatos de geonode:lt_30102017_e0cc1ca7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_30102017_e0cc1ca7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lt 30/10/2017"
    alt_label:
      - "geonode:lt_30102017_e0cc1ca7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6728236
      sha256: "cc8e97f1975bd8f2be94cd637d1639f04312095115751a81a08cc79d2fb0b0e4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15940356
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 550731
      sha256: "7c939722c014bd2abc94a266c5b7dedbaf5517af3f782bf20cd5a71ce7e085df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_30102017_e0cc1ca7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_30102017_e0cc1ca7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_30102017_e0cc1ca7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.018301, -16.596244, -68.574149, -15.233559]
---

# Lt 30/10/2017

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:lt_30102017_e0cc1ca7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-70.018301, -16.596244, -68.574149, -15.233559]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_30102017_e0cc1ca7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_30102017_e0cc1ca7`).
[^metadata]: Metadatos de geonode:lt_30102017_e0cc1ca7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_30102017_e0cc1ca7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_30102017_e0cc1ca7/datapackage.json`).
