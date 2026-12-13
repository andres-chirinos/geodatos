---
type: "Dataset"
title: "Layer 17 uc condor"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_17_uc_condor_3978858e/metadata.json"
    title: "Metadatos de geonode:layer_17_uc_condor_3978858e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_17_uc_condor_3978858e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Layer 17 uc condor"
    alt_label:
      - "geonode:layer_17_uc_condor_3978858e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 141017
      sha256: "938308266ff1a2447652addf390f583d2e1c42947df7dbf35972cd3da3909306"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 490262
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40185
      sha256: "09ec497f658c02cb5cc6b84816c63f7050eb85ab95a58eb0f3af48f84ede571e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_17_uc_condor_3978858e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_17_uc_condor_3978858e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_17_uc_condor_3978858e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.262625, -22.906219, -63.093138, -14.484618]
---

# Layer 17 uc condor

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_17_uc_condor_3978858e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:3395`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.262625, -22.906219, -63.093138, -14.484618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_17_uc_condor_3978858e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_17_uc_condor_3978858e`).
[^metadata]: Metadatos de geonode:layer_17_uc_condor_3978858e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_17_uc_condor_3978858e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_17_uc_condor_3978858e/datapackage.json`).
