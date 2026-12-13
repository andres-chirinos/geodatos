---
type: "Dataset"
title: "Ubicación de bancos en Bolivia_ 2012"
description: "El mapa muestra la distribución espacial de los puntos de atención de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bancos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bancos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bancos/metadata.json"
    title: "Metadatos de geonode:bancos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bancos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de bancos en Bolivia_ 2012"
    alt_label:
      - "geonode:bancos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bancos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bancos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 128017
      sha256: "a9a63909b1a3f9dc39b6cfebeed98b2b258502db0d1e2bca332a97d3e8da72b0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bancos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 911520
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bancos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40592
      sha256: "ea9a1ae285710df0afb2e09b81c163a6e14a86c1bf4703d751bcc497730147ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bancos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bancos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bancos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.734172, -57.708011, -10.808228]
---

# Ubicación de bancos en Bolivia_ 2012

El mapa muestra la distribución espacial de los puntos de atención de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:bancos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bancos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bancos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2444
- **Extensión WGS84:** `[-69.448425, -22.734172, -57.708011, -10.808228]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bancos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bancos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bancos`).
[^metadata]: Metadatos de geonode:bancos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bancos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bancos/datapackage.json`).
