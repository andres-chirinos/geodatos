---
type: "Dataset"
title: "Mapa Atractivo Turístico Muela del Diablo en el Municipio de La Paz"
description: "El mapa muestra información de la localización de la gigantesca roca que tiene la forma de una muela, atractivo turístico, que es característico del paisaje paceño, con una altura de 3.897 metros sobre el nivel del mar, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_muela_del_diablowgs84/metadata.json"
    title: "Metadatos de geonode:muela_del_diablowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_muela_del_diablowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Atractivo Turístico Muela del Diablo en el Municipio de La Paz"
    alt_label:
      - "geonode:muela_del_diablowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4424
      sha256: "a88c52e331cf9070423179e672ca8c77a4bc027386064c59762bdf8ce588cdd3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2536
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17163
      sha256: "6f4904f81451f6b139367c544c25b90c78de80eeac1ffbfc584d5fbee95e92a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_muela_del_diablowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_muela_del_diablowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_muela_del_diablowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.066588, -16.570633, -68.050496, -16.558034]
---

# Mapa Atractivo Turístico Muela del Diablo en el Municipio de La Paz

El mapa muestra información de la localización de la gigantesca roca que tiene la forma de una muela, atractivo turístico, que es característico del paisaje paceño, con una altura de 3.897 metros sobre el nivel del mar, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:muela_del_diablowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.066588, -16.570633, -68.050496, -16.558034]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_muela_del_diablowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_muela_del_diablowgs84`).
[^metadata]: Metadatos de geonode:muela_del_diablowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_muela_del_diablowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_muela_del_diablowgs84/datapackage.json`).
