---
type: "Dataset"
title: "hirtellalightioides"
description: "Capa vectorial geonode:hirtellalightioides de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hirtellalightioides/metadata.json"
    title: "Metadatos de geonode:hirtellalightioides en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hirtellalightioides/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hirtellalightioides"
    alt_label:
      - "geonode:hirtellalightioides"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10811
      sha256: "28dbb56bc54fe56e5bef789a5f42e490b52ddc28be461bedddf34a72ad97133c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 202910
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28260
      sha256: "796d7446f62074eef491fa34da1fefbe8a9bdae38f78a0170808919c1856632c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hirtellalightioides/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hirtellalightioides/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hirtellalightioides/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.408328, -16.699998, -65.774994, -11.124997]
---

# hirtellalightioides

Capa vectorial geonode:hirtellalightioides de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hirtellalightioides`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 200
- **Extensión WGS84:** `[-71.408328, -16.699998, -65.774994, -11.124997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hirtellalightioides/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hirtellalightioides`).
[^metadata]: Metadatos de geonode:hirtellalightioides en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hirtellalightioides/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hirtellalightioides/datapackage.json`).
