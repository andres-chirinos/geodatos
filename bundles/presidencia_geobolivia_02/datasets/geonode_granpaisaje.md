---
type: "Dataset"
title: "Mapa del gran paisaje fisiografico de Bolivia_ 2002"
description: "En este mapa se pueden observar las diferentes características fisograficas del territorio boliviano, considerando los atributos de geología, vegetación, suelos, zonas de vida de Holdrige, limitaciones y riesgos, identificando las unidades de terreno o paisaje siguiendo la secuencia donde la primer…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granpaisaje/metadata.json"
    title: "Metadatos de geonode:granpaisaje en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granpaisaje/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del gran paisaje fisiografico de Bolivia_ 2002"
    alt_label:
      - "geonode:granpaisaje"
      - "geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9997914
      sha256: "3344b9279157bbdbe68dd2072fd47a279a5004f8da6d644e0ef77f4b3d810d18"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21429903
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2308657
      sha256: "8d43c752141243970a97d1100dc34d5ab059b9d1e2b55d40534325632b1694bc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granpaisaje/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granpaisaje/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granpaisaje/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Mapa del gran paisaje fisiografico de Bolivia_ 2002

En este mapa se pueden observar las diferentes características fisograficas del territorio boliviano, considerando los atributos de geología, vegetación, suelos, zonas de vida de Holdrige, limitaciones y riesgos, identificando las unidades de terreno o paisaje siguiendo la secuencia donde la primera letra identifica la provincia fisiográfica y la segunda letra identifica el gran paisaje. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:granpaisaje`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granpaisaje/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_granpaisaje`).
[^metadata]: Metadatos de geonode:granpaisaje en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granpaisaje/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_granpaisaje/datapackage.json`).
