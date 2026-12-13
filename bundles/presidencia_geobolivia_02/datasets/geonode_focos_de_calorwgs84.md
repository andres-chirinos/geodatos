---
type: "Dataset"
title: "Mapa de Identificación de Focos de Calor en el Municipio de La Paz"
description: "Este mapa muestra la identificación y monitoreo a focos de calor, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales en el Municipio de La Paz. Elaborado p…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_de_calorwgs84/metadata.json"
    title: "Metadatos de geonode:focos_de_calorwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_de_calorwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Identificación de Focos de Calor en el Municipio de La Paz"
    alt_label:
      - "geonode:focos_de_calorwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 68133
      sha256: "ad6530959692b2783fdfbb39933f13c1ed364c388d966626d6358584a598b4dd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 129950
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28222
      sha256: "5e5688be3edc938f4e40115634e10cedb89539591741682adbe9e8de2b225497"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_de_calorwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_de_calorwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_de_calorwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.109364, -16.405706, -67.675658, -15.582628]
---

# Mapa de Identificación de Focos de Calor en el Municipio de La Paz

Este mapa muestra la identificación y monitoreo a focos de calor, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:focos_de_calorwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.109364, -16.405706, -67.675658, -15.582628]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_de_calorwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_de_calorwgs84`).
[^metadata]: Metadatos de geonode:focos_de_calorwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_de_calorwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_de_calorwgs84/datapackage.json`).
