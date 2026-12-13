---
type: "Dataset"
title: "Oficinas de Impuestos Nacionales Bolivia, 2017"
description: "Este mapa de oficinas de impuestos nacionales, muestra todas las oficinas geo localizadas en el territorio nacional, con direcciones donde el púbico puede realizar las consultas y los trámites respectivos. La misión institucional es recaudar los recursos provenientes de los impuestos nacionales que…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_impuestos2017/metadata.json"
    title: "Metadatos de geonode:impuestos2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_impuestos2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oficinas de Impuestos Nacionales Bolivia, 2017"
    alt_label:
      - "geonode:impuestos2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7652
      sha256: "bd8c013bd487ab9acc01d42b265f443d522fd0cb39be4c44205a9d8d4e2b7c8f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15395
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22673
      sha256: "421cfb88705fe8c8ceb15f7376db05a86fc7b70326595e91da0e1d9b99eebd50"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_impuestos2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_impuestos2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_impuestos2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.08494, -22.73556, -57.79804, -10.8141]
---

# Oficinas de Impuestos Nacionales Bolivia, 2017

Este mapa de oficinas de impuestos nacionales, muestra todas las oficinas geo localizadas en el territorio nacional, con direcciones donde el púbico puede realizar las consultas y los trámites respectivos. La misión institucional es recaudar los recursos provenientes de los impuestos nacionales que el Estado Plurinacional requiere para consolidar el Modelo Económico Social Comunitario Productivo para el Vivir Bien. Información elaborada hasta julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:impuestos2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-69.08494, -22.73556, -57.79804, -10.8141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_impuestos2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_impuestos2017`).
[^metadata]: Metadatos de geonode:impuestos2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_impuestos2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_impuestos2017/datapackage.json`).
