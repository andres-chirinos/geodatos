---
type: "Dataset"
title: "ingaamboroensis"
description: "Capa vectorial geonode:ingaamboroensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaamboroensis/metadata.json"
    title: "Metadatos de geonode:ingaamboroensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaamboroensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ingaamboroensis"
    alt_label:
      - "geonode:ingaamboroensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4985
      sha256: "062ef5287b6a7b46a1ee17d829366acc0b390cad7b7cfe427ce63f5b88be6cee"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67564
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30220
      sha256: "6b7d80cecc3185e5c5f475aa2cd9d9dbbdd7567a5cd88152ffcbc2395c9780ba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaamboroensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaamboroensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaamboroensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.349994, -17.941664, -63.941661, -17.508331]
---

# ingaamboroensis

Capa vectorial geonode:ingaamboroensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ingaamboroensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-64.349994, -17.941664, -63.941661, -17.508331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaamboroensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaamboroensis`).
[^metadata]: Metadatos de geonode:ingaamboroensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaamboroensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaamboroensis/datapackage.json`).
