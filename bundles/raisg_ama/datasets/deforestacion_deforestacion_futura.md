---
type: "Dataset"
title: "deforestacion_futura"
description: "Capa vectorial deforestacion:deforestacion_futura de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_deforestacion_futura/metadata.json"
    title: "Metadatos de deforestacion:deforestacion_futura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_deforestacion_futura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "deforestacion_futura"
    alt_label:
      - "deforestacion:deforestacion_futura"
      - "geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 594600
      sha256: "3ed6e2333e1d08f9580211e7d1f1439a6cf0dd0ca15494265c9afa3c7f3785b2"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7891926
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 382904
      sha256: "7671bd664323ef4222e7b293829e349fb1f91fedede8260d703ce5e041b62c26"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_deforestacion_futura/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_deforestacion_futura/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_deforestacion_futura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.616304, -20.540848, -52.816304, 10.059152]
---

# deforestacion_futura

Capa vectorial deforestacion:deforestacion_futura de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `deforestacion:deforestacion_futura`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura`](https://archive.org/details/geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 17762
- **Extensión WGS84:** `[-79.616304, -20.540848, -52.816304, 10.059152]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_deforestacion_futura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura) (`https://archive.org/details/geodatosbolivia_raisg_ama_deforestacion_deforestacion_futura`).
[^metadata]: Metadatos de deforestacion:deforestacion_futura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_deforestacion_futura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_deforestacion_futura/datapackage.json`).
