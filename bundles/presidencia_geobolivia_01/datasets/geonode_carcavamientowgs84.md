---
type: "Dataset"
title: "Mapa de Áreas con Procesos de Carcavamiento del Municipio de La Paz"
description: "El mapa muestra información de áreas que presentan cárcavas que son los socavones producidos en rocas y suelos de lugares con pendiente a causa de las avenidas de agua de lluvia. Estas producen la llamada erosión remontante. Se producen tan sólo en el sustrato de tipo arcilloso, si hay dos o más cá…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carcavamientowgs84/metadata.json"
    title: "Metadatos de geonode:carcavamientowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carcavamientowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Áreas con Procesos de Carcavamiento del Municipio de La Paz"
    alt_label:
      - "geonode:carcavamientowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2477876
      sha256: "47772adc7cce6e32f295a782cfc3ed3747bcb6041efb7302e8828e900173a533"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7126821
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 446626
      sha256: "40fc9cf9bcc6e13b25cd850fa7b377de6d55c8f0c289ba65aeac33851bddf5d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carcavamientowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carcavamientowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carcavamientowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1643, -16.562908, -68.025269, -16.431562]
---

# Mapa de Áreas con Procesos de Carcavamiento del Municipio de La Paz

El mapa muestra información de áreas que presentan cárcavas que  son los socavones producidos en rocas y suelos de lugares con pendiente a causa de las avenidas de agua de lluvia. Estas producen la llamada erosión remontante. Se producen tan sólo en el sustrato de tipo arcilloso, si hay dos o más cárcavas que avanzan paralelas en línea recta se llama rills. Se concretan, normalmente, en abarrancamientos formados en los materiales blandos por el agua de arroyada que, cuando falta una cobertura vegetal suficiente, ataca las pendientes excavando largos surcos de bordes vivos,en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:carcavamientowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9717
- **Extensión WGS84:** `[-68.1643, -16.562908, -68.025269, -16.431562]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carcavamientowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carcavamientowgs84`).
[^metadata]: Metadatos de geonode:carcavamientowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carcavamientowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carcavamientowgs84/datapackage.json`).
