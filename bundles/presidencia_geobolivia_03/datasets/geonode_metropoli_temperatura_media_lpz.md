---
type: "Dataset"
title: "Mapa de Temperatura Media Anual de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
description: "La Región Metropolitana del Departamento de La Paz presenta una temperatura media máxima de 24ºC y una mínima de -2.7ºC, los sitios más calurosos se ubican en el sector Noreste y Sureste con una temperatura que oscila entre 15ºC y 24ºC, en el sector Oeste, se ubica la zona altiplánica con una tempe…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_temperatura_media_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_temperatura_media_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_temperatura_media_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Temperatura Media Anual de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
    alt_label:
      - "geonode:metropoli_temperatura_media_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 755303
      sha256: "580839821b807c78fe48cf35a46aa9d5a6ab3a4e4a3ccb16cb5e97f2735a4b5b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1514524
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101762
      sha256: "236e6802e4e9401f2632ead7065bd225a1f2889fb6173981ecf3ea414a93e489"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_temperatura_media_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_temperatura_media_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_temperatura_media_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Mapa de Temperatura Media Anual de la Región Metropolitana del Departamento de La Paz, Bolivia 2017

La Región Metropolitana del Departamento de La Paz presenta una temperatura media máxima de 24ºC y una mínima de -2.7ºC, los sitios más calurosos se ubican en el sector Noreste y Sureste con una temperatura que oscila entre 15ºC y 24ºC, en el sector Oeste, se ubica la zona altiplánica con una temperatura media de 6.1ºC a 10ºC. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_temperatura_media_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_temperatura_media_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_temperatura_media_lpz`).
[^metadata]: Metadatos de geonode:metropoli_temperatura_media_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_temperatura_media_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_temperatura_media_lpz/datapackage.json`).
