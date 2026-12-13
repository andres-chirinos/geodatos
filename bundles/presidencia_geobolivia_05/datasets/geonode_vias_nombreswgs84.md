---
type: "Dataset"
title: "Mapa Vial del Municipio de La Paz"
description: "El mapa presenta información espacial de la estructura vial (avenidas, calles, etc.) que contiene sus nombres del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_nombreswgs84/metadata.json"
    title: "Metadatos de geonode:vias_nombreswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_nombreswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Vial del Municipio de La Paz"
    alt_label:
      - "geonode:vias_nombreswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2657952
      sha256: "245c412a2a91a9ec64bf592aaa2209d97cfb74bf4cf330bbba24b8231d238eff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13610268
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 692327
      sha256: "c3b7ed1f5c79db23fcc2c300c3427a5a5b9811a6157e8f88a976d1d7aed204a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_nombreswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_nombreswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_nombreswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171094, -16.607346, -68.024228, -16.432874]
---

# Mapa Vial del Municipio de La Paz

El mapa presenta información espacial de la estructura vial (avenidas, calles, etc.) que contiene sus nombres del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:vias_nombreswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18289
- **Extensión WGS84:** `[-68.171094, -16.607346, -68.024228, -16.432874]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_nombreswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_nombreswgs84`).
[^metadata]: Metadatos de geonode:vias_nombreswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_nombreswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_nombreswgs84/datapackage.json`).
