---
type: "Dataset"
title: "Suelos de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geográfica de los tipos de suelo identificados en la Región Metropolitana del Departamento de La Paz que son: Gleysoles, Fluvisoles, Cambisoles, Leptosoles, Luvisoles, Regosoles, esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_suelos_lpz_1bc3c505/metadata.json"
    title: "Metadatos de geonode:metropoli_suelos_lpz_1bc3c505 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_suelos_lpz_1bc3c505/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Suelos de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_suelos_lpz_1bc3c505"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 93474
      sha256: "b90c6396dc5bcc2fde0fc86039b3e5e1fb6eee3cebbd2796b01d006daa068046"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 236210
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77681
      sha256: "176dd6345b4fffe3d2b7c3e42de38132ccf6fb45d3921da801c628acae897c71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_suelos_lpz_1bc3c505/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_suelos_lpz_1bc3c505/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_suelos_lpz_1bc3c505/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.72852, -16.917103, -67.619307, -15.496734]
---

# Suelos de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geográfica de los tipos de suelo identificados en la Región Metropolitana del Departamento de La Paz que son: Gleysoles, Fluvisoles, Cambisoles, Leptosoles, Luvisoles, Regosoles, esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_suelos_lpz_1bc3c505`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.72852, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_suelos_lpz_1bc3c505/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_suelos_lpz_1bc3c505`).
[^metadata]: Metadatos de geonode:metropoli_suelos_lpz_1bc3c505 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_suelos_lpz_1bc3c505/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_suelos_lpz_1bc3c505/datapackage.json`).
