---
type: "Dataset"
title: "lim_raisg"
description: "Capa vectorial Limite_Referenciales:lim_raisg de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_raisg/metadata.json"
    title: "Metadatos de Limite_Referenciales:lim_raisg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_raisg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lim_raisg"
    alt_label:
      - "Limite_Referenciales:lim_raisg"
      - "geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3299207
      sha256: "9a7e4d3ff17f67206c7528c85cd09dcc9eac36491b2dbf32aecc1b99891c3e55"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7899120
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 145522
      sha256: "7f8f56a381878874de82c44e02c65c3dc3ed7ba00560993375576dfb5cae0b62"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_raisg/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_raisg/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_raisg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.617211, -20.53515, -43.399318, 10.059151]
---

# lim_raisg

Capa vectorial Limite_Referenciales:lim_raisg de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Limite_Referenciales:lim_raisg`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg`](https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-79.617211, -20.53515, -43.399318, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_raisg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg) (`https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_raisg`).
[^metadata]: Metadatos de Limite_Referenciales:lim_raisg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_raisg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_raisg/datapackage.json`).
