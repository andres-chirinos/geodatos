---
type: "Dataset"
title: "department"
description: "Capa vectorial layer:department de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_layer_department"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_department)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department/metadata.json"
    title: "Metadatos de layer:department en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "department"
    alt_label:
      - "layer:department"
      - "geodatosbolivia_raisg_ama_layer_department"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_department/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4783190
      sha256: "3e1e6579799c650f62b9635c620dd82c7278d328546bdb06445c2e569816abad"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_department/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15048013
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_department/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 668308
      sha256: "46c4be5cbf6c0d3b29f43576c190966f6024bea9c339e2c0832ee03753c60f30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.617211, -20.53515, -43.399318, 10.059151]
---

# department

Capa vectorial layer:department de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `layer:department`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_layer_department`](https://archive.org/details/geodatosbolivia_raisg_ama_layer_department)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 91
- **Extensión WGS84:** `[-79.617211, -20.53515, -43.399318, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_department) (`https://archive.org/details/geodatosbolivia_raisg_ama_layer_department`).
[^metadata]: Metadatos de layer:department en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department/datapackage.json`).
