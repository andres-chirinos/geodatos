---
type: "Dataset"
title: "pnrh_level_2_basin"
description: "Capa vectorial mapbiomas-layers:pnrh_level_2_basin de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_pnrh_level_2_basin/metadata.json"
    title: "Metadatos de mapbiomas-layers:pnrh_level_2_basin en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_pnrh_level_2_basin/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pnrh_level_2_basin"
    alt_label:
      - "mapbiomas-layers:pnrh_level_2_basin"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1113105
      sha256: "b48338a48fa794fe25808cfbd11de8281884e83ea549f3569a1e6f4b8d9504ab"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4209525
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 469397
      sha256: "38dabbd07442e42fdf9e94cbee6ed96009bcb20a606f2ddd05e957e5606222a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_pnrh_level_2_basin/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_pnrh_level_2_basin/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_pnrh_level_2_basin/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9909, -33.7509, -34.7932, 5.2722]
---

# pnrh_level_2_basin

Capa vectorial mapbiomas-layers:pnrh_level_2_basin de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:pnrh_level_2_basin`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 83
- **Extensión WGS84:** `[-73.9909, -33.7509, -34.7932, 5.2722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_pnrh_level_2_basin/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_pnrh_level_2_basin`).
[^metadata]: Metadatos de mapbiomas-layers:pnrh_level_2_basin en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_pnrh_level_2_basin/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_pnrh_level_2_basin/datapackage.json`).
