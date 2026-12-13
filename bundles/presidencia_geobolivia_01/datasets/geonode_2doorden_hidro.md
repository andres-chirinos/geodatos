---
type: "Dataset"
title: "Estaciones hidrológicas de 2do orden Bolivia_ 2014"
description: "Esta información presenta la ubicación de estaciones hidrológicas de segundo orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de 2014."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_hidro/metadata.json"
    title: "Metadatos de geonode:2doorden_hidro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_hidro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones hidrológicas de 2do orden Bolivia_ 2014"
    alt_label:
      - "geonode:2doorden_hidro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4435
      sha256: "f0971192041bf4d48a365228606719db9b9e1a2eab738514c9120f80670b6f4c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5038
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21051
      sha256: "d4b74d3d67eed49b8940710807ad096cd6b1668cec19460200ae3593c5ac2c57"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_hidro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_hidro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_hidro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.5333, -16.8381, -64.7919, -10.0564]
---

# Estaciones hidrológicas de 2do orden Bolivia_ 2014

Esta información presenta la ubicación de estaciones hidrológicas de segundo orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:2doorden_hidro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-67.5333, -16.8381, -64.7919, -10.0564]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_hidro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_hidro`).
[^metadata]: Metadatos de geonode:2doorden_hidro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_hidro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_hidro/datapackage.json`).
