---
type: "Dataset"
title: "atlantic_forest_limit"
description: "Capa vectorial mapbiomas-bosque-col3:atlantic_forest_limit de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_atlantic_forest_limit/metadata.json"
    title: "Metadatos de mapbiomas-bosque-col3:atlantic_forest_limit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_atlantic_forest_limit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "atlantic_forest_limit"
    alt_label:
      - "mapbiomas-bosque-col3:atlantic_forest_limit"
      - "geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2171904
      sha256: "f8d6104ca44611e25aaa9781bf5f99d10852aed05145b54d467c8aeafa6142fc"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10704384
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 629130
      sha256: "8c567bb919930e0a7729baaf726b16c8c6a46de926e55d9effa01441cf1e50f4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_atlantic_forest_limit/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_atlantic_forest_limit/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_atlantic_forest_limit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.9838, -33.752, -34.7937, -2.746]
---

# atlantic_forest_limit

Capa vectorial mapbiomas-bosque-col3:atlantic_forest_limit de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bosque-col3:atlantic_forest_limit`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-57.9838, -33.752, -34.7937, -2.746]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_atlantic_forest_limit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_atlantic_forest_limit`).
[^metadata]: Metadatos de mapbiomas-bosque-col3:atlantic_forest_limit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_atlantic_forest_limit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_atlantic_forest_limit/datapackage.json`).
