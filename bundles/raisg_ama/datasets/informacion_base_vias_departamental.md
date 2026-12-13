---
type: "Dataset"
title: "vias_departamental"
description: "Capa vectorial informacion_base:vias_departamental de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_informacion_base_vias_departamental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_informacion_base_vias_departamental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_departamental/metadata.json"
    title: "Metadatos de informacion_base:vias_departamental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_departamental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias_departamental"
    alt_label:
      - "informacion_base:vias_departamental"
      - "geodatosbolivia_raisg_ama_informacion_base_vias_departamental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_informacion_base_vias_departamental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48164165
      sha256: "d41b25fa97f028864497e6e764d238b58b976edb2cb47e418d30e2855cf8b556"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_informacion_base_vias_departamental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 138851451
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_informacion_base_vias_departamental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2536275
      sha256: "5e7b35aadcd8710286e8ae13ba6e35a91e29b142fe25dfcbc865afb7b28c337c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_departamental/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_departamental/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_departamental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.436632, -18.048046, -43.978875, 4.664115]
---

# vias_departamental

Capa vectorial informacion_base:vias_departamental de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `informacion_base:vias_departamental`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_informacion_base_vias_departamental`](https://archive.org/details/geodatosbolivia_raisg_ama_informacion_base_vias_departamental)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 7460
- **Extensión WGS84:** `[-79.436632, -18.048046, -43.978875, 4.664115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_departamental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_informacion_base_vias_departamental) (`https://archive.org/details/geodatosbolivia_raisg_ama_informacion_base_vias_departamental`).
[^metadata]: Metadatos de informacion_base:vias_departamental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_departamental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_departamental/datapackage.json`).
