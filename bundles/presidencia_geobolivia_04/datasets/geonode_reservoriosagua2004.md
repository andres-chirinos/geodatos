---
type: "Dataset"
title: "Mapa de reservorios de agua de Bolivia, 2004"
description: "Este mapa muestra los reservorios de agua que se ubican a lo largo del territorio boliviano, acumulaciones de agua producidas por una obstrucción en el lecho de un río o arroyo que cierra parcial o totalmente su cauce. Publicado por la Universidad de Texas y elaborado por el Viceministerio de medio…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoriosagua2004/metadata.json"
    title: "Metadatos de geonode:reservoriosagua2004 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoriosagua2004/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de reservorios de agua de Bolivia, 2004"
    alt_label:
      - "geonode:reservoriosagua2004"
      - "geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40566
      sha256: "a166a23b24ecc61da845ef18656196b157df58af357bcf7280a1bad0351a8c3e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 213471
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40265
      sha256: "ca51853af1b04e1ac186dcc11b4c209be1edad143d38a27ccc2c38647eb3cc75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoriosagua2004/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoriosagua2004/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoriosagua2004/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.765319, -22.720877, -57.755507, -10.840491]
---

# Mapa de reservorios de agua de Bolivia, 2004

Este mapa muestra los reservorios de agua que se ubican a lo largo del territorio boliviano, acumulaciones de agua producidas por una obstrucción en el lecho de un río o arroyo que cierra parcial o totalmente su cauce. Publicado por la Universidad de Texas y elaborado por el Viceministerio de medio ambiente y recursos naturales en el año 2004.

## Ficha técnica

- **Capa original:** `geonode:reservoriosagua2004`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 552
- **Extensión WGS84:** `[-68.765319, -22.720877, -57.755507, -10.840491]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoriosagua2004/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservoriosagua2004`).
[^metadata]: Metadatos de geonode:reservoriosagua2004 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoriosagua2004/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoriosagua2004/datapackage.json`).
