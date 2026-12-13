---
type: "Dataset"
title: "phrynopuslaplacai"
description: "Capa vectorial geonode:phrynopuslaplacai de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuslaplacai/metadata.json"
    title: "Metadatos de geonode:phrynopuslaplacai en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuslaplacai/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phrynopuslaplacai"
    alt_label:
      - "geonode:phrynopuslaplacai"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3537
      sha256: "4e7afcd2cd699e429f4fe6b419547ed6bdf8c1cb2fe82e2316be669161e92401"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19488
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23313
      sha256: "df01ebff51c5877c64dc193663164ebc6812d1a0ccf35c9cdc0e8a2f6567e6e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuslaplacai/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuslaplacai/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuslaplacai/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.066661, -16.324998, -67.799994, -16.199998]
---

# phrynopuslaplacai

Capa vectorial geonode:phrynopuslaplacai de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phrynopuslaplacai`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.066661, -16.324998, -67.799994, -16.199998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuslaplacai/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuslaplacai`).
[^metadata]: Metadatos de geonode:phrynopuslaplacai en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuslaplacai/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuslaplacai/datapackage.json`).
