---
type: "Dataset"
title: "watersheds"
description: "Capa vectorial mapbiomas-argentina:watersheds de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_watersheds/metadata.json"
    title: "Metadatos de mapbiomas-argentina:watersheds en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_watersheds/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "watersheds"
    alt_label:
      - "mapbiomas-argentina:watersheds"
      - "geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8161297
      sha256: "c3fd659a6301c4791960036d8b510bb54794a15c7924fa256e195a6f735f80f4"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46641220
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2320552
      sha256: "b7f2a61f26fc253247900dc3a92f63a563ea409ad6ea59defd248d3a11e3526d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_watersheds/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_watersheds/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_watersheds/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5666, -55.0635, -53.6374, -21.7811]
---

# watersheds

Capa vectorial mapbiomas-argentina:watersheds de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-argentina:watersheds`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 255
- **Extensión WGS84:** `[-73.5666, -55.0635, -53.6374, -21.7811]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_watersheds/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_watersheds`).
[^metadata]: Metadatos de mapbiomas-argentina:watersheds en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_watersheds/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_watersheds/datapackage.json`).
