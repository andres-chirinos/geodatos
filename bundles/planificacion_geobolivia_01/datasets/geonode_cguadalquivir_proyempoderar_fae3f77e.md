---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Proyectos Empoderar, Bolivia"
description: "Información geoespacial de los proyectos de Empoderar en la cuenca del río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_proyempoderar_fae3f77e/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_proyempoderar_fae3f77e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_proyempoderar_fae3f77e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Proyectos Empoderar, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_proyempoderar_fae3f77e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7869
      sha256: "94d078776a2ab86d2e6fcb81ee42b127408e395488eae26987464e4c1f297283"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15312
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22965
      sha256: "36a88a06522fd7a9537b830dd47689cf5d42d6c150fa2c28e20e9001f10ae34f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_proyempoderar_fae3f77e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_proyempoderar_fae3f77e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_proyempoderar_fae3f77e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.818352, -21.840858, -64.606552, -21.285839]
---

# Plan Director de la Cuenca Río Guadalquivir - Proyectos Empoderar, Bolivia

Información geoespacial de los proyectos de Empoderar en la cuenca del río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_proyempoderar_fae3f77e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-64.818352, -21.840858, -64.606552, -21.285839]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_proyempoderar_fae3f77e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_proyempoderar_fae3f77e`).
[^metadata]: Metadatos de geonode:cguadalquivir_proyempoderar_fae3f77e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_proyempoderar_fae3f77e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_proyempoderar_fae3f77e/datapackage.json`).
