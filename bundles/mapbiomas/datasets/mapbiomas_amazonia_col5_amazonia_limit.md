---
type: "Dataset"
title: "amazonia_limit"
description: "Capa vectorial mapbiomas-amazonia-col5:amazonia_limit de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_amazonia_limit/metadata.json"
    title: "Metadatos de mapbiomas-amazonia-col5:amazonia_limit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_amazonia_limit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-09T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "amazonia_limit"
    alt_label:
      - "mapbiomas-amazonia-col5:amazonia_limit"
      - "geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1443336
      sha256: "e52ad6277ec41a891eb60d9560731ffc6916796d986363d6cadeb885ad45583f"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5727261
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17076871
      sha256: "4bfab60eb5627d0b4bc986f190c706f679182a20f4b8fac0d19805beb67d3452"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_amazonia_limit/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_amazonia_limit/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_amazonia_limit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.6172, -20.5351, -43.3993, 10.0592]
---

# amazonia_limit

Capa vectorial mapbiomas-amazonia-col5:amazonia_limit de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-amazonia-col5:amazonia_limit`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit)[^archive]
- **Fecha de archivado:** `2026-09-09`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-79.6172, -20.5351, -43.3993, 10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_amazonia_limit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_col5_amazonia_limit`).
[^metadata]: Metadatos de mapbiomas-amazonia-col5:amazonia_limit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_amazonia_limit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_col5_amazonia_limit/datapackage.json`).
