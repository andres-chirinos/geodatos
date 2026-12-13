---
type: "Dataset"
title: "Metrópoli est meteorologica La Paz"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_est_meteorologica_lpz_61ef53ca/metadata.json"
    title: "Metadatos de geonode:metropoli_est_meteorologica_lpz_61ef53ca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_est_meteorologica_lpz_61ef53ca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Metrópoli est meteorologica La Paz"
    alt_label:
      - "geonode:metropoli_est_meteorologica_lpz_61ef53ca"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2578
      sha256: "ffb97e84bb4aa660ac5cc10a4b720882ef8fa351171aac439981041e2ccc6469"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 798
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17583
      sha256: "d073534f863781f15cd94ed7580e87512111498a47bebb8e4806dac6ae43f1a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_est_meteorologica_lpz_61ef53ca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_est_meteorologica_lpz_61ef53ca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_est_meteorologica_lpz_61ef53ca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.285996, -16.63354, -68.123333, -16.504722]
---

# Metrópoli est meteorologica La Paz

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:metropoli_est_meteorologica_lpz_61ef53ca`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.285996, -16.63354, -68.123333, -16.504722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_est_meteorologica_lpz_61ef53ca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_est_meteorologica_lpz_61ef53ca`).
[^metadata]: Metadatos de geonode:metropoli_est_meteorologica_lpz_61ef53ca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_est_meteorologica_lpz_61ef53ca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_est_meteorologica_lpz_61ef53ca/datapackage.json`).
