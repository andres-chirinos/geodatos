---
type: "Dataset"
title: "biome"
description: "Capa vectorial mapbiomas-chaco:biome de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_biome"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_biome)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_biome/metadata.json"
    title: "Metadatos de mapbiomas-chaco:biome en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_biome/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biome"
    alt_label:
      - "mapbiomas-chaco:biome"
      - "geodatosbolivia_mapbiomas_mapbiomas_chaco_biome"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_biome/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31486
      sha256: "e997f0d5016f92cb37228228cbc744d664df332b3f6b3a390b8e37fe0a7d3674"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_biome/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 74138
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_biome/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39076
      sha256: "5a57fae72f56354e789a93b6a247afe9f77b5be567a98fbef856673352bdc9cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_biome/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_biome/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_biome/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.7201, -33.8686, -55.7623, -17.5406]
---

# biome

Capa vectorial mapbiomas-chaco:biome de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-chaco:biome`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_chaco_biome`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_biome)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.7201, -33.8686, -55.7623, -17.5406]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_biome/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_biome) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_biome`).
[^metadata]: Metadatos de mapbiomas-chaco:biome en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_biome/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_biome/datapackage.json`).
