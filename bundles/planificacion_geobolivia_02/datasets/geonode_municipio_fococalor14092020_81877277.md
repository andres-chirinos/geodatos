---
type: "Dataset"
title: "Número de Focos de Calor por municipio -14/09/2020"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_fococalor14092020_81877277/metadata.json"
    title: "Metadatos de geonode:municipio_fococalor14092020_81877277 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_fococalor14092020_81877277/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Número de Focos de Calor por municipio -14/09/2020"
    alt_label:
      - "geonode:municipio_fococalor14092020_81877277"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 596414
      sha256: "a31f3c9cfbd819352539713bf28a39d1013271e6f0a68f49d98ed9e2ee3e6353"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1378210
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76870
      sha256: "81f575b736ca0cae138a7b7adffeab8b4d4f6793c0704a927ae1d12c28cf07aa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_fococalor14092020_81877277/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_fococalor14092020_81877277/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_fococalor14092020_81877277/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.515781, -18.41661, -57.636517, -11.966491]
---

# Número de Focos de Calor por municipio -14/09/2020

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipio_fococalor14092020_81877277`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.515781, -18.41661, -57.636517, -11.966491]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_fococalor14092020_81877277/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_fococalor14092020_81877277`).
[^metadata]: Metadatos de geonode:municipio_fococalor14092020_81877277 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_fococalor14092020_81877277/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_fococalor14092020_81877277/datapackage.json`).
