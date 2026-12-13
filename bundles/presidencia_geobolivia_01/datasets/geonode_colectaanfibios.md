---
type: "Dataset"
title: "Mapa de sitios de colecta de anfibios en el departamento de Santa Cruz, Bolivia 2011"
description: "Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de anfibios (nombre científico y nombre local), donde existe una gran cantidad de especies microendémicas es decir especies que viven y están restringidas a áreas de menor ta…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectaanfibios/metadata.json"
    title: "Metadatos de geonode:colectaanfibios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectaanfibios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de sitios de colecta de anfibios en el departamento de Santa Cruz, Bolivia 2011"
    alt_label:
      - "geonode:colectaanfibios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41431
      sha256: "a2ba03a00db95e05d439dc6f3408c0d0540f85699ca31797bc42941fb5525787"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 927211
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36426
      sha256: "70688ff45edc7680be96255c867f7702f8dbb505a5fef2646f08f076447caad3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectaanfibios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectaanfibios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectaanfibios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.78328, -20.06639, -57.50639, -13.55]
---

# Mapa de sitios de colecta de anfibios en el departamento de Santa Cruz, Bolivia 2011

Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de anfibios (nombre científico y nombre local),  donde existe una gran cantidad de especies microendémicas es decir especies que viven y están restringidas a áreas de menor tamaño. Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:colectaanfibios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1766
- **Extensión WGS84:** `[-64.78328, -20.06639, -57.50639, -13.55]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectaanfibios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectaanfibios`).
[^metadata]: Metadatos de geonode:colectaanfibios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectaanfibios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectaanfibios/datapackage.json`).
