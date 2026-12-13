---
type: "Dataset"
title: "Restitucion 2006"
description: "Capa vectorial lapaz:rest2006_Merge de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_rest2006_merge"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_rest2006_merge)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_rest2006_merge/metadata.json"
    title: "Metadatos de lapaz:rest2006_Merge en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_rest2006_merge/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restitucion 2006"
    alt_label:
      - "lapaz:rest2006_Merge"
      - "geodatosbolivia_lapaz_sit_lapaz_rest2006_merge"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_rest2006_merge/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 442539
      sha256: "87612fd8fcb7b60bfdd6b6f607e7805a6ddf0d44438e44b4b26f4b321ab21442"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_rest2006_merge/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2163644
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_rest2006_merge/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 145584
      sha256: "46f58285e94f442f28ccb3825127f7a1db589cf4e873fad6b239ee6390abb1d6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_rest2006_merge/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_rest2006_merge/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_rest2006_merge/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.137552, -16.518564, -68.125899, -16.510523]
---

# Restitucion 2006

Capa vectorial lapaz:rest2006_Merge de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:rest2006_Merge`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_rest2006_merge`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_rest2006_merge)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.137552, -16.518564, -68.125899, -16.510523]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_rest2006_merge/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_rest2006_merge) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_rest2006_merge`).
[^metadata]: Metadatos de lapaz:rest2006_Merge en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_rest2006_merge/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_rest2006_merge/datapackage.json`).
