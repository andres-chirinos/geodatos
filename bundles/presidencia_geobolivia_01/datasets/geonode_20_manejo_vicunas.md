---
type: "Dataset"
title: "Áreas de Manejo de Vicuña"
description: "La cobertura representa las áreas dentro del Programa de Manejo de la Vicuña."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_20_manejo_vicunas/metadata.json"
    title: "Metadatos de geonode:20_manejo_vicunas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_20_manejo_vicunas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de Manejo de Vicuña"
    alt_label:
      - "geonode:20_manejo_vicunas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28413
      sha256: "ad60e353b8b97bbf0cd50fff8df1da57e37a29a0427d209144f908a7c518128a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 76793
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24212
      sha256: "5f23469f5936d9c17bb5283a6c74f865c09fb9116450386ffdf962c8909425de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_20_manejo_vicunas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_20_manejo_vicunas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_20_manejo_vicunas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364577, -22.906219, -64.950029, -14.732621]
---

# Áreas de Manejo de Vicuña

La cobertura representa las áreas dentro del Programa de Manejo de la Vicuña.

## Ficha técnica

- **Capa original:** `geonode:20_manejo_vicunas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.364577, -22.906219, -64.950029, -14.732621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_20_manejo_vicunas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_20_manejo_vicunas`).
[^metadata]: Metadatos de geonode:20_manejo_vicunas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_20_manejo_vicunas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_20_manejo_vicunas/datapackage.json`).
