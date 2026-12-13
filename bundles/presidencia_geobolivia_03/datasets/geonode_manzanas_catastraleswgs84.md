---
type: "Dataset"
title: "Mapa de Manzanas Catastrales en el Municipio de La Paz"
description: "El mapa presenta información de la clasificación de manzanas catastrales en el área urbana del municipio de La Paz. Este documento obedece a un proceso de actualización constante, en base a las modificaciones urbanas que presenta el territorio municipal. Elaborado por Oficialía Mayor de Planificaci…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_catastraleswgs84/metadata.json"
    title: "Metadatos de geonode:manzanas_catastraleswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_catastraleswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Manzanas Catastrales en el Municipio de La Paz"
    alt_label:
      - "geonode:manzanas_catastraleswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9293034
      sha256: "926ad63d74227516e45daac8edc180f5621144256bd0e09688e605d9f6f0bc86"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26203875
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1158996
      sha256: "5a613b8d66c2d7ecb590a131f691349f18dd2b8af46214714306433519fc69d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_catastraleswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_catastraleswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_catastraleswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170935, -16.603617, -67.726345, -15.861864]
---

# Mapa de Manzanas Catastrales en el Municipio de La Paz

El mapa presenta información de la clasificación de manzanas catastrales en el área urbana del municipio de La Paz. Este documento obedece a un proceso de actualización constante, en base a las modificaciones urbanas que presenta el territorio municipal.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:manzanas_catastraleswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11138
- **Extensión WGS84:** `[-68.170935, -16.603617, -67.726345, -15.861864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_catastraleswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanas_catastraleswgs84`).
[^metadata]: Metadatos de geonode:manzanas_catastraleswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_catastraleswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanas_catastraleswgs84/datapackage.json`).
