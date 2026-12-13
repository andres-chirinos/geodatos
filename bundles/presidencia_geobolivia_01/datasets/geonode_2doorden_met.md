---
type: "Dataset"
title: "Estaciones meteorologicas de 2do orden Bolivia_ 2014"
description: "Esta información presenta la ubicación de estaciones meteorológicas de segundo orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorología e Hidrología (SENAMHI) con datos actualizados a mayo de 2014."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_met/metadata.json"
    title: "Metadatos de geonode:2doorden_met en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_met/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones meteorologicas de 2do orden Bolivia_ 2014"
    alt_label:
      - "geonode:2doorden_met"
      - "geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4252
      sha256: "c58f9083e9cefc22d4b31f7a67f263620c8f2aa587076e2f22678bd855ed6dfa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4068
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20080
      sha256: "418dde5f983f9a6fd1fa9262b2883a8130b0239f6fcb5da3537e669922b874e0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_met/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_met/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_met/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.9722, -21.4347, -64.3878, -16.1267]
---

# Estaciones meteorologicas de 2do orden Bolivia_ 2014

Esta información presenta la ubicación de estaciones meteorológicas de segundo orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorología e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:2doorden_met`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.9722, -21.4347, -64.3878, -16.1267]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_met/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_2doorden_met`).
[^metadata]: Metadatos de geonode:2doorden_met en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_met/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_2doorden_met/datapackage.json`).
