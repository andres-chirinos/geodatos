---
type: "Dataset"
title: "hidroe-pt"
description: "Capa vectorial pres-amen:hidroe-pt de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_hidroe_pt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_hidroe_pt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_hidroe_pt/metadata.json"
    title: "Metadatos de pres-amen:hidroe-pt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_hidroe_pt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hidroe-pt"
    alt_label:
      - "pres-amen:hidroe-pt"
      - "geodatosbolivia_raisg_ama_pres_amen_hidroe_pt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_hidroe_pt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 108983
      sha256: "52dcd13d8e3d15bbc79f2a284a6634033b2952b98c9d479c639a6862ba99bbb6"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_hidroe_pt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 880729
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_hidroe_pt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 89296
      sha256: "e5b31bc0b50de8619cdef60c8688d6497bcf8c55e10e89c7a70d9c6e8422534d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_hidroe_pt/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_hidroe_pt/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_hidroe_pt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.453822, -20.018673, -44.569167, 8.304742]
---

# hidroe-pt

Capa vectorial pres-amen:hidroe-pt de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pres-amen:hidroe-pt`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_pres_amen_hidroe_pt`](https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_hidroe_pt)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1581
- **Extensión WGS84:** `[-79.453822, -20.018673, -44.569167, 8.304742]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_hidroe_pt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_hidroe_pt) (`https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_hidroe_pt`).
[^metadata]: Metadatos de pres-amen:hidroe-pt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_hidroe_pt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_hidroe_pt/datapackage.json`).
