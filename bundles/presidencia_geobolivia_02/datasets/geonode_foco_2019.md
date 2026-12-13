---
type: "Dataset"
title: "Monitoreo Focos de Calor en Bolivia - MMAYA_ 2019"
description: "El mapa muestra los localizacion de los puntos de focos de calor durante la gestión 2019 acontecidos en el territorio nacional, detectados por los satélites (AQUA, GOES, NOAA, NPP-375, TERRA, MSG-03), información obtenida del Viceministerio de Medio Ambiente, Biodiversidad, Cambios Climáticos y Ges…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_foco_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_foco_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_2019/metadata.json"
    title: "Metadatos de geonode:foco_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo Focos de Calor en Bolivia - MMAYA_ 2019"
    alt_label:
      - "geonode:foco_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_foco_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_foco_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10872385
      sha256: "210f28be1c1dffb2ab7dab90ea33ba3dc7cc20dda3a8655953c5409dbe6acbd0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_foco_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 153854779
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_foco_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4809334
      sha256: "75ccd6f8d6e79238db4902d1eeb48e6034508bd35987f7a9f0f6d11ba1743dd5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.554, -22.86472, -57.59075, -9.678]
---

# Monitoreo Focos de Calor en Bolivia - MMAYA_ 2019

El mapa muestra los localizacion de los puntos de focos de calor durante la gestión 2019 acontecidos en el territorio nacional, detectados por los satélites (AQUA, GOES, NOAA, NPP-375, TERRA, MSG-03), información obtenida del Viceministerio de Medio Ambiente, Biodiversidad, Cambios Climáticos y Gestión y Desarrollo Forestal que pertenece al Ministerio de Medio Ambiente y Agua (MMAYA) a fecha septiembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:foco_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_foco_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_foco_2019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 270346
- **Extensión WGS84:** `[-69.554, -22.86472, -57.59075, -9.678]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_foco_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_foco_2019`).
[^metadata]: Metadatos de geonode:foco_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_foco_2019/datapackage.json`).
