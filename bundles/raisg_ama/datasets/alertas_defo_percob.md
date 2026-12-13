---
type: "Dataset"
title: "defo-percob"
description: "defo-percob"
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_alertas_defo_percob"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_alertas_defo_percob)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/alertas_defo_percob/metadata.json"
    title: "Metadatos de alertas:defo-percob en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/alertas_defo_percob/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "defo-percob"
    alt_label:
      - "alertas:defo-percob"
      - "geodatosbolivia_raisg_ama_alertas_defo_percob"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_alertas_defo_percob/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49052874
      sha256: "00b50b8697b468da508e34766f4b4c99da7c390f9ec0dfa4bd0e319021ece02a"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_alertas_defo_percob/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 553484861
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_alertas_defo_percob/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20348900
      sha256: "2ecae5129184d5bdfe1219053c11c511dd829c00c3e555f9951a6793504d3c1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/alertas_defo_percob/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/alertas_defo_percob/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/alertas_defo_percob/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.629627, -20.377833, -43.764304, 10.05646]
---

# defo-percob

defo-percob

## Ficha técnica

- **Capa original:** `alertas:defo-percob`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_alertas_defo_percob`](https://archive.org/details/geodatosbolivia_raisg_ama_alertas_defo_percob)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-78.629627, -20.377833, -43.764304, 10.05646]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/alertas_defo_percob/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_alertas_defo_percob) (`https://archive.org/details/geodatosbolivia_raisg_ama_alertas_defo_percob`).
[^metadata]: Metadatos de alertas:defo-percob en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/alertas_defo_percob/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/alertas_defo_percob/datapackage.json`).
