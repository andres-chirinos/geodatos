---
type: "Dataset"
title: "atlantic_forest_law"
description: "Capa vectorial mapbiomas-layers:atlantic_forest_law de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_atlantic_forest_law/metadata.json"
    title: "Metadatos de mapbiomas-layers:atlantic_forest_law en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_atlantic_forest_law/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "atlantic_forest_law"
    alt_label:
      - "mapbiomas-layers:atlantic_forest_law"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2161789
      sha256: "64acd6a5ca61e0d96fa51d70c58980e57047327991b6c76fdd162ef7153c02aa"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10687922
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 627944
      sha256: "1b922c1111b11add40ec6317dd1011f8ccab51891aa04871d53a4464d37347df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_atlantic_forest_law/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_atlantic_forest_law/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_atlantic_forest_law/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.9838, -33.752, -34.7937, -2.746]
---

# atlantic_forest_law

Capa vectorial mapbiomas-layers:atlantic_forest_law de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:atlantic_forest_law`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-57.9838, -33.752, -34.7937, -2.746]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_atlantic_forest_law/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_atlantic_forest_law`).
[^metadata]: Metadatos de mapbiomas-layers:atlantic_forest_law en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_atlantic_forest_law/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_atlantic_forest_law/datapackage.json`).
