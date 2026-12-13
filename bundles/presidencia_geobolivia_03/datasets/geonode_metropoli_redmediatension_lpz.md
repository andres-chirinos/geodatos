---
type: "Dataset"
title: "Red de Media Tensión de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
description: "El mapa muestra la red de media tensión para el suministro de energía en la Región Metropolitana del Departamento de La Paz. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_redmediatension_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_redmediatension_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_redmediatension_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Media Tensión de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
    alt_label:
      - "geonode:metropoli_redmediatension_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2421186
      sha256: "821d05e69384212ae05ddfd679d048aee7ee6f212f26825cbf79803a9a6c4944"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14243062
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 719169
      sha256: "c62818e39e6af7d1122c579160ca668bf8822e3239a893ff43c50f131926e899"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_redmediatension_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_redmediatension_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_redmediatension_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.718366, -16.908663, -67.64822, -15.501805]
---

# Red de Media Tensión de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017

El mapa muestra la red de media tensión para el suministro de energía en la Región Metropolitana del Departamento de La Paz. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017. Los límites de la región son de carácter netamente referencial y no son válidos para otros fines.

## Ficha técnica

- **Capa original:** `geonode:metropoli_redmediatension_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25632
- **Extensión WGS84:** `[-68.718366, -16.908663, -67.64822, -15.501805]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_redmediatension_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_redmediatension_lpz`).
[^metadata]: Metadatos de geonode:metropoli_redmediatension_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_redmediatension_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_redmediatension_lpz/datapackage.json`).
