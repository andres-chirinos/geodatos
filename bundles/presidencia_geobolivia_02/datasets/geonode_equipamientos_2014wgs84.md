---
type: "Dataset"
title: "Mapa de Equipamientos en el Municipio de La Paz_ 2014"
description: "El mapa presenta información espacial del equipamiento en el año 2014, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_2014wgs84/metadata.json"
    title: "Metadatos de geonode:equipamientos_2014wgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_2014wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Equipamientos en el Municipio de La Paz_ 2014"
    alt_label:
      - "geonode:equipamientos_2014wgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1737262
      sha256: "82d6c19e3240d82afc733cf21acf792b2623c74376e9189c8b0c49d3452e3a44"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6204225
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 286152
      sha256: "15eb90d9d1cd364cf7d5cd968b786275323154ab72b34b00b9ad8d4e1fbf14fe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_2014wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_2014wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_2014wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.278256, -16.605813, -67.667517, -15.547812]
---

# Mapa de Equipamientos en el Municipio de La Paz_ 2014

El mapa presenta información espacial del equipamiento en el año 2014, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:equipamientos_2014wgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6067
- **Extensión WGS84:** `[-68.278256, -16.605813, -67.667517, -15.547812]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_2014wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_2014wgs84`).
[^metadata]: Metadatos de geonode:equipamientos_2014wgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_2014wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_2014wgs84/datapackage.json`).
