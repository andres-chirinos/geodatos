---
type: "Dataset"
title: "Mapa de estaciones metereológicas de Bolivia 2011"
description: "El mapa presenta la distribución espacial de estaciones meteorológicas del Servicio Nacional de Meteorología e Hidrología - SENAMHI, instalaciones destinadas a medir y registrar el conjunto de variables meteorológicas que regulan el clima del país."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_estaciones_meteorologicas_senamhi/metadata.json"
    title: "Metadatos de geonode:ucr_estaciones_meteorologicas_senamhi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_estaciones_meteorologicas_senamhi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de estaciones metereológicas de Bolivia 2011"
    alt_label:
      - "geonode:ucr_estaciones_meteorologicas_senamhi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26662
      sha256: "cf8cafc24e9747126fb39c315b0cdc52c89a6d0c85aba071b92de03349f90265"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 131135
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38633
      sha256: "51137bacad1acdc892d39d63ebb3e87a97f17d0a3909b96895190719d36b35d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_estaciones_meteorologicas_senamhi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_estaciones_meteorologicas_senamhi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_estaciones_meteorologicas_senamhi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.254444, -22.770833, -57.733333, -10.816831]
---

# Mapa de estaciones metereológicas de Bolivia 2011

El mapa presenta la distribución espacial de estaciones meteorológicas del Servicio Nacional de Meteorología e Hidrología - SENAMHI, instalaciones destinadas a medir y registrar el conjunto de variables meteorológicas que regulan el clima del país.

## Ficha técnica

- **Capa original:** `geonode:ucr_estaciones_meteorologicas_senamhi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 299
- **Extensión WGS84:** `[-69.254444, -22.770833, -57.733333, -10.816831]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_estaciones_meteorologicas_senamhi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_estaciones_meteorologicas_senamhi`).
[^metadata]: Metadatos de geonode:ucr_estaciones_meteorologicas_senamhi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_estaciones_meteorologicas_senamhi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_estaciones_meteorologicas_senamhi/datapackage.json`).
