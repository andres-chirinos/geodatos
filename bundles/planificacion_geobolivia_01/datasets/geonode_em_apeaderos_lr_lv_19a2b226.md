---
type: "Dataset"
title: "Apeaderos (Paradas) de la Linea Roja y Verde del Tren Metropolitano de Cochabamba"
description: "Apeaderos (Paradas) de la Liena Roja y Verde del Tren Metropolitano de Cochabamba"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_em_apeaderos_lr_lv_19a2b226/metadata.json"
    title: "Metadatos de geonode:em_apeaderos_lr_lv_19a2b226 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_em_apeaderos_lr_lv_19a2b226/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Apeaderos (Paradas) de la Linea Roja y Verde del Tren Metropolitano de Cochabamba"
    alt_label:
      - "geonode:em_apeaderos_lr_lv_19a2b226"
      - "geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5862
      sha256: "85862369b2cf0479b25f972eb1e09692d82587d888ffd2d4d29b37e7290b7fa9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12158
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23935
      sha256: "88bddc4d1387a291fd1850384e8662dd881fb887828ac47682a8efebe1c3bbe2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_em_apeaderos_lr_lv_19a2b226/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_em_apeaderos_lr_lv_19a2b226/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_em_apeaderos_lr_lv_19a2b226/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.331492, -17.473113, -66.118479, -17.398642]
---

# Apeaderos (Paradas) de la Linea Roja y Verde del Tren Metropolitano de Cochabamba

Apeaderos (Paradas) de la Liena Roja y Verde del Tren Metropolitano de Cochabamba

## Ficha técnica

- **Capa original:** `geonode:em_apeaderos_lr_lv_19a2b226`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-66.331492, -17.473113, -66.118479, -17.398642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_em_apeaderos_lr_lv_19a2b226/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_em_apeaderos_lr_lv_19a2b226`).
[^metadata]: Metadatos de geonode:em_apeaderos_lr_lv_19a2b226 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_em_apeaderos_lr_lv_19a2b226/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_em_apeaderos_lr_lv_19a2b226/datapackage.json`).
