---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - ríos Bolivia"
description: "Muestra la georreferenciación de la red hídrica del Plan Director de la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_rios_e63fe9df/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_rios_e63fe9df en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_rios_e63fe9df/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - ríos Bolivia"
    alt_label:
      - "geonode:cguadalquivir_rios_e63fe9df"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1175849
      sha256: "74feea9d4067791bcab8bfd12183c320fb41ed0c9b555fdfb7c256959ee0f807"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2731624
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 300427
      sha256: "a4c93fae8b193a3f0e4add381d968c857a76a7013b8afc3c2adb243aea9a4d82"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_rios_e63fe9df/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_rios_e63fe9df/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_rios_e63fe9df/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.046562, -22.055952, -64.404068, -21.216383]
---

# Plan Director de la Cuenca Río Guadalquivir - ríos Bolivia

Muestra la georreferenciación de la red hídrica del Plan Director de la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_rios_e63fe9df`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1678
- **Extensión WGS84:** `[-65.046562, -22.055952, -64.404068, -21.216383]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_rios_e63fe9df/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_rios_e63fe9df`).
[^metadata]: Metadatos de geonode:cguadalquivir_rios_e63fe9df en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_rios_e63fe9df/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_rios_e63fe9df/datapackage.json`).
