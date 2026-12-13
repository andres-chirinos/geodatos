---
type: "Dataset"
title: "Mapa Línea de Ferrocarril Sudamérica COSIPLAN_ 2015"
description: "Líneas que representan una o mas vías de ferrocarril que comprende una red utilizada para el transporte de pasajeros y/o bienes. contiene entre otras informaciones: nombre, cantidad de vías, condición operacional, etc."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_ferrocarril/metadata.json"
    title: "Metadatos de geonode:linea_ferrocarril en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_ferrocarril/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Línea de Ferrocarril Sudamérica COSIPLAN_ 2015"
    alt_label:
      - "geonode:linea_ferrocarril"
      - "geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4361325
      sha256: "5798da5b5ed7714ae29160d69fcd32bd06ecf30a2854888c6346816b57acfe4f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10771876
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 496996
      sha256: "39a5a3d7c053a157040e37cdc916796d5c414cd6b9ed1cc0c2c9cfecf0db5f35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_ferrocarril/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_ferrocarril/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_ferrocarril/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.846503, -51.885162, -34.826879, 12.245059]
---

# Mapa Línea de Ferrocarril Sudamérica COSIPLAN_ 2015

Líneas que representan una o mas vías de ferrocarril que comprende una red utilizada para el transporte de pasajeros y/o bienes. contiene entre otras informaciones: nombre, cantidad de vías, condición operacional, etc.

## Ficha técnica

- **Capa original:** `geonode:linea_ferrocarril`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4030
- **Extensión WGS84:** `[-79.846503, -51.885162, -34.826879, 12.245059]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_ferrocarril/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_ferrocarril`).
[^metadata]: Metadatos de geonode:linea_ferrocarril en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_ferrocarril/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_ferrocarril/datapackage.json`).
