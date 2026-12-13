---
type: "Dataset"
title: "political_level_1"
description: "Capa vectorial mapbiomas-bosque-col3:political_level_1 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_1/metadata.json"
    title: "Metadatos de mapbiomas-bosque-col3:political_level_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political_level_1"
    alt_label:
      - "mapbiomas-bosque-col3:political_level_1"
      - "geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4299421
      sha256: "208bcdd92485dbf1fd2cdcbbe82da10571db3d6caad7416c2dfaf17ab664d132"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23173504
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1391146
      sha256: "bd712820e798fe5cc16be3fb4dc40557adc02a8e24ca9dc73b2d820d29d41992"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_1/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.9838, -33.7512, -34.7937, -2.7499]
---

# political_level_1

Capa vectorial mapbiomas-bosque-col3:political_level_1 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bosque-col3:political_level_1`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-57.9838, -33.7512, -34.7937, -2.7499]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_political_level_1`).
[^metadata]: Metadatos de mapbiomas-bosque-col3:political_level_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_political_level_1/datapackage.json`).
