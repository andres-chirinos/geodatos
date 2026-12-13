---
type: "Dataset"
title: "Mapa de zonificacion de áreas con inestabilidad de pendientes en Bolivia, 2012"
description: "Este mapa muestra las áreas de inestabilidad de las pendientes en seis categorías desde muy baja, moderada hasta muy alta, representando la pendiente topográfica y la altura de las laderas que son factores que condicionan el desarrollo de procesos de deslizamiento por su contribución a la inestabil…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazadedeslizamiento/metadata.json"
    title: "Metadatos de geonode:amenazadedeslizamiento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazadedeslizamiento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonificacion de áreas con inestabilidad de pendientes en Bolivia, 2012"
    alt_label:
      - "geonode:amenazadedeslizamiento"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1678097
      sha256: "fe11ea952320ec310bbc412ca592bee396035c68bae35537d99b011c49b7d8ab"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3878383
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 583110
      sha256: "770e6cea822fdd3e3056638f239d016b36e35bec877408a8c920669018b6cf70"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazadedeslizamiento/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazadedeslizamiento/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazadedeslizamiento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.631574, -22.902755, -57.477354, -9.657111]
---

# Mapa de zonificacion de áreas con inestabilidad de pendientes en Bolivia, 2012

Este mapa muestra las áreas de inestabilidad de las pendientes en seis categorías desde muy baja, moderada hasta muy alta, representando la pendiente topográfica y la altura de las laderas que son factores que condicionan el desarrollo de procesos de deslizamiento por su contribución a la inestabilidad de los materiales; tanto es así que son parámetros utilizados sistemáticamente en la mayoría de los métodos de cálculo de estabilidad de taludes. Elaborado por el Ministerio de Planificación del Desarrollo en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:amenazadedeslizamiento`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-69.631574, -22.902755, -57.477354, -9.657111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazadedeslizamiento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenazadedeslizamiento`).
[^metadata]: Metadatos de geonode:amenazadedeslizamiento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazadedeslizamiento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenazadedeslizamiento/datapackage.json`).
