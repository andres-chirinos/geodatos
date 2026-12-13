---
type: "Dataset"
title: "Mapa Tasa Global de Participación Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
description: "La tasa global de participación es la relación porcentual entre la población económicamente activa y la población en edad de trabajar. Este indicador refleja la presión de la población sobre el mercado laboral. En promedio la tasa global de participación en la Región Metropolitana del Departamento…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_tasaglobal_participacion_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_tasaglobal_participacion_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_tasaglobal_participacion_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Tasa Global de Participación Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
    alt_label:
      - "geonode:metropoli_tasaglobal_participacion_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 119882
      sha256: "aa167c1ce8b5d1188402bd0abe4ad0c94442a9ef69bc0bb2f463841384b1fc40"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 287848
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63626
      sha256: "60087af8e0943fb61f50fe19f57b0e6fbf5e70feb99c76a79f03d8aec59cb47c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_tasaglobal_participacion_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_tasaglobal_participacion_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_tasaglobal_participacion_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Mapa Tasa Global de Participación Región Metropolitana del Departamento de La Paz_ Bolivia 2017

La tasa global de participación es la relación porcentual entre la población económicamente activa y la población en edad de trabajar. Este indicador refleja la presión de la población sobre el mercado laboral. En promedio la tasa global de participación en la Región Metropolitana del Departamento de La Paz es 64,7 % es decir de cada 100 personas que tienen edad para desempeñar una actividad económica, 65 se encuentran participando, sea como ocupados o se encuentran buscando un trabajo activamente. Por área de residencia, la tasa global de participación es más elevada en Mecapaca y Palca (73,8% y 73,5%). Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_tasaglobal_participacion_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_tasaglobal_participacion_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_tasaglobal_participacion_lpz`).
[^metadata]: Metadatos de geonode:metropoli_tasaglobal_participacion_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_tasaglobal_participacion_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_tasaglobal_participacion_lpz/datapackage.json`).
