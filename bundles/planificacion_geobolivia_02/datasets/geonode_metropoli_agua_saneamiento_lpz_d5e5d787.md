---
type: "Dataset"
title: "Inadecuados Servicios de Agua y Saneamiento Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "La evolución de las condiciones sanitarias en las que vive un hogar se la realiza a través del acceso a agua potable y saneamiento. Es así que un hogar presenta \"inadecuadas servicios de agua y saneamiento\" cuando las personas residen en viviendas sin agua por cañería; no tienen conexión de agua de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_agua_saneamiento_lpz_d5e5d787/metadata.json"
    title: "Metadatos de geonode:metropoli_agua_saneamiento_lpz_d5e5d787 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_agua_saneamiento_lpz_d5e5d787/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inadecuados Servicios de Agua y Saneamiento Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_agua_saneamiento_lpz_d5e5d787"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96233
      sha256: "9ae5e0230ed35b277e35ca7a6723ae4aeb650ca21f500f93e71de3ca84aa13e1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 287897
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63688
      sha256: "de2d869df1d13e6e66ae2ed7ba8ba9e3645f144d2339c5612075e8b6368c9fa1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_agua_saneamiento_lpz_d5e5d787/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_agua_saneamiento_lpz_d5e5d787/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_agua_saneamiento_lpz_d5e5d787/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Inadecuados Servicios de Agua y Saneamiento Región Metropolitana del Departamento de La Paz, Bolivia (2017)

La evolución de las condiciones sanitarias en las que vive un hogar se la realiza a través del acceso a agua potable y saneamiento. Es así que un hogar presenta "inadecuadas servicios de agua y saneamiento" cuando las personas residen en viviendas sin agua por cañería; no tienen conexión de agua dentro de la vivienda, reciben agua de pozo, lago, río, vertiente; no tienen sanitario y/o no disponen de sistema de eliminación de excretas a alcantarillado ni cámara séptica. Estos umbrales son menos exigentes para el área rural, es así que en promedio 63 de cada 100 hogares de la Región Metropolitana del Departamento de La Paz presentan inadecuados servicios de agua y saneamiento. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_agua_saneamiento_lpz_d5e5d787`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_agua_saneamiento_lpz_d5e5d787/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_agua_saneamiento_lpz_d5e5d787`).
[^metadata]: Metadatos de geonode:metropoli_agua_saneamiento_lpz_d5e5d787 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_agua_saneamiento_lpz_d5e5d787/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_agua_saneamiento_lpz_d5e5d787/datapackage.json`).
