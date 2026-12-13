---
type: "Dataset"
title: "cabe-cuen"
description: "Capa vectorial serv-ecos:cabe-cuen de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cabe_cuen/metadata.json"
    title: "Metadatos de serv-ecos:cabe-cuen en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cabe_cuen/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cabe-cuen"
    alt_label:
      - "serv-ecos:cabe-cuen"
      - "geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9094487
      sha256: "9fce661c1395087a37c9c19b177bcf632d704aee89061210beeb04c4ae3521d4"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70385818
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4631292
      sha256: "f0585242456c47490319e1e3a3bc226a34cd5d42450a371abf067aa576b0bcab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cabe_cuen/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cabe_cuen/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cabe_cuen/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.617211, -20.53515, -43.444967, 9.974062]
---

# cabe-cuen

Capa vectorial serv-ecos:cabe-cuen de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `serv-ecos:cabe-cuen`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen`](https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 7181
- **Extensión WGS84:** `[-79.617211, -20.53515, -43.444967, 9.974062]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cabe_cuen/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen) (`https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_cabe_cuen`).
[^metadata]: Metadatos de serv-ecos:cabe-cuen en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cabe_cuen/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cabe_cuen/datapackage.json`).
