---
type: "Dataset"
title: "Mapa Corredores Viales de Integración Bolivia_ 2018"
description: "El mapa muestra los 5 corredores viales más principales que tiene Bolivia que son: Central - Sur, Este - Oeste, Norte - Sur, Oeste - Norte y Oeste - Sur, integrando los 9 departamentos y conectando con los países vecinos: Brasil, Paraguay, Argentina, Chile y Perú. Los corredores permiten el crecimi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_corredor_viasbolivia/metadata.json"
    title: "Metadatos de geonode:corredor_viasbolivia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_corredor_viasbolivia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Corredores Viales de Integración Bolivia_ 2018"
    alt_label:
      - "geonode:corredor_viasbolivia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2760725
      sha256: "50889990f5b856f6634ba4273e78467585a0cec25342d26bd0cd073a5ad694b4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5362867
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 150018
      sha256: "56b09fcac6e74a66722ca14cc3290e7354b5408932311023a94550f4be2a1cc4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_corredor_viasbolivia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_corredor_viasbolivia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_corredor_viasbolivia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.254442, -22.735425, -57.707988, -10.808227]
---

# Mapa Corredores Viales de Integración Bolivia_ 2018

El mapa muestra los 5 corredores viales más principales que tiene Bolivia que son: Central - Sur, Este - Oeste, Norte - Sur, Oeste - Norte y Oeste - Sur, integrando los 9 departamentos y conectando con los países vecinos: Brasil, Paraguay, Argentina, Chile y Perú. Los corredores permiten el crecimiento económico del país y se hallan conformando la red vial Fundamental que tiene una extensión de 16.054,35. Información obtenida de Vías Bolivia dato actualizado a diciembre 2016.

## Ficha técnica

- **Capa original:** `geonode:corredor_viasbolivia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 222
- **Extensión WGS84:** `[-69.254442, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_corredor_viasbolivia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_corredor_viasbolivia`).
[^metadata]: Metadatos de geonode:corredor_viasbolivia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_corredor_viasbolivia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_corredor_viasbolivia/datapackage.json`).
