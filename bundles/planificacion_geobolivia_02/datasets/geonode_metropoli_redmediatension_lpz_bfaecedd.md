---
type: "Dataset"
title: "Red de Media Tensión de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geoespacial de la red de media tensión para el suministro de energía en la Región Metropolitana del Departamento de La Paz. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas,…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redmediatension_lpz_bfaecedd/metadata.json"
    title: "Metadatos de geonode:metropoli_redmediatension_lpz_bfaecedd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redmediatension_lpz_bfaecedd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Media Tensión de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_redmediatension_lpz_bfaecedd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2364194
      sha256: "ef1874dd08ad23a3e35ea3df5533959d5c28358e8026cb85abe41cdf5de0955f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14607260
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 718994
      sha256: "918c11b71c2108ce8b9c0955c35babdd3f51456e90b10042ad07cc0a9f78ccba"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redmediatension_lpz_bfaecedd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redmediatension_lpz_bfaecedd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redmediatension_lpz_bfaecedd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.718366, -16.908663, -67.64822, -15.501805]
---

# Red de Media Tensión de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geoespacial de la red de media tensión para el suministro de energía en la Región Metropolitana del Departamento de La Paz. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017. Los límites de la región son de carácter netamente referencial y no son válidos para otros fines.

## Ficha técnica

- **Capa original:** `geonode:metropoli_redmediatension_lpz_bfaecedd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25632
- **Extensión WGS84:** `[-68.718366, -16.908663, -67.64822, -15.501805]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redmediatension_lpz_bfaecedd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_redmediatension_lpz_bfaecedd`).
[^metadata]: Metadatos de geonode:metropoli_redmediatension_lpz_bfaecedd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redmediatension_lpz_bfaecedd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_redmediatension_lpz_bfaecedd/datapackage.json`).
