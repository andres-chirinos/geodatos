---
type: "Dataset"
title: "Establecimientos de Salud Bolivia 2024"
description: "Información geográfica de la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud, la cobertura cuenta con información acerca de los diferentes tipos de establecimiento. Elaborado por el Ministerio de Salud con datos actualizados al año 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_salud_bolivia/metadata.json"
    title: "Metadatos de geonode:est_salud_bolivia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_salud_bolivia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de Salud Bolivia 2024"
    alt_label:
      - "geonode:est_salud_bolivia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 286272
      sha256: "d6d5fad29715ab1cb8bcdf4d26443954995cd52c9f4977171284ee4e91092bb8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2204826
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108956
      sha256: "cf36522aaed1e2d94fdd97c424af7d16cfba4ddbff9c2d0256f9e2934712d3a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_salud_bolivia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_salud_bolivia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_salud_bolivia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564326, -22.851448, -57.712307, -9.704484]
---

# Establecimientos de Salud Bolivia 2024

Información geográfica de la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud, la cobertura cuenta con información acerca de los diferentes tipos de establecimiento. Elaborado por el Ministerio de Salud con datos actualizados al año 2016.

## Ficha técnica

- **Capa original:** `geonode:est_salud_bolivia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3205
- **Extensión WGS84:** `[-69.564326, -22.851448, -57.712307, -9.704484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_salud_bolivia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_salud_bolivia`).
[^metadata]: Metadatos de geonode:est_salud_bolivia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_salud_bolivia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_salud_bolivia/datapackage.json`).
