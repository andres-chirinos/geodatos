---
type: "Dataset"
title: "LUU 21/04/2022"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_21042022_2da3e6af/metadata.json"
    title: "Metadatos de geonode:luu_21042022_2da3e6af en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_21042022_2da3e6af/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LUU 21/04/2022"
    alt_label:
      - "geonode:luu_21042022_2da3e6af"
      - "geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 991794
      sha256: "3634d20788be5d6d10a54d2790d7d7e8464e0e0bd87870829f1b70b4bd679d68"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2556835
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 153035
      sha256: "28bfc59e5be312226d375f864f0c7e1fc613721e7c51962e1995b06bd0a4b419"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_21042022_2da3e6af/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_21042022_2da3e6af/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_21042022_2da3e6af/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.146457, -18.190084, -67.031683, -18.030669]
---

# LUU 21/04/2022

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:luu_21042022_2da3e6af`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.146457, -18.190084, -67.031683, -18.030669]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_21042022_2da3e6af/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_luu_21042022_2da3e6af`).
[^metadata]: Metadatos de geonode:luu_21042022_2da3e6af en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_21042022_2da3e6af/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_21042022_2da3e6af/datapackage.json`).
