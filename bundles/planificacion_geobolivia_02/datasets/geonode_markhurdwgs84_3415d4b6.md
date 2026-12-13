---
type: "Dataset"
title: "Markhurd"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_markhurdwgs84_3415d4b6/metadata.json"
    title: "Metadatos de geonode:markhurdwgs84_3415d4b6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_markhurdwgs84_3415d4b6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Markhurd"
    alt_label:
      - "geonode:markhurdwgs84_3415d4b6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 128496
      sha256: "7286f66fd5c13aba5bd1d628b209b0b6fa3688fc94a0f5e6d43fd97060aac5aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 497552
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58843
      sha256: "97b1f5744705c6cf351dbe939f96bcb7b4f838e5d2e52c8b9c16a8123ebeb7fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_markhurdwgs84_3415d4b6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_markhurdwgs84_3415d4b6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_markhurdwgs84_3415d4b6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.159981, -16.555276, -68.049995, -16.468589]
---

# Markhurd

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:markhurdwgs84_3415d4b6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 167
- **Extensión WGS84:** `[-68.159981, -16.555276, -68.049995, -16.468589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_markhurdwgs84_3415d4b6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_markhurdwgs84_3415d4b6`).
[^metadata]: Metadatos de geonode:markhurdwgs84_3415d4b6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_markhurdwgs84_3415d4b6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_markhurdwgs84_3415d4b6/datapackage.json`).
