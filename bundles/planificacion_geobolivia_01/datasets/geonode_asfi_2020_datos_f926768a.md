---
type: "Dataset"
title: "Asfi 2020 datos"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_2020_datos_f926768a/metadata.json"
    title: "Metadatos de geonode:asfi_2020_datos_f926768a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_2020_datos_f926768a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Asfi 2020 datos"
    alt_label:
      - "geonode:asfi_2020_datos_f926768a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 707066
      sha256: "796a333de1e449afd867bd76af9aefba30bafac8d4d7b901e9354d413227de90"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5110970
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 138395
      sha256: "3c22ea1f8b9ddf80a5387d5cb4f14aa4ffe08a240fa91c6d9954c6e20ef33f1c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_2020_datos_f926768a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_2020_datos_f926768a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_2020_datos_f926768a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.7365, -57.709244, -10.810206]
---

# Asfi 2020 datos

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:asfi_2020_datos_f926768a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8956
- **Extensión WGS84:** `[-69.448425, -22.7365, -57.709244, -10.810206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_2020_datos_f926768a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_2020_datos_f926768a`).
[^metadata]: Metadatos de geonode:asfi_2020_datos_f926768a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_2020_datos_f926768a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_2020_datos_f926768a/datapackage.json`).
