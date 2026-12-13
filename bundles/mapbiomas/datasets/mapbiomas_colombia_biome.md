---
type: "Dataset"
title: "biome"
description: "Capa vectorial mapbiomas-colombia:biome de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biome"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_biome)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biome/metadata.json"
    title: "Metadatos de mapbiomas-colombia:biome en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biome/datapackage.json"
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
      - "mapbiomas-colombia:biome"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_biome"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biome/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2392162
      sha256: "44f577cf79fca9bfc92154c52f6d04d431c3d52a6e2f4bb92a71e2fbcc7a6b84"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biome/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11043209
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biome/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 370484
      sha256: "9618e27c6fb8736494dd8e4be212f1ac5123e940a547516a024518313b7e9864"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biome/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biome/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biome/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.7448, -4.2259, -66.8569, 13.4038]
---

# biome

Capa vectorial mapbiomas-colombia:biome de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:biome`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_biome`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biome)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-81.7448, -4.2259, -66.8569, 13.4038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biome/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_biome) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biome`).
[^metadata]: Metadatos de mapbiomas-colombia:biome en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biome/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biome/datapackage.json`).
