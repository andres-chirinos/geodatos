---
type: "Dataset"
title: "Cantidad de Familias afectadas por lluvia el año (2023)"
description: "Representa la cantidad de viviendas afectadas por lluvias el año 2023, esta información fue generada por el Viceministerio de Defensa Civil."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2023_1c959ef6/metadata.json"
    title: "Metadatos de geonode:afectacion_lluvia_2023_1c959ef6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2023_1c959ef6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cantidad de Familias afectadas por lluvia el año (2023)"
    alt_label:
      - "geonode:afectacion_lluvia_2023_1c959ef6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8255859
      sha256: "1f124af4be6052eab623e9e7be0d20bdea2d4dbccfd7ecbd83f20273e127c29e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27800170
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1976177
      sha256: "f5590f248a492e5b88732b7290de1574608c64f44a37fad40945a2e15044ebb0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2023_1c959ef6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2023_1c959ef6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2023_1c959ef6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cantidad de Familias afectadas por lluvia el año (2023)

Representa la cantidad de viviendas afectadas por lluvias el año 2023, esta información fue generada por el Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `geonode:afectacion_lluvia_2023_1c959ef6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2023_1c959ef6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2023_1c959ef6`).
[^metadata]: Metadatos de geonode:afectacion_lluvia_2023_1c959ef6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2023_1c959ef6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2023_1c959ef6/datapackage.json`).
