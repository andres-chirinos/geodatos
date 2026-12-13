---
type: "Dataset"
title: "Mapa Unidades Educativas de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
description: "EL mapa muestra la cantidad de unidades educativas que existe por municipios que conforman la Región Metropolitana del Departamento de La Paz, hasta la gestión 2016, la Región Metropolitana contó con 1.364 unidades educativas que albergan a más de 544 mil estudiantes; 85% son públicas y de convenio…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_unidad_educativa_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_unidad_educativa_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_unidad_educativa_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Unidades Educativas de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
    alt_label:
      - "geonode:metropoli_unidad_educativa_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4145
      sha256: "68ba3e44249e24ae2212c110135d8c2734b994bf923ad2326d357c87d4afcd6b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3432
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21474
      sha256: "b87b27a2624a31489751ad2cff2877421209b3bf5533a60b5f2e0026b88a8773"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_unidad_educativa_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_unidad_educativa_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_unidad_educativa_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.476905, -16.665292, -67.952243, -16.398871]
---

# Mapa Unidades Educativas de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017

EL mapa muestra la cantidad de unidades educativas que existe por municipios que conforman la Región Metropolitana del Departamento de La Paz, hasta la gestión 2016, la Región Metropolitana contó con 1.364 unidades educativas que albergan a más de 544 mil estudiantes; 85% son públicas y de convenio, por lo que la mayor parte de la cobertura es explicada por la acción del sector público, mientras que el sector privado representa 15% del total, además 73.7% de las infraestructuras educativas se concentran en los municipios de El Alto y La Paz. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_unidad_educativa_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.476905, -16.665292, -67.952243, -16.398871]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_unidad_educativa_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_unidad_educativa_lpz`).
[^metadata]: Metadatos de geonode:metropoli_unidad_educativa_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_unidad_educativa_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_unidad_educativa_lpz/datapackage.json`).
