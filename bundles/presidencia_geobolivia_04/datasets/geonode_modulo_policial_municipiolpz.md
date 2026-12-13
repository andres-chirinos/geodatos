---
type: "Dataset"
title: "Mapa Módulos Policiales de la Ciudad de La Paz, Bolivia 2019"
description: "El mapa muestra la localización de los módulos policiales ubicados en la ciudad de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a julio 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_modulo_policial_municipiolpz/metadata.json"
    title: "Metadatos de geonode:modulo_policial_municipiolpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_modulo_policial_municipiolpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Módulos Policiales de la Ciudad de La Paz, Bolivia 2019"
    alt_label:
      - "geonode:modulo_policial_municipiolpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12767
      sha256: "444bdb0fde54b54f1d0d135a46b2648fb5cd9acb05dce2875a6c0579a5e0973a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41023
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21772
      sha256: "9d20aac11e9c751451eaa4ce2da514661a24d7a084a30db38b2e8124311f93e2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_modulo_policial_municipiolpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_modulo_policial_municipiolpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_modulo_policial_municipiolpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166179, -16.572829, -68.047274, -16.097457]
---

# Mapa Módulos Policiales de la Ciudad de La Paz, Bolivia 2019

El mapa muestra la localización de los módulos policiales ubicados en la ciudad de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a julio 2019.

## Ficha técnica

- **Capa original:** `geonode:modulo_policial_municipiolpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 109
- **Extensión WGS84:** `[-68.166179, -16.572829, -68.047274, -16.097457]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_modulo_policial_municipiolpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_modulo_policial_municipiolpz`).
[^metadata]: Metadatos de geonode:modulo_policial_municipiolpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_modulo_policial_municipiolpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_modulo_policial_municipiolpz/datapackage.json`).
