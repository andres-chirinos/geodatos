---
type: "Dataset"
title: "Mapa Precipitación Media Anual de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
description: "La Región Metropolitana del Departamento de La Paz presenta un rango de precipitación pluvial anual que va desde los 481 mm hasta los 1.621 mm, siendo Achocalla y Palca los Municipios que presentan menor precipitación en comparación con Laja y Pucarani que son las que presentan mayor precipitación,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_precip_medianual_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_precip_medianual_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_precip_medianual_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Precipitación Media Anual de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
    alt_label:
      - "geonode:metropoli_precip_medianual_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 612090
      sha256: "2cb3a1016067415dd5180f4bbc9d0936943b64a770a12d03470bd9c7ca38b3a3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1236963
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81963
      sha256: "55abeaf4c5311170eca7f75b7d1bd36343e48ebd40d9ac90ecbc635438449af6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_precip_medianual_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_precip_medianual_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_precip_medianual_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.722544, -16.91652, -67.615623, -15.493492]
---

# Mapa Precipitación Media Anual de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017

La Región Metropolitana del Departamento de La Paz presenta un rango de precipitación pluvial anual que va desde los 481 mm hasta los 1.621 mm, siendo Achocalla y Palca los Municipios que presentan menor precipitación en comparación con Laja y Pucarani que son las que presentan mayor precipitación, esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_precip_medianual_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.722544, -16.91652, -67.615623, -15.493492]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_precip_medianual_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_precip_medianual_lpz`).
[^metadata]: Metadatos de geonode:metropoli_precip_medianual_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_precip_medianual_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_precip_medianual_lpz/datapackage.json`).
