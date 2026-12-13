---
type: "Dataset"
title: "Uso territorial — indicadores ICCOM (2022)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_uso_6f00c683/metadata.json"
    title: "Metadatos de geonode:layer_2022_iccom_uso_6f00c683 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_uso_6f00c683/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso territorial — indicadores ICCOM (2022)"
    alt_label:
      - "geonode:layer_2022_iccom_uso_6f00c683"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1633779
      sha256: "9bc938a1e75c2501cf557e9133a4c6c2bd0cf138c2d22ad8aff53994cc4a3b29"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18779019
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 849458
      sha256: "e80ac16e39638e0d9b025f7276c2fca856173cd888bcfe7e089930ea45c852c3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_uso_6f00c683/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_uso_6f00c683/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_uso_6f00c683/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Uso territorial — indicadores ICCOM (2022)

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_2022_iccom_uso_6f00c683`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44786
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_uso_6f00c683/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_uso_6f00c683`).
[^metadata]: Metadatos de geonode:layer_2022_iccom_uso_6f00c683 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_uso_6f00c683/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_uso_6f00c683/datapackage.json`).
