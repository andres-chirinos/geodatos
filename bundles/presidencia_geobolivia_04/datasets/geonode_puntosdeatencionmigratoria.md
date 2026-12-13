---
type: "Dataset"
title: "Puntos de atención migratoria en Bolivia_ 2012"
description: "El mapa muestra los puntos de atención migratoria a nivel nacional en el Estado Plurinacional de Bolivia, mismos que se encuentran bajo control de la Dirección General de Migración, destinados al registro de ingreso, permanencia y salida de ciudadanos nacionales y extranjeros en territorio bolivian…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntosdeatencionmigratoria/metadata.json"
    title: "Metadatos de geonode:puntosdeatencionmigratoria en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntosdeatencionmigratoria/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de atención migratoria en Bolivia_ 2012"
    alt_label:
      - "geonode:puntosdeatencionmigratoria"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5526
      sha256: "483f1fc7cb36a69ff8c9d7a9e35f0f421db1ba368647ae09353cca76ddb77d58"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10941
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21514
      sha256: "b8e79ec0da5be63d58ec86916d0d214d43377071cce876c74c7293cfb881dbc0"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntosdeatencionmigratoria/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntosdeatencionmigratoria/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntosdeatencionmigratoria/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4787, -22.903594, -57.708739, -10.80825]
---

# Puntos de atención migratoria en Bolivia_ 2012

El mapa muestra los puntos de atención migratoria a nivel nacional en el Estado Plurinacional de Bolivia, mismos que se encuentran bajo control de la Dirección General de Migración, destinados al registro de ingreso, permanencia y salida de ciudadanos nacionales y extranjeros en territorio boliviano. Procesada por técnicos de GeoBolivia en base a datos del Ministerio de Gobierno del año 2012.

## Ficha técnica

- **Capa original:** `geonode:puntosdeatencionmigratoria`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.4787, -22.903594, -57.708739, -10.80825]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntosdeatencionmigratoria/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntosdeatencionmigratoria`).
[^metadata]: Metadatos de geonode:puntosdeatencionmigratoria en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntosdeatencionmigratoria/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntosdeatencionmigratoria/datapackage.json`).
