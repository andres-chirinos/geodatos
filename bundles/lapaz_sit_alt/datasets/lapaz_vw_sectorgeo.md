---
type: "Dataset"
title: "vw_SectorGeo"
description: "Capa vectorial lapaz:vw_SectorGeo de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_sectorgeo/metadata.json"
    title: "Metadatos de lapaz:vw_SectorGeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_sectorgeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_SectorGeo"
    alt_label:
      - "lapaz:vw_SectorGeo"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57410
      sha256: "1944bdb83eb12df83dcb627878760a788cc2930362dc8fccbac40499161a66c4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 191713
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33793
      sha256: "7e3065837b83753fc7a6b8b555945f11ed30d9b9555cfb58acbc41dc299687cd"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_sectorgeo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_sectorgeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_sectorgeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.161422, -16.601197, -67.643699, -15.698524]
---

# vw_SectorGeo

Capa vectorial lapaz:vw_SectorGeo de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:vw_SectorGeo`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 125
- **Extensión WGS84:** `[-68.161422, -16.601197, -67.643699, -15.698524]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_sectorgeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_sectorgeo`).
[^metadata]: Metadatos de lapaz:vw_SectorGeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_sectorgeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_sectorgeo/datapackage.json`).
