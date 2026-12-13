---
type: "Dataset"
title: "biome"
description: "Capa vectorial mapbiomas-venezuela:biome de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biome/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:biome en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biome/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biome"
    alt_label:
      - "mapbiomas-venezuela:biome"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6316080
      sha256: "a9df53615c3e9a33970098a2f1e843b50e6c3aa71d7e12c482694c5458cee646"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43082173
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3703860
      sha256: "634b9cd4ae9ebbabf4aa2ee6892703af5c03bcff3bed0e08dbe4a4c287a80a06"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biome/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biome/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biome/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.3668, 0.6469, -59.7404, 15.671]
---

# biome

Capa vectorial mapbiomas-venezuela:biome de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:biome`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-73.3668, 0.6469, -59.7404, 15.671]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biome/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_biome`).
[^metadata]: Metadatos de mapbiomas-venezuela:biome en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biome/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_biome/datapackage.json`).
