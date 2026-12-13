---
type: "Dataset"
title: "Localización de poblaciones del Estado Plurinacional de Bolivia 2016"
description: "Este mapa presenta la localización de los centros poblados en el territorio nacional. Elaborado y actualizado por el Instituto Nacional de Estadistica y consensuado con la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblaciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poblaciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblaciones/metadata.json"
    title: "Metadatos de geonode:poblaciones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblaciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de poblaciones del Estado Plurinacional de Bolivia 2016"
    alt_label:
      - "geonode:poblaciones"
      - "geodatosbolivia_presidencia_geobolivia_geonode_poblaciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblaciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1927536
      sha256: "211df69793f8046ff0295e4b30fd5dd17ff9c10f10b69588e1b28b31b57995f0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblaciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11172947
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblaciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 745635
      sha256: "a4a7e9481de6f9aeb6005ee6f3213fc84b87cf97fa1b4c1ca8e7b82aa6d77897"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblaciones/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblaciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblaciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604209, -22.851619, -57.564322, -9.678153]
---

# Localización de poblaciones del Estado Plurinacional de Bolivia 2016

Este mapa presenta la localización de los centros poblados en el territorio nacional. Elaborado y actualizado por el Instituto Nacional de Estadistica y consensuado con la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia.

## Ficha técnica

- **Capa original:** `geonode:poblaciones`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_poblaciones`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblaciones)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23891
- **Extensión WGS84:** `[-69.604209, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblaciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poblaciones) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblaciones`).
[^metadata]: Metadatos de geonode:poblaciones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblaciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblaciones/datapackage.json`).
