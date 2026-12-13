---
type: "Dataset"
title: "Localización de aeropuertos del Estado Plurinacional Bolivia 2016"
description: "Este mapa presenta la localización de los principales aeropuertos en el territorio nacional, ocupa una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, información actualizafda que proviene de la Administracion de Aeropuertos y Servicios Auxiliares a la…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuertos/metadata.json"
    title: "Metadatos de geonode:aeropuertos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuertos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de aeropuertos del Estado Plurinacional Bolivia 2016"
    alt_label:
      - "geonode:aeropuertos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6926
      sha256: "b693077dbb0d2c30b6a2b9ca1eeb18eed28b04819ea675aa0a38c18a525f0c2e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15783
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21856
      sha256: "f68e33677f214d5a727119620d810fcb7da415178160f64d7ce6a530810d5332"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuertos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuertos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuertos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.095556, -22.770556, -57.823889, -10.888889]
---

# Localización de aeropuertos del Estado Plurinacional Bolivia 2016

Este mapa presenta la localización de los principales aeropuertos en el territorio nacional, ocupa una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, información actualizafda que proviene de la  Administracion de Aeropuertos y Servicios Auxiliares a la Navegacion Aerea (AASANA).

## Ficha técnica

- **Capa original:** `geonode:aeropuertos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-69.095556, -22.770556, -57.823889, -10.888889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuertos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aeropuertos`).
[^metadata]: Metadatos de geonode:aeropuertos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuertos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuertos/datapackage.json`).
