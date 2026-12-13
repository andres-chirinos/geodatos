---
type: "Dataset"
title: "Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia"
description: "El mapa muestra los límites referenciales de los distritos municipales de Santa Cruz de la Sierra del departamento de Santa Cruz, se observa los 16 distritos urbanos y rurales."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_santacruz/metadata.json"
    title: "Metadatos de geonode:distrito_municipal_santacruz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_santacruz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia"
    alt_label:
      - "geonode:distrito_municipal_santacruz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21451
      sha256: "1f59dc3ca0ceaf8ae426a9b43a2c7f2c32d9b0d7cf42b201b1ed603a3a44b884"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54033
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46818
      sha256: "c0e616df7cfd7b773edae65d96083e40971b1e3a9c79ae81cf6911964fc690ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_santacruz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_santacruz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_santacruz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.259414, -17.914144, -63.041762, -17.673558]
---

# Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia

El mapa muestra los límites referenciales de los distritos municipales de Santa Cruz de la Sierra del departamento de Santa Cruz, se observa los 16 distritos urbanos y rurales.

## Ficha técnica

- **Capa original:** `geonode:distrito_municipal_santacruz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-63.259414, -17.914144, -63.041762, -17.673558]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_santacruz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_santacruz`).
[^metadata]: Metadatos de geonode:distrito_municipal_santacruz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_santacruz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_santacruz/datapackage.json`).
