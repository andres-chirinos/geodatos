---
type: "Dataset"
title: "Nevados de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geoespacial de los nevados que se encuentran en la Región Metropolitana del Departamento de La Paz. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autón…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_nevados_lpz_4f92cfff/metadata.json"
    title: "Metadatos de geonode:metropoli_nevados_lpz_4f92cfff en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_nevados_lpz_4f92cfff/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Nevados de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_nevados_lpz_4f92cfff"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2185
      sha256: "0288ae028d02d464e1c32883228e3965ec2abd5f9960d7afe6ddd5b4bd0ec796"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1132
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17612
      sha256: "decf963a5d60997aa0328034a0b0e0ae787bea961b1008d5c2fe2757dbfb88cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_nevados_lpz_4f92cfff/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_nevados_lpz_4f92cfff/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_nevados_lpz_4f92cfff/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.151725, -16.651816, -67.783985, -16.259363]
---

# Nevados de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geoespacial de los nevados que se encuentran en la Región Metropolitana del Departamento de La Paz. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_nevados_lpz_4f92cfff`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.151725, -16.651816, -67.783985, -16.259363]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_nevados_lpz_4f92cfff/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_nevados_lpz_4f92cfff`).
[^metadata]: Metadatos de geonode:metropoli_nevados_lpz_4f92cfff en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_nevados_lpz_4f92cfff/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_nevados_lpz_4f92cfff/datapackage.json`).
