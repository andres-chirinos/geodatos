---
type: "Dataset"
title: "Estaciones Hidrológicas Anexadas al OBP-TDPS"
description: "Representa las estaciones hidrológicas cuya información se encuentra anexada al Observatorio Binacional Permanente del Sistema Hídrico TDPS."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cli_est_hidrologicas_02ab1f95/metadata.json"
    title: "Metadatos de geonode:cli_est_hidrologicas_02ab1f95 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cli_est_hidrologicas_02ab1f95/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Hidrológicas Anexadas al OBP-TDPS"
    alt_label:
      - "geonode:cli_est_hidrologicas_02ab1f95"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3511
      sha256: "74ceea9cb4672438d26f805a0257b0955ed10bbda69fdb276fd626f9cfb27f10"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1005
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17962
      sha256: "56998ed5cb451c2852cab46aee3d7647d9bc8a3aabf7e18de6925c2082c09516"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cli_est_hidrologicas_02ab1f95/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cli_est_hidrologicas_02ab1f95/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cli_est_hidrologicas_02ab1f95/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.03743, -18.144438, -67.089837, -16.566033]
---

# Estaciones Hidrológicas Anexadas al OBP-TDPS

Representa las estaciones hidrológicas cuya información se encuentra anexada al Observatorio Binacional Permanente del Sistema Hídrico TDPS.

## Ficha técnica

- **Capa original:** `geonode:cli_est_hidrologicas_02ab1f95`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-69.03743, -18.144438, -67.089837, -16.566033]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cli_est_hidrologicas_02ab1f95/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cli_est_hidrologicas_02ab1f95`).
[^metadata]: Metadatos de geonode:cli_est_hidrologicas_02ab1f95 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cli_est_hidrologicas_02ab1f95/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cli_est_hidrologicas_02ab1f95/datapackage.json`).
