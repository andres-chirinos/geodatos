---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Isoyetas, Bolivia"
description: "Información geoespacial de las isoyetas que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, que van de 350 a 1250 milímetros. La isoyeta o isohieta es una isolínea que une los puntos en un plano cartográfico que presentan la misma precipitación en la unidad de tiempo considerad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_isoyetas_bbcf4e5e/metadata.json"
    title: "Metadatos de geonode:crocha_isoyetas_bbcf4e5e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_isoyetas_bbcf4e5e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Isoyetas, Bolivia"
    alt_label:
      - "geonode:crocha_isoyetas_bbcf4e5e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42224
      sha256: "1b2ae8749236b0f5575686f6ef06c96cac3a665cd9c95e2c8c98d84c6059df3f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 100338
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68721
      sha256: "5f65a2834fbde4463f5df31f1acaa1d64799d4b334777699975830bd276fe3cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_isoyetas_bbcf4e5e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_isoyetas_bbcf4e5e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_isoyetas_bbcf4e5e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.562626, -17.918597, -65.548783, -17.203112]
---

# Plan Director Cuenca Río Rocha - Isoyetas, Bolivia

Información geoespacial de las isoyetas que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, que van de 350 a 1250 milímetros. La isoyeta o isohieta es una isolínea que une los puntos en un plano cartográfico que presentan la misma precipitación en la unidad de tiempo considerada, información del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_isoyetas_bbcf4e5e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-66.562626, -17.918597, -65.548783, -17.203112]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_isoyetas_bbcf4e5e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_isoyetas_bbcf4e5e`).
[^metadata]: Metadatos de geonode:crocha_isoyetas_bbcf4e5e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_isoyetas_bbcf4e5e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_isoyetas_bbcf4e5e/datapackage.json`).
