---
type: "Dataset"
title: "Mapa de Planimetria Vigente en el Municipio de La Paz"
description: "El mapa presenta información de áreas con planimetria vigente en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_vigenteswgs84/metadata.json"
    title: "Metadatos de geonode:planimetrias_vigenteswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_vigenteswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Planimetria Vigente en el Municipio de La Paz"
    alt_label:
      - "geonode:planimetrias_vigenteswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 625741
      sha256: "f95efbb22d9578a8b45d46218a47fc54ce04b1165a392e6283f9f1a5a16f3c76"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1774347
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 152173
      sha256: "779151bb0d809915301f21d289d10fdac676103afd45abf00f8d31d685bb774a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_vigenteswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_vigenteswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_vigenteswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171715, -16.572161, -68.032749, -16.439541]
---

# Mapa de Planimetria Vigente en el Municipio de La Paz

El mapa presenta información de áreas con planimetria vigente en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:planimetrias_vigenteswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-68.171715, -16.572161, -68.032749, -16.439541]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_vigenteswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_vigenteswgs84`).
[^metadata]: Metadatos de geonode:planimetrias_vigenteswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_vigenteswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_vigenteswgs84/datapackage.json`).
