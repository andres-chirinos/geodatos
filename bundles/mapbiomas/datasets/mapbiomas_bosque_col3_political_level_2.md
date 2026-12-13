---
type: "Dataset"
title: "political_level_2"
description: "Capa vectorial mapbiomas-bosque-col3:political_level_2 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_2/metadata.json"
    title: "Metadatos de mapbiomas-bosque-col3:political_level_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political_level_2"
    alt_label:
      - "mapbiomas-bosque-col3:political_level_2"
      - "geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29997800
      sha256: "4cd50201f0deabe44355608e6e32ad9d2cf1f3f093854fd4f270ba89fe9a4709"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 190814782
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 10338624
      sha256: "9005be0fa7e9634b693e7d7dcf4526b48b3af13cc1e4c2ba73b8a057e09e0e56"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_2/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.9838, -33.7512, -34.7937, -2.7499]
---

# political_level_2

Capa vectorial mapbiomas-bosque-col3:political_level_2 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bosque-col3:political_level_2`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3740
- **Extensión WGS84:** `[-57.9838, -33.7512, -34.7937, -2.7499]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_2`).
[^metadata]: Metadatos de mapbiomas-bosque-col3:political_level_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_2/datapackage.json`).
