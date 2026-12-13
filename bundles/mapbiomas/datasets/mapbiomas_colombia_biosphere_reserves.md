---
type: "Dataset"
title: "biosphere_reserves"
description: "Capa vectorial mapbiomas-colombia:biosphere_reserves de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biosphere_reserves/metadata.json"
    title: "Metadatos de mapbiomas-colombia:biosphere_reserves en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biosphere_reserves/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biosphere_reserves"
    alt_label:
      - "mapbiomas-colombia:biosphere_reserves"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 489891
      sha256: "5b58df63f8d95b1297aebc0e81457d4e5d078437c694b46fc91ea7ecf61b9fc1"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2425584
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 64430
      sha256: "e488d8eac800fc03a052115755f94ad5aa3b2a6811dcf3b3185e17c2976df954"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biosphere_reserves/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biosphere_reserves/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biosphere_reserves/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.7448, 1.5819, -67.4237, 13.4038]
---

# biosphere_reserves

Capa vectorial mapbiomas-colombia:biosphere_reserves de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:biosphere_reserves`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-81.7448, 1.5819, -67.4237, 13.4038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biosphere_reserves/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_biosphere_reserves`).
[^metadata]: Metadatos de mapbiomas-colombia:biosphere_reserves en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biosphere_reserves/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_biosphere_reserves/datapackage.json`).
