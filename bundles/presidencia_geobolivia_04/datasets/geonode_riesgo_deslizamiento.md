---
type: "Dataset"
title: "Mapa de riesgo de deslizamiento en el departamento de Santa Cruz_ Bolivia 2011"
description: "Este mapa temático representa de forma integral la situación de riesgo de deslizamientos en el departamento de Santa Cruz, proporcionado la herramienta necesaria, para llevar a cabo las actividades de localizar, controlar, dar seguimiento y representar en forma gráfica, los agentes generadores de r…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_deslizamiento/metadata.json"
    title: "Metadatos de geonode:riesgo_deslizamiento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_deslizamiento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de riesgo de deslizamiento en el departamento de Santa Cruz_ Bolivia 2011"
    alt_label:
      - "geonode:riesgo_deslizamiento"
      - "geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 400460
      sha256: "58365c7860ea3f3a6bbc17237a18089002ce9f2ce5d6ae01f953a2257e03eb83"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2183850
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 190100
      sha256: "80ad6ae81083de656d75accd673f8872df1b38181146e14ccbc5f1a8bff88ad7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_deslizamiento/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_deslizamiento/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_deslizamiento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.780724, -20.455599, -58.635999, -17.402145]
---

# Mapa de riesgo de deslizamiento en el departamento de Santa Cruz_ Bolivia 2011

Este mapa temático representa de forma integral la situación de riesgo de deslizamientos en el departamento de Santa Cruz, proporcionado la herramienta necesaria, para llevar a cabo las actividades de localizar, controlar, dar seguimiento y representar en forma gráfica, los agentes generadores de riesgos. Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:riesgo_deslizamiento`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.780724, -20.455599, -58.635999, -17.402145]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_deslizamiento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_deslizamiento`).
[^metadata]: Metadatos de geonode:riesgo_deslizamiento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_deslizamiento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_deslizamiento/datapackage.json`).
