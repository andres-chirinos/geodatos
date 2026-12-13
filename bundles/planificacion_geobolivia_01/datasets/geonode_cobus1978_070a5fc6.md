---
type: "Dataset"
title: "Cobus1978"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobus1978_070a5fc6/metadata.json"
    title: "Metadatos de geonode:cobus1978_070a5fc6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobus1978_070a5fc6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobus1978"
    alt_label:
      - "geonode:cobus1978_070a5fc6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2501725
      sha256: "a2f4045230b36c06f246c61090cf03f9857536fa71249ee5b021ccde809f414e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8526652
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1515140
      sha256: "7db9fae3e7a4cf4357088588cf35863995df54047be1c1a2c988fab548ffef16"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobus1978_070a5fc6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobus1978_070a5fc6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobus1978_070a5fc6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.917968, -57.428347, -9.656507]
---

# Cobus1978

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:cobus1978_070a5fc6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1806
- **Extensión WGS84:** `[-70.040303, -22.917968, -57.428347, -9.656507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobus1978_070a5fc6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobus1978_070a5fc6`).
[^metadata]: Metadatos de geonode:cobus1978_070a5fc6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobus1978_070a5fc6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobus1978_070a5fc6/datapackage.json`).
