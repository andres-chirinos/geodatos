---
type: "Dataset"
title: "Salares del Estado Plurinacional de Bolivia, 2016"
description: "Este mapa muestra el conjunto de salares en el territorio boliviano, información actualizada por el Instituto Geografco Militar Servicio Nacional de Hidrografia Naval."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_salares"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_salares)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salares/metadata.json"
    title: "Metadatos de geonode:salares en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salares/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Salares del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "geonode:salares"
      - "geodatosbolivia_presidencia_geobolivia_geonode_salares"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_salares/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 148604
      sha256: "c4bc2bae9edc2da33eff7b4ba8b12c3174d7e01158d0cc40bfa24c1970b0ccd6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_salares/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 306651
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_salares/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76381
      sha256: "9834d5716cb29728e03e0242c19eb8f236f8740c007d9fa4c4bcdf547bf6b73e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salares/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salares/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salares/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.944861, -22.590067, -66.849051, -18.374954]
---

# Salares del Estado Plurinacional de Bolivia, 2016

Este mapa muestra el conjunto de salares en el territorio boliviano, información actualizada por el Instituto Geografco Militar Servicio Nacional de Hidrografia Naval.

## Ficha técnica

- **Capa original:** `geonode:salares`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_salares`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_salares)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.944861, -22.590067, -66.849051, -18.374954]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salares/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_salares) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_salares`).
[^metadata]: Metadatos de geonode:salares en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salares/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salares/datapackage.json`).
