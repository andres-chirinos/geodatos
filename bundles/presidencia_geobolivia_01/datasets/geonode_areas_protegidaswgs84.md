---
type: "Dataset"
title: "Mapa de áreas protegidas en el Municipio de La Paz_ 2013"
description: "El mapa muestra la localización de áreas protegidas existentes en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidaswgs84/metadata.json"
    title: "Metadatos de geonode:areas_protegidaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas en el Municipio de La Paz_ 2013"
    alt_label:
      - "geonode:areas_protegidaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 56063
      sha256: "350c1ab3c84b3a5d519476735a3a37e17a72dc967d82da228098bde4779cb74d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114902
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81309
      sha256: "1e099d704530332bf9316fb398dcae9e6a73757b075eed1e64e5b01eb6fc65d4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165952, -16.598816, -67.962388, -16.330131]
---

# Mapa de áreas protegidas en el Municipio de La Paz_ 2013

El mapa muestra la localización de áreas protegidas existentes en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:areas_protegidaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-68.165952, -16.598816, -67.962388, -16.330131]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidaswgs84`).
[^metadata]: Metadatos de geonode:areas_protegidaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidaswgs84/datapackage.json`).
