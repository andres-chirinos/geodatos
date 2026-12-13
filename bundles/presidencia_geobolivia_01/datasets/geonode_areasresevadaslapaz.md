---
type: "Dataset"
title: "Mapa de Areas reservadas de exploracion petrolera en el departamento de La Paz_ 2012"
description: "Este mapa mapa muestra la distribución geográfica espacial de las áreas, para realizar actividades exploratorias en el Departamento de La Paz, logrando volúmenes adicionales de hidrocarburos líquidos y gaseosos a través de una política de exploración agresiva en todo el territorio nacional; incenti…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasresevadaslapaz/metadata.json"
    title: "Metadatos de geonode:areasresevadaslapaz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasresevadaslapaz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Areas reservadas de exploracion petrolera en el departamento de La Paz_ 2012"
    alt_label:
      - "geonode:areasresevadaslapaz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5546
      sha256: "44500bb770ce2e12e38f88643e1ffd4b113b2680449a28027858095505d42797"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4237
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32863
      sha256: "6f46d3c889725e9881408bcc78cb6e89e151b4adb76e4ba0c22c46a58f51e10a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasresevadaslapaz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasresevadaslapaz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasresevadaslapaz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.953781, -15.374646, -67.697571, -13.567865]
---

# Mapa de Areas reservadas de exploracion petrolera en el departamento de La Paz_ 2012

Este mapa mapa muestra la distribución geográfica espacial de las áreas, para realizar actividades exploratorias en el Departamento de La Paz, logrando volúmenes adicionales de hidrocarburos líquidos y gaseosos a través de una política de exploración agresiva en todo el territorio nacional; incentivando de este modo, la inversión para la exploración en áreas tradicionales y no tradicionales. Elaborado por el Ministerio de Hidrocarburos y Energía por medio del proyecto "Evaluación Ambiental Estratégica en Bolivia" que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) y otras fuentes secundarias (instituciones públicas y privadas), en el año 2012 a escala 1:500000.

## Ficha técnica

- **Capa original:** `geonode:areasresevadaslapaz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.953781, -15.374646, -67.697571, -13.567865]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasresevadaslapaz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasresevadaslapaz`).
[^metadata]: Metadatos de geonode:areasresevadaslapaz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasresevadaslapaz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasresevadaslapaz/datapackage.json`).
