---
type: "Dataset"
title: "political-level-1"
description: "Capa vectorial mapbiomas-amazonia:political-level-1 de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_political_level_1/metadata.json"
    title: "Metadatos de mapbiomas-amazonia:political-level-1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_political_level_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-09T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political-level-1"
    alt_label:
      - "mapbiomas-amazonia:political-level-1"
      - "geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7189457
      sha256: "f4e6870417b810ab82345e58bdd27891c90a1aeb351ea6be03c3cbed8096cea2"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48381053
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 12010617
      sha256: "b7ea177f265fb0d2fb0f11c674a3068252c76cbcac11ae052806057ef85b8376"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_political_level_1/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_political_level_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_political_level_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.6172, -20.5351, -43.3993, 10.0592]
---

# political-level-1

Capa vectorial mapbiomas-amazonia:political-level-1 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-amazonia:political-level-1`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1)[^archive]
- **Fecha de archivado:** `2026-09-09`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 91
- **Extensión WGS84:** `[-79.6172, -20.5351, -43.3993, 10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_political_level_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_political_level_1`).
[^metadata]: Metadatos de mapbiomas-amazonia:political-level-1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_political_level_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_political_level_1/datapackage.json`).
