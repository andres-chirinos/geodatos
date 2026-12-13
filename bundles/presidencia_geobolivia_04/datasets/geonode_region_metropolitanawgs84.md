---
type: "Dataset"
title: "Mapa de la Región Metropolitana del Municipio de La Paz"
description: "El mapa presenta información espacial de la región metropolitana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitanawgs84/metadata.json"
    title: "Metadatos de geonode:region_metropolitanawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitanawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de la Región Metropolitana del Municipio de La Paz"
    alt_label:
      - "geonode:region_metropolitanawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45517
      sha256: "67bdb85cf5b910615155ee2846184817fe771539de7bba99aa0dcdd8a1bfa0fa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 96507
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46639
      sha256: "0eaa75ab82f1e23df05192f093ab87632516f8158161a339c154ea04ffcdad37"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitanawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitanawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitanawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.727652, -16.906708, -67.616896, -15.496617]
---

# Mapa de la Región Metropolitana del Municipio de La Paz

El mapa presenta información espacial de la región metropolitana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:region_metropolitanawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.727652, -16.906708, -67.616896, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitanawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_metropolitanawgs84`).
[^metadata]: Metadatos de geonode:region_metropolitanawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitanawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_metropolitanawgs84/datapackage.json`).
