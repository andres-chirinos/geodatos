---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Concesiones Mineras, Bolivia"
description: "Muestra las Coberturas de Concesiones Mineras de SERGEOTECMIN. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_concesion_minera_a218746c/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_concesion_minera_a218746c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_concesion_minera_a218746c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Concesiones Mineras, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_concesion_minera_a218746c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5412
      sha256: "cfb2115c7bdb8a505252d84e91d8dd39c2bcef6524efbacc9fc973e71e476976"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8492
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22687
      sha256: "c43417bc3c7f05ce21b2e8dbf14194d8714f088bd40eb7e516e7f01daa156315"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_concesion_minera_a218746c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_concesion_minera_a218746c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_concesion_minera_a218746c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.805441, -21.623071, -64.467165, -21.413875]
---

# Plan Director de la Cuenca Río Guadalquivir - Concesiones Mineras, Bolivia

Muestra las Coberturas de Concesiones Mineras de SERGEOTECMIN. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_concesion_minera_a218746c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-64.805441, -21.623071, -64.467165, -21.413875]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_concesion_minera_a218746c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_concesion_minera_a218746c`).
[^metadata]: Metadatos de geonode:cguadalquivir_concesion_minera_a218746c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_concesion_minera_a218746c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_concesion_minera_a218746c/datapackage.json`).
