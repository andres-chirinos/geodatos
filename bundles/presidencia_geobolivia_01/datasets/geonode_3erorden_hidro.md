---
type: "Dataset"
title: "Estaciones hidrológicas de 3er orden Bolivia_ 2014"
description: "Esta información presenta la ubicación de estaciones hidrológicas de tercer orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorología e Hidrología (SENAMHI) con datos actualizados a mayo de 2014."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_hidro/metadata.json"
    title: "Metadatos de geonode:3erorden_hidro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_hidro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones hidrológicas de 3er orden Bolivia_ 2014"
    alt_label:
      - "geonode:3erorden_hidro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6408
      sha256: "88220bbd2ef54c010457f811059ac2667dceadb2a728d5df2b6620ccd7e8243b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12809
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21085
      sha256: "f928d609148f7c5941b2096002256707eee2020b9dd2d9f3406341f4f54bff7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_hidro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_hidro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_hidro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4539, -21.5617, -63.4653, -9.7042]
---

# Estaciones hidrológicas de 3er orden Bolivia_ 2014

Esta información presenta la ubicación de estaciones hidrológicas de tercer orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorología e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:3erorden_hidro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-69.4539, -21.5617, -63.4653, -9.7042]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_hidro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_hidro`).
[^metadata]: Metadatos de geonode:3erorden_hidro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_hidro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_hidro/datapackage.json`).
