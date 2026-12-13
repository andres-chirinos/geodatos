---
type: "Dataset"
title: "Unidades Educativas de la Región Metropolitana del Municipio de Nuestra Señora de La Paz (2017)"
description: "Información geoespacial de la cantidad de unidades educativas que existe por municipios que conforman la Región Metropolitana del Departamento de La Paz, hasta la gestión 2016, la Región Metropolitana contó con 1.364 unidades educativas que albergan a más de 544 mil estudiantes; 85% son públicas y…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_unidad_educativa_lpz_f74bfef1/metadata.json"
    title: "Metadatos de geonode:metropoli_unidad_educativa_lpz_f74bfef1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_unidad_educativa_lpz_f74bfef1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Educativas de la Región Metropolitana del Municipio de Nuestra Señora de La Paz (2017)"
    alt_label:
      - "geonode:metropoli_unidad_educativa_lpz_f74bfef1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4233
      sha256: "99a7200396ce852ddf4f8dae172a4211de759a3db2389cfe7f114556b53bc069"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3528
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21447
      sha256: "d21a4b4f012cbc0fd290ddec04f5849c548aa73b54cfffce47c93e23041e036b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_unidad_educativa_lpz_f74bfef1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_unidad_educativa_lpz_f74bfef1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_unidad_educativa_lpz_f74bfef1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.476905, -16.665292, -67.952243, -16.398871]
---

# Unidades Educativas de la Región Metropolitana del Municipio de Nuestra Señora de La Paz (2017)

Información geoespacial de la cantidad de unidades educativas que existe por municipios que conforman la Región Metropolitana del Departamento de La Paz, hasta la gestión 2016, la Región Metropolitana contó con 1.364 unidades educativas que albergan a más de 544 mil estudiantes; 85% son públicas y de convenio, por lo que la mayor parte de la cobertura es explicada por la acción del sector público, mientras que el sector privado representa 15% del total, además 73.7% de las infraestructuras educativas se concentran en los municipios de El Alto y La Paz. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_unidad_educativa_lpz_f74bfef1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.476905, -16.665292, -67.952243, -16.398871]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_unidad_educativa_lpz_f74bfef1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_unidad_educativa_lpz_f74bfef1`).
[^metadata]: Metadatos de geonode:metropoli_unidad_educativa_lpz_f74bfef1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_unidad_educativa_lpz_f74bfef1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_unidad_educativa_lpz_f74bfef1/datapackage.json`).
