---
type: "Dataset"
title: "Mapa de humedades de Bolivia, 2009"
description: "El presente mapa muestra información nacional sobre la distribución y ubicación de los humedales en Bolivia. Generalmente identificados como áreas que se inundan temporariamente, donde la napa freática aflora en la superficie o en suelos de baja permeabilidad cubiertos por agua poco profunda. Publi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_humedales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_humedales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_humedales/metadata.json"
    title: "Metadatos de geonode:humedales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_humedales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de humedades de Bolivia, 2009"
    alt_label:
      - "geonode:humedales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_humedales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_humedales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 180215
      sha256: "d9dd4fbe7718881b7d930dae84a8705e733389f4053a6bc8275c99d6c1104649"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_humedales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 357042
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_humedales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 69000
      sha256: "f83bfd50ab5a18f2e812ee771c00a5ae27009efcde0221e265bb734b01cc6df9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_humedales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_humedales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_humedales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.800568, -20.155348, -57.639321, -10.8821]
---

# Mapa de humedades de Bolivia, 2009

El presente mapa muestra información nacional sobre la distribución y ubicación de los humedales en Bolivia.  Generalmente identificados como áreas que se inundan temporariamente, donde la napa freática aflora en la superficie o en suelos de baja permeabilidad cubiertos por agua poco profunda. Publicado por la Universidad de Texas y elaborado por el Sistema de Información Territorial de Apoyo a la Producción SITAP es el subsistema dependiente de la Unidad de Análisis Productivo UDAPRO que administra y gestiona las bases de información geográfica en el año 2009.

## Ficha técnica

- **Capa original:** `geonode:humedales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_humedales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_humedales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 123
- **Extensión WGS84:** `[-68.800568, -20.155348, -57.639321, -10.8821]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_humedales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_humedales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_humedales`).
[^metadata]: Metadatos de geonode:humedales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_humedales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_humedales/datapackage.json`).
