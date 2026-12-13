---
type: "Dataset"
title: "Lagunas de la Región Metropolitana del Departamento de La Paz (2017)"
description: "Información geoespacial de las lagunas que se localizan en la Región Metropolitana del Departamento de La Paz, esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autóno…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_lagunas_lpz_35cf8c5c/metadata.json"
    title: "Metadatos de geonode:metropoli_lagunas_lpz_35cf8c5c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_lagunas_lpz_35cf8c5c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lagunas de la Región Metropolitana del Departamento de La Paz (2017)"
    alt_label:
      - "geonode:metropoli_lagunas_lpz_35cf8c5c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37610
      sha256: "64974754a36555f8379670ce29da711486906bc55646bc9300243c0103d266a8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 103846
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37458
      sha256: "f24db06d355e64ceb4e3594fb04a4b439fee307afe120781fbaf27e41a57af63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_lagunas_lpz_35cf8c5c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_lagunas_lpz_35cf8c5c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_lagunas_lpz_35cf8c5c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.254771, -16.489068, -67.927374, -16.197693]
---

# Lagunas de la Región Metropolitana del Departamento de La Paz (2017)

Información geoespacial de las lagunas que se localizan en la Región Metropolitana del Departamento de La Paz, esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_lagunas_lpz_35cf8c5c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-68.254771, -16.489068, -67.927374, -16.197693]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_lagunas_lpz_35cf8c5c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_lagunas_lpz_35cf8c5c`).
[^metadata]: Metadatos de geonode:metropoli_lagunas_lpz_35cf8c5c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_lagunas_lpz_35cf8c5c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_lagunas_lpz_35cf8c5c/datapackage.json`).
