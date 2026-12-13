---
type: "Dataset"
title: "Erosión de suelos de los valles interandinos del departamento de La Paz (2000)"
description: "Información geoespacial del proceso de erosión, caracterizado por el arrastre del suelo por acción del agua o del viento - hídrica o eólica - o como un proceso de desprendimiento y arrastre del suelo. Producido por el proyecto ZONISIG (Zonificación Agroecológica y Socioeconomica de los Valles Inter…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_erosion2000_e549a367/metadata.json"
    title: "Metadatos de geonode:lp_vi_erosion2000_e549a367 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_erosion2000_e549a367/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Erosión de suelos de los valles interandinos del departamento de La Paz (2000)"
    alt_label:
      - "geonode:lp_vi_erosion2000_e549a367"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 138220
      sha256: "25286c376c68056dc81ecd90b8d492dc4d047dafdaac0f76ce966fc8cb4f2712"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 416081
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100322
      sha256: "f46bcf533c684d60268448394171afb50fd3b85330003ba3fab83c79fc62ea73"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_erosion2000_e549a367/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_erosion2000_e549a367/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_erosion2000_e549a367/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241655, -17.637734, -66.764239, -14.454931]
---

# Erosión de suelos de los valles interandinos del departamento de La Paz (2000)

Información geoespacial del proceso de erosión, caracterizado por el arrastre del suelo por acción del agua o del viento - hídrica o eólica - o como un proceso de desprendimiento y arrastre del suelo. Producido por el proyecto ZONISIG (Zonificación Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000. Escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_erosion2000_e549a367`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-69.241655, -17.637734, -66.764239, -14.454931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_erosion2000_e549a367/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_erosion2000_e549a367`).
[^metadata]: Metadatos de geonode:lp_vi_erosion2000_e549a367 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_erosion2000_e549a367/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_erosion2000_e549a367/datapackage.json`).
