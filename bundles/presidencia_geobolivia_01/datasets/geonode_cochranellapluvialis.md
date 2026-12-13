---
type: "Dataset"
title: "cochranellapluvialis"
description: "Capa vectorial geonode:cochranellapluvialis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochranellapluvialis/metadata.json"
    title: "Metadatos de geonode:cochranellapluvialis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochranellapluvialis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cochranellapluvialis"
    alt_label:
      - "geonode:cochranellapluvialis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38939
      sha256: "230bebc062b397965fafd820ab5c0fa0c88269d2b296717ebd2b3f7c84ff61be"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 963710
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61764
      sha256: "a8a1977662c98010560157ae387196a697d961cd5860cb9a8f0016c9ef588470"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochranellapluvialis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochranellapluvialis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochranellapluvialis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.949994, -16.766664, -67.033327, -12.866664]
---

# cochranellapluvialis

Capa vectorial geonode:cochranellapluvialis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cochranellapluvialis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 860
- **Extensión WGS84:** `[-72.949994, -16.766664, -67.033327, -12.866664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochranellapluvialis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cochranellapluvialis`).
[^metadata]: Metadatos de geonode:cochranellapluvialis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochranellapluvialis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochranellapluvialis/datapackage.json`).
