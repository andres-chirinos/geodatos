---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Límite Cuenca, Bolivia"
description: "Información geoespacial del límite de la unidad hidrográfica del Plan Director de la Cuenca del Río Guadalquivir, con una área aproximada de 3.194,68 Km2. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_limite_cuenca_beed3b44/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_limite_cuenca_beed3b44 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_limite_cuenca_beed3b44/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Límite Cuenca, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_limite_cuenca_beed3b44"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118102
      sha256: "9586c6020404911138251b57961c6d86cada4ed33a389ca7543c3193663382ef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 310554
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42706
      sha256: "5ae8983daafced66762f1840ffd9ad9f0c407a5711d0b174384ad4856db914ba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_limite_cuenca_beed3b44/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_limite_cuenca_beed3b44/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_limite_cuenca_beed3b44/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director de la Cuenca Río Guadalquivir - Límite Cuenca, Bolivia

Información geoespacial del límite de la unidad hidrográfica del Plan Director de la Cuenca del Río Guadalquivir, con una área aproximada de 3.194,68 Km2. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_limite_cuenca_beed3b44`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_limite_cuenca_beed3b44/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_limite_cuenca_beed3b44`).
[^metadata]: Metadatos de geonode:cguadalquivir_limite_cuenca_beed3b44 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_limite_cuenca_beed3b44/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_limite_cuenca_beed3b44/datapackage.json`).
