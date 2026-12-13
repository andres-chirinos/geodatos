---
type: "Dataset"
title: "Granizada curahuara"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_granizada_curahuara_013f3023/metadata.json"
    title: "Metadatos de geonode:granizada_curahuara_013f3023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_granizada_curahuara_013f3023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Granizada curahuara"
    alt_label:
      - "geonode:granizada_curahuara_013f3023"
      - "geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34466
      sha256: "a017ae7fba2613c0bc346548c90b7fc9685660ee69de4c96fb964805186a71de"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 83690
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35144
      sha256: "7c1835d7417b6652d0ad2463c0233dbd42e5afb0b4788b00eb03d7fd42f37d64"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_granizada_curahuara_013f3023/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_granizada_curahuara_013f3023/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_granizada_curahuara_013f3023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.141271, -18.267692, -68.289231, -17.590064]
---

# Granizada curahuara

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:granizada_curahuara_013f3023`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.141271, -18.267692, -68.289231, -17.590064]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_granizada_curahuara_013f3023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_granizada_curahuara_013f3023`).
[^metadata]: Metadatos de geonode:granizada_curahuara_013f3023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_granizada_curahuara_013f3023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_granizada_curahuara_013f3023/datapackage.json`).
