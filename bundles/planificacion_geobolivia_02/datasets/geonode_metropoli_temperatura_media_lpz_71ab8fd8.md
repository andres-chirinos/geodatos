---
type: "Dataset"
title: "Temperatura Media Anual de la Región Metropolitana del Departamento de La Paz, La Paz (2017)"
description: "La Región Metropolitana del departamento de La Paz presenta una temperatura media máxima de 24ºC y una mínima de -2.7ºC, los sitios más calurosos se ubican en el sector Noreste y Sureste con una temperatura que oscila entre 15ºC y 24ºC, en el sector Oeste, se ubica la zona altiplánica con una tempe…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_temperatura_media_lpz_71ab8fd8/metadata.json"
    title: "Metadatos de geonode:metropoli_temperatura_media_lpz_71ab8fd8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_temperatura_media_lpz_71ab8fd8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Temperatura Media Anual de la Región Metropolitana del Departamento de La Paz, La Paz (2017)"
    alt_label:
      - "geonode:metropoli_temperatura_media_lpz_71ab8fd8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 498024
      sha256: "b21202804f3879cb63cd70c5c804e327801e1893f2533941ac17ede162ef9c5d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1514589
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101762
      sha256: "236e6802e4e9401f2632ead7065bd225a1f2889fb6173981ecf3ea414a93e489"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_temperatura_media_lpz_71ab8fd8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_temperatura_media_lpz_71ab8fd8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_temperatura_media_lpz_71ab8fd8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Temperatura Media Anual de la Región Metropolitana del Departamento de La Paz, La Paz (2017)

La Región Metropolitana del departamento de La Paz presenta una temperatura media máxima de 24ºC y una mínima de -2.7ºC, los sitios más calurosos se ubican en el sector Noreste y Sureste con una temperatura que oscila entre 15ºC y 24ºC, en el sector Oeste, se ubica la zona altiplánica con una temperatura media de 6.1ºC a 10ºC. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_temperatura_media_lpz_71ab8fd8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_temperatura_media_lpz_71ab8fd8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_temperatura_media_lpz_71ab8fd8`).
[^metadata]: Metadatos de geonode:metropoli_temperatura_media_lpz_71ab8fd8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_temperatura_media_lpz_71ab8fd8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_temperatura_media_lpz_71ab8fd8/datapackage.json`).
