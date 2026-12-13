---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Isoyetas, Bolivia"
description: "Muestra la distribución espacial de Isoyetas (Precipitación) del Plan Director de la Cuenca del Río Guadalquivir, que va desde 500 a 1350 mm. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_isoyetas_430a0060/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_isoyetas_430a0060 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_isoyetas_430a0060/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Isoyetas, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_isoyetas_430a0060"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 101670
      sha256: "74d8139183d51bacce04d665e565467820fa18828915df58d10c196e3ee775d8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 308757
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71849
      sha256: "8a57de9197655034c9acb614c0a22cc09792c11e852fb4598b8eb9c5618735e3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_isoyetas_430a0060/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_isoyetas_430a0060/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_isoyetas_430a0060/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.037292, -22.059998, -64.410327, -21.215684]
---

# Plan Director de la Cuenca Río Guadalquivir - Isoyetas, Bolivia

Muestra la distribución espacial de Isoyetas (Precipitación) del Plan Director de la Cuenca del Río Guadalquivir, que va desde 500 a 1350 mm. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_isoyetas_430a0060`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-65.037292, -22.059998, -64.410327, -21.215684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_isoyetas_430a0060/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_isoyetas_430a0060`).
[^metadata]: Metadatos de geonode:cguadalquivir_isoyetas_430a0060 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_isoyetas_430a0060/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_isoyetas_430a0060/datapackage.json`).
