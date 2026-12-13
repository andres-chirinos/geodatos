---
type: "Dataset"
title: "Estaciones Hidrológicas del Estado Plurinacional de Bolivia, 2016"
description: "Este mapa presenta la distribución de las estaciones hidrológicas que son instalaciones destinadas a medir y registrar regularmente diversas variables hidrologicas de los ríos del territorio nacional. Elaborado por el Servicio Nacional de Metereología e Hidrología, hasta el 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_hidrologicas/metadata.json"
    title: "Metadatos de geonode:estaciones_hidrologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_hidrologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Hidrológicas del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "geonode:estaciones_hidrologicas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7711
      sha256: "b5bccc611ad6db8cdd175ea8257f916dd7134a3285dc3c4407c61d51bc74a393"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17970
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23166
      sha256: "f84ad762bc6ff79ed459aa92cee902d0e0f987e01c784b8e877b6110476f6f52"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_hidrologicas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_hidrologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_hidrologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4539, -21.5617, -57.7194, -10.5372]
---

# Estaciones Hidrológicas del Estado Plurinacional de Bolivia, 2016

Este mapa presenta la distribución de las estaciones hidrológicas que son instalaciones destinadas a medir y registrar regularmente diversas variables hidrologicas de los ríos del territorio nacional. Elaborado por el Servicio Nacional de Metereología e Hidrología, hasta el 2015.

## Ficha técnica

- **Capa original:** `geonode:estaciones_hidrologicas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-69.4539, -21.5617, -57.7194, -10.5372]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_hidrologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_hidrologicas`).
[^metadata]: Metadatos de geonode:estaciones_hidrologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_hidrologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_hidrologicas/datapackage.json`).
