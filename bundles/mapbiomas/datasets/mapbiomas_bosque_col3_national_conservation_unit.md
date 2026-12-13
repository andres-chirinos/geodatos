---
type: "Dataset"
title: "national_conservation_unit"
description: "Capa vectorial mapbiomas-bosque-col3:national_conservation_unit de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_national_conservation_unit/metadata.json"
    title: "Metadatos de mapbiomas-bosque-col3:national_conservation_unit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_national_conservation_unit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "national_conservation_unit"
    alt_label:
      - "mapbiomas-bosque-col3:national_conservation_unit"
      - "geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3867804
      sha256: "d4bd21ee9efeaf0af6462d2595ce58a9221d44d69f0ff9a2c853bd2f4e6393e9"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19763026
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1110393
      sha256: "a78a44edc648e391092377f62e194f55749acc09a660006999c2a383a8f26282"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_national_conservation_unit/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_national_conservation_unit/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_national_conservation_unit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.9697, -32.8412, -34.7946, -2.746]
---

# national_conservation_unit

Capa vectorial mapbiomas-bosque-col3:national_conservation_unit de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bosque-col3:national_conservation_unit`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1086
- **Extensión WGS84:** `[-57.9697, -32.8412, -34.7946, -2.746]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_national_conservation_unit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bosque_col3_national_conservation_unit`).
[^metadata]: Metadatos de mapbiomas-bosque-col3:national_conservation_unit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_national_conservation_unit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bosque_col3_national_conservation_unit/datapackage.json`).
