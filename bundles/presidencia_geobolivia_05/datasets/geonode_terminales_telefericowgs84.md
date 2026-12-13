---
type: "Dataset"
title: "Mapa de las terminales de teleférico en el Municipio de La Paz_ 2013"
description: "El mapa muestra información espacial de la localización de las terminales de teleférico de las Lineas Roja y Amarilla en la ciudad de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_telefericowgs84/metadata.json"
    title: "Metadatos de geonode:terminales_telefericowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_telefericowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de las terminales de teleférico en el Municipio de La Paz_ 2013"
    alt_label:
      - "geonode:terminales_telefericowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1941
      sha256: "ff24b90de24cdff5749ac92d840b8f76735dacfb4dbcbd308143496f808df2c9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 946
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16900
      sha256: "ef5e85b3d6d671d564768903ae16bfc2248c209b27ab9992afb783b74f1f578d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_telefericowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_telefericowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_telefericowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165161, -16.518671, -68.150578, -16.49759]
---

# Mapa de las terminales de teleférico en el Municipio de La Paz_ 2013

El mapa muestra información espacial de la localización de las terminales de teleférico de las Lineas Roja y Amarilla en la ciudad de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:terminales_telefericowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.165161, -16.518671, -68.150578, -16.49759]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_telefericowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales_telefericowgs84`).
[^metadata]: Metadatos de geonode:terminales_telefericowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_telefericowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales_telefericowgs84/datapackage.json`).
