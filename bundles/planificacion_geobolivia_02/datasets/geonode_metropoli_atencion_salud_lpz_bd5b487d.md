---
type: "Dataset"
title: "Inadecuada Atención en Salud Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "La inadecuada atención en salud es la distinción que se hace cuando las comunidades o zonas presentan una baja proporción de personas que son atendidas por médicos, enfermeras o auxiliares de enfermería (atención por personal capacitado que puede ser institucional o fuera de los establecimientos de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_atencion_salud_lpz_bd5b487d/metadata.json"
    title: "Metadatos de geonode:metropoli_atencion_salud_lpz_bd5b487d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_atencion_salud_lpz_bd5b487d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inadecuada Atención en Salud Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_atencion_salud_lpz_bd5b487d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96227
      sha256: "dc616e93834016260e8c3e2d081a9c190eb626b48bad132ac768d09e06a4c637"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 287872
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63703
      sha256: "8d6f57aa7ac9be1d476ad54071567010fab7700daaae1c7e5426e4345a7dea1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_atencion_salud_lpz_bd5b487d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_atencion_salud_lpz_bd5b487d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_atencion_salud_lpz_bd5b487d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Inadecuada Atención en Salud Región Metropolitana del Departamento de La Paz, Bolivia (2017)

La inadecuada atención en salud es la distinción que se hace cuando las comunidades o zonas presentan una baja proporción de personas que son atendidas por médicos, enfermeras o auxiliares de enfermería (atención por personal capacitado que puede ser institucional o fuera de los establecimientos de salud). De esta manera en promedio 45 de cada 100 hogares de la Región Metropolitana del Departamento de La Paz presentan inadecuada atención en salud. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_atencion_salud_lpz_bd5b487d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_atencion_salud_lpz_bd5b487d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_atencion_salud_lpz_bd5b487d`).
[^metadata]: Metadatos de geonode:metropoli_atencion_salud_lpz_bd5b487d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_atencion_salud_lpz_bd5b487d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_atencion_salud_lpz_bd5b487d/datapackage.json`).
