---
type: "Dataset"
title: "Estaciones de Peaje y Pesaje"
description: "Esta capa muestra la distribución espacial de las Estaciones de Pesaje y Peaje a lo Largo de la Red de carreteras del Estado."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia_pesaje_y_peaje/metadata.json"
    title: "Metadatos de geonode:vias_bolivia_pesaje_y_peaje en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia_pesaje_y_peaje/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de Peaje y Pesaje"
    alt_label:
      - "geonode:vias_bolivia_pesaje_y_peaje"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13550
      sha256: "6fd37322622ca44e0a0c3e8e78076cd615987c143c4f03dcae4aa49ca7bce437"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56179
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33275
      sha256: "ab16989fae0aa2cf79913c768e927af56c55050aaa5783b7fc29fc1a119ab67a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia_pesaje_y_peaje/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia_pesaje_y_peaje/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia_pesaje_y_peaje/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.005269, -22.726356, -57.880522, -11.014056]
---

# Estaciones de Peaje y Pesaje

Esta capa muestra la distribución espacial de las Estaciones de Pesaje y Peaje a lo Largo de la Red de carreteras del Estado.

## Ficha técnica

- **Capa original:** `geonode:vias_bolivia_pesaje_y_peaje`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 149
- **Extensión WGS84:** `[-69.005269, -22.726356, -57.880522, -11.014056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia_pesaje_y_peaje/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia_pesaje_y_peaje`).
[^metadata]: Metadatos de geonode:vias_bolivia_pesaje_y_peaje en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia_pesaje_y_peaje/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia_pesaje_y_peaje/datapackage.json`).
