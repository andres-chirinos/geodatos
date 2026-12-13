---
type: "Dataset"
title: "Localización de Surtidores y Combustibles del Estado Plurinacional de Bolivia_ 2016"
description: "Este mapa muestra la localización de surtidores y combustibles en el territorio boliviano, son puntos de venta de combustible y lubricantes para vehículos de motor. información actualizada y proporcionada por la Agencia Nacional de Hidrocarburos."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_surtidores_de_combustible/metadata.json"
    title: "Metadatos de geonode:surtidores_de_combustible en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_surtidores_de_combustible/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Surtidores y Combustibles del Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:surtidores_de_combustible"
      - "geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25169
      sha256: "6b6b0f256c863a12e1e3f32d740ba8e31f176e79336aa62312cfd343aa0485c5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 109570
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27135
      sha256: "ec91a04c969623d95f8875c89ffc32e0a7b9ae41e8d754f4cf6848d9e7f35ee0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_surtidores_de_combustible/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_surtidores_de_combustible/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_surtidores_de_combustible/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.065874, -22.749261, -57.701304, -10.826265]
---

# Localización de Surtidores y Combustibles del Estado Plurinacional de Bolivia_ 2016

Este mapa muestra la localización de surtidores y combustibles en el territorio boliviano, son puntos de venta de combustible y lubricantes para vehículos de motor. información actualizada y proporcionada por la Agencia Nacional de Hidrocarburos.

## Ficha técnica

- **Capa original:** `geonode:surtidores_de_combustible`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 284
- **Extensión WGS84:** `[-69.065874, -22.749261, -57.701304, -10.826265]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_surtidores_de_combustible/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_surtidores_de_combustible`).
[^metadata]: Metadatos de geonode:surtidores_de_combustible en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_surtidores_de_combustible/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_surtidores_de_combustible/datapackage.json`).
