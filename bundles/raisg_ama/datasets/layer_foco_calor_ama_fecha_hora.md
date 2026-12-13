---
type: "Dataset"
title: "foco_calor_ama_fecha_hora"
description: "Capa vectorial layer:foco_calor_ama_fecha_hora de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_fecha_hora/metadata.json"
    title: "Metadatos de layer:foco_calor_ama_fecha_hora en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_fecha_hora/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "foco_calor_ama_fecha_hora"
    alt_label:
      - "layer:foco_calor_ama_fecha_hora"
      - "geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24886420
      sha256: "d2784ddb9bc90c96bab0560e0dacb93e2a1e34fff173f3ac8c81e1b6938d90e8"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 197476190
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 9700007
      sha256: "f4e7d958ff05c00c8cdf141031dc7197365a8c13e4bf5a47e3df300d51d19451"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_fecha_hora/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_fecha_hora/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_fecha_hora/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.59922, -20.52428, -43.60514, 9.98595]
---

# foco_calor_ama_fecha_hora

Capa vectorial layer:foco_calor_ama_fecha_hora de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `layer:foco_calor_ama_fecha_hora`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora`](https://archive.org/details/geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-79.59922, -20.52428, -43.60514, 9.98595]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_fecha_hora/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora) (`https://archive.org/details/geodatosbolivia_raisg_ama_layer_foco_calor_ama_fecha_hora`).
[^metadata]: Metadatos de layer:foco_calor_ama_fecha_hora en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_fecha_hora/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_fecha_hora/datapackage.json`).
