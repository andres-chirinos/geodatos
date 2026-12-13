---
type: "Dataset"
title: "Cantidad de Familias afectadas por lluvia el año (2024)"
description: "Representa la cantidad de viviendas afectadas por lluvias el año 2024, esta información fue generada por el Viceministerio de Defensa Civil."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2024_ab5f0aee/metadata.json"
    title: "Metadatos de geonode:afectacion_lluvia_2024_ab5f0aee en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2024_ab5f0aee/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cantidad de Familias afectadas por lluvia el año (2024)"
    alt_label:
      - "geonode:afectacion_lluvia_2024_ab5f0aee"
      - "geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8257890
      sha256: "87fede4cceab742868717201add1dad1be6e4b389f118af9fa8af4c7c817a609"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27802485
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013060
      sha256: "c105d960abd29e5e434ae3747450ef10374af7f5583316c509f2b95deaae0fb7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2024_ab5f0aee/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2024_ab5f0aee/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2024_ab5f0aee/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cantidad de Familias afectadas por lluvia el año (2024)

Representa la cantidad de viviendas afectadas por lluvias el año 2024, esta información fue generada por el Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `geonode:afectacion_lluvia_2024_ab5f0aee`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2024_ab5f0aee/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2024_ab5f0aee`).
[^metadata]: Metadatos de geonode:afectacion_lluvia_2024_ab5f0aee en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2024_ab5f0aee/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2024_ab5f0aee/datapackage.json`).
