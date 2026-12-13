---
type: "Dataset"
title: "Mapa de sitios de colecta de mamiferos en el departamento de Santa Cruz, Bolivia 2011"
description: "Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de mamíferos (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectamamiferos/metadata.json"
    title: "Metadatos de geonode:colectamamiferos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectamamiferos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de sitios de colecta de mamiferos en el departamento de Santa Cruz, Bolivia 2011"
    alt_label:
      - "geonode:colectamamiferos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 69712
      sha256: "c7e820796b05faf087f596e2fa930cb260ca073abed5c7ae998b47186abe63a5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2022055
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33662
      sha256: "db85402a698b3d27c6ff7c5bdc8535595cbd1af1936e4f776067a2e7fb732fe0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectamamiferos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectamamiferos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectamamiferos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.78328, -20.22028, -57.85, -13.55128]
---

# Mapa de sitios de colecta de mamiferos en el departamento de Santa Cruz, Bolivia 2011

Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de mamíferos (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:colectamamiferos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3945
- **Extensión WGS84:** `[-64.78328, -20.22028, -57.85, -13.55128]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectamamiferos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectamamiferos`).
[^metadata]: Metadatos de geonode:colectamamiferos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectamamiferos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectamamiferos/datapackage.json`).
