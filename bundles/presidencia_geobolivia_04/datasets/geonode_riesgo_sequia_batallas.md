---
type: "Dataset"
title: "riesgo_sequia_batallas"
description: "Capa vectorial geonode:riesgo_sequia_batallas de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_sequia_batallas/metadata.json"
    title: "Metadatos de geonode:riesgo_sequia_batallas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_sequia_batallas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riesgo_sequia_batallas"
    alt_label:
      - "geonode:riesgo_sequia_batallas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 94356
      sha256: "f7306f3859bb8534193ae8e1f4ff615fb532189dd0e458e6039a8c7ad25c257c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290253
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82469
      sha256: "a2f0d1b170291a6366399e095a0de9c830b6cc8d3ad3e8f97b5e40dd90691a21"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_sequia_batallas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_sequia_batallas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_sequia_batallas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.621695, -16.383316, -68.206499, -16.004865]
---

# riesgo_sequia_batallas

Capa vectorial geonode:riesgo_sequia_batallas de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:riesgo_sequia_batallas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-68.621695, -16.383316, -68.206499, -16.004865]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_sequia_batallas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_sequia_batallas`).
[^metadata]: Metadatos de geonode:riesgo_sequia_batallas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_sequia_batallas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_sequia_batallas/datapackage.json`).
