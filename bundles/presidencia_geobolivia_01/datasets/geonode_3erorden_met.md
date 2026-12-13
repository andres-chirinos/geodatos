---
type: "Dataset"
title: "Estaciones meteorologicas de 3er orden Bolivia_ 2014"
description: "Esta información presenta la ubicación de estaciones meteorológicas de tercer orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorología e Hidrología (SENAMHI) con datos actualizados a mayo de 2014."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_met/metadata.json"
    title: "Metadatos de geonode:3erorden_met en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_met/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones meteorologicas de 3er orden Bolivia_ 2014"
    alt_label:
      - "geonode:3erorden_met"
      - "geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18344
      sha256: "bc61c6cbaf6333025a8165897f62dc20223a40dadd250850322eabe3ab12ba7d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73913
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32428
      sha256: "b8122aeeb22f0f79a428891ca80b1ea80c6426260ea5088788ec6ea97f052863"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_met/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_met/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_met/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4864, -22.7708, -57.7931, -10.8239]
---

# Estaciones meteorologicas de 3er orden Bolivia_ 2014

Esta información presenta la ubicación de estaciones meteorológicas de tercer orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorología e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:3erorden_met`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-69.4864, -22.7708, -57.7931, -10.8239]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_met/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_3erorden_met`).
[^metadata]: Metadatos de geonode:3erorden_met en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_met/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_3erorden_met/datapackage.json`).
