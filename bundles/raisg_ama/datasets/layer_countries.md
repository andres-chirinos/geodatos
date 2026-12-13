---
type: "Dataset"
title: "countries"
description: "Capa vectorial layer:countries de RAISG - AMA archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "raisg_ama"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_layer_countries"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_countries)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_countries/metadata.json"
    title: "Metadatos de layer:countries en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_countries/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "countries"
    alt_label:
      - "layer:countries"
      - "geodatosbolivia_raisg_ama_layer_countries"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_countries/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2603650
      sha256: "5314cd2e0feffa069bf0c2e9c0cdce80e50b374cc179a88a405f9bbaa9c7224c"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_countries/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6996404
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_countries/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 306680
      sha256: "7c52a125f751437589c06ac5a5e9dd5efbfce1dd970dda972e35b9ea1505cbd9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/raisg_ama.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_countries/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_countries/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_countries/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.617211, -20.53515, -43.399318, 10.059151]
---

# countries

Capa vectorial layer:countries de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `layer:countries`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_layer_countries`](https://archive.org/details/geodatosbolivia_raisg_ama_layer_countries)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-79.617211, -20.53515, -43.399318, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_countries/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_countries) (`https://archive.org/details/geodatosbolivia_raisg_ama_layer_countries`).
[^metadata]: Metadatos de layer:countries en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_countries/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_countries/datapackage.json`).
