---
type: "Dataset"
title: "justiciadryadum"
description: "Capa vectorial geonode:justiciadryadum de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciadryadum/metadata.json"
    title: "Metadatos de geonode:justiciadryadum en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciadryadum/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciadryadum"
    alt_label:
      - "geonode:justiciadryadum"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 63306
      sha256: "78dfd9ebe7912bdeceb0afa2ab7e4c5c8c3b03aec859dcb4b8b0c2cb83169c1d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1620288
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102868
      sha256: "64c863fbbcd85837f3edc9a6ae3b27f6425cbd94aea31665a2dbcb69c1b001ef"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciadryadum/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciadryadum/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciadryadum/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.608328, -17.124998, -65.491661, -13.541664]
---

# justiciadryadum

Capa vectorial geonode:justiciadryadum de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciadryadum`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1708
- **Extensión WGS84:** `[-69.608328, -17.124998, -65.491661, -13.541664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciadryadum/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciadryadum`).
[^metadata]: Metadatos de geonode:justiciadryadum en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciadryadum/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciadryadum/datapackage.json`).
