---
type: "Dataset"
title: "Mapa de Estaciones de Ferrocarril Sudamérica COSIPLAN_ 2015"
description: "Puntos que representan la ubicación geográfica de estaciones de ferrocarril que forman parte de una red utilizada para el transporte de pasajeros y/o bienes. Contiene entre otras informaciones: nombre, uso, condición operacional, etc. Elaborado por el equipo técnico del SIG - COSIPLAN, (Sistemas de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_ferrocarril/metadata.json"
    title: "Metadatos de geonode:estacion_ferrocarril en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_ferrocarril/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Estaciones de Ferrocarril Sudamérica COSIPLAN_ 2015"
    alt_label:
      - "geonode:estacion_ferrocarril"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 245882
      sha256: "66f3dd30d0159150aa5b2bdb852b10d34505270e5cbb3047c5cab53340dacf9e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1471205
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110082
      sha256: "a190d4f4af11b151bdd8f31e19a7906a87546ccdccf445c8df1f73433a16a3aa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_ferrocarril/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_ferrocarril/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_ferrocarril/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.846769, -47.755143, -34.828712, 10.486352]
---

# Mapa de Estaciones de Ferrocarril Sudamérica COSIPLAN_ 2015

Puntos que representan la ubicación geográfica de estaciones de ferrocarril que forman parte de una red utilizada para el transporte de pasajeros y/o bienes. Contiene entre otras informaciones: nombre, uso, condición operacional, etc. Elaborado por el equipo técnico del SIG - COSIPLAN, (Sistemas de Información Geográfica del Consejo Suramericano de Infraestructura y Planeamiento) con datos obtenidos de los diferentes países miembros de la UNASUR, con datos del año 2015.

## Ficha técnica

- **Capa original:** `geonode:estacion_ferrocarril`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4228
- **Extensión WGS84:** `[-79.846769, -47.755143, -34.828712, 10.486352]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_ferrocarril/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_ferrocarril`).
[^metadata]: Metadatos de geonode:estacion_ferrocarril en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_ferrocarril/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_ferrocarril/datapackage.json`).
