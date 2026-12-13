---
type: "Dataset"
title: "Mapa de ecoregiones de Bolivia, 2006"
description: "Este mapa presenta áreas definidas en función a la altitud, identificando 17 ecorregiones que comparten gran mayoría de especies, dinámicas ecológicas y condiciones medioambientales similares. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID) del Ministerio de Planificación…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_altitud/metadata.json"
    title: "Metadatos de geonode:ecoregiones_altitud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_altitud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de ecoregiones de Bolivia, 2006"
    alt_label:
      - "geonode:ecoregiones_altitud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 423412
      sha256: "2fdba617d1ed7310a2b298f5775804ba2011a41fd0ed3e7d8da04882f3d95406"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1056398
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 191919
      sha256: "2bec9c5c76f14dee4c06455e45f94baf207890dad2cd91c7b88508018fa494fe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_altitud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_altitud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_altitud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.905781, -57.454202, -9.656503]
---

# Mapa de ecoregiones de Bolivia, 2006

Este mapa presenta áreas definidas en función a la altitud, identificando 17 ecorregiones que comparten gran mayoría de especies, dinámicas ecológicas y condiciones medioambientales similares. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID) del Ministerio de Planificación para el Desarrollo en el año 2006 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ecoregiones_altitud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 61
- **Extensión WGS84:** `[-69.651537, -22.905781, -57.454202, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_altitud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_altitud`).
[^metadata]: Metadatos de geonode:ecoregiones_altitud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_altitud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_altitud/datapackage.json`).
