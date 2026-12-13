---
type: "Dataset"
title: "F calor200"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor200_b900dead/metadata.json"
    title: "Metadatos de geonode:f_calor200_b900dead en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor200_b900dead/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "F calor200"
    alt_label:
      - "geonode:f_calor200_b900dead"
      - "geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 720970
      sha256: "7f0cd09c149440ee71937997fa4207a79f0310130bd1d7e40d13035fd086b511"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8950578
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 272575
      sha256: "d30885eb9b4ff1f79489261b9b4ead138f3a6d00eab998c305f605645d931df8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor200_b900dead/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor200_b900dead/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor200_b900dead/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.991667, -22.835, -57.588333, -9.755]
---

# F calor200

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:f_calor200_b900dead`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14173
- **Extensión WGS84:** `[-69.991667, -22.835, -57.588333, -9.755]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor200_b900dead/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_f_calor200_b900dead`).
[^metadata]: Metadatos de geonode:f_calor200_b900dead en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor200_b900dead/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_f_calor200_b900dead/datapackage.json`).
