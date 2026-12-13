---
type: "Dataset"
title: "Bofedales del Estado Plurinacional de Bolivia_ 2016"
description: "Este mapa presenta la distribución y características de los bofedales del territorio nacional. Los Bofedales son un fenómeno natural, por el cual el agua cubre los terrenos, por la ocurrencia de lluvias intensas prolongadas. Elaborado y digitalizado por el Servicio Nacional de Hidrografia Naval."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bofedales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bofedales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bofedales/metadata.json"
    title: "Metadatos de geonode:bofedales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bofedales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bofedales del Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:bofedales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bofedales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bofedales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1023046
      sha256: "f5e40d0c69d11f771b73fdddafd6749159bb58c5be80830f733a8684cb5aa842"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bofedales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1994767
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bofedales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120051
      sha256: "56ea19b05419f04b06af5c0e70c402b407ca4113cfa937ab0a8a744465d837f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bofedales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bofedales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bofedales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.817066, -21.715577, -57.691149, -11.136713]
---

# Bofedales del Estado Plurinacional de Bolivia_ 2016

Este mapa presenta la distribución y características de los bofedales del territorio nacional. Los Bofedales son un fenómeno natural, por el cual el agua cubre los terrenos, por la ocurrencia de lluvias intensas prolongadas. Elaborado y digitalizado por el Servicio Nacional de Hidrografia Naval.

## Ficha técnica

- **Capa original:** `geonode:bofedales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bofedales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bofedales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 126
- **Extensión WGS84:** `[-68.817066, -21.715577, -57.691149, -11.136713]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bofedales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bofedales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bofedales`).
[^metadata]: Metadatos de geonode:bofedales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bofedales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bofedales/datapackage.json`).
