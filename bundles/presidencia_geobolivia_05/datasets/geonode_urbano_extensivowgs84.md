---
type: "Dataset"
title: "Mapa Urbano Extensivo del Municipio de La Paz"
description: "El mapa presenta información espacial de la distribución de la mayor extensión de población en el área urbana, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_extensivowgs84/metadata.json"
    title: "Metadatos de geonode:urbano_extensivowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_extensivowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Urbano Extensivo del Municipio de La Paz"
    alt_label:
      - "geonode:urbano_extensivowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 478104
      sha256: "5db990b29782e680d96f7db265b0300ccb79faa5f4b7bc37f936035f0f8e6883"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1115063
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 182982
      sha256: "175a2e329e6f9072c9ca90307c1c2c20684dd1716bfbae2cf424ff74b1773bee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_extensivowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_extensivowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_extensivowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171715, -16.650817, -67.991903, -16.425751]
---

# Mapa Urbano Extensivo del Municipio de La Paz

El mapa presenta información espacial de la distribución de la mayor extensión de población en el área urbana, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:urbano_extensivowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57
- **Extensión WGS84:** `[-68.171715, -16.650817, -67.991903, -16.425751]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_extensivowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_urbano_extensivowgs84`).
[^metadata]: Metadatos de geonode:urbano_extensivowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_extensivowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_urbano_extensivowgs84/datapackage.json`).
