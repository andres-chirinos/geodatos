---
type: "Dataset"
title: "vias_nacional"
description: "Capa vectorial informacion_base:vias_nacional de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_informacion_base_vias_nacional"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_informacion_base_vias_nacional)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_nacional/metadata.json"
    title: "Metadatos de informacion_base:vias_nacional en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_nacional/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias_nacional"
    alt_label:
      - "informacion_base:vias_nacional"
      - "geodatosbolivia_raisg_ama_informacion_base_vias_nacional"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_informacion_base_vias_nacional/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 47587944
      sha256: "d786cd76ca6d14ec3c3c9092bac1c1c9134d4853bc99b317fd91063fdc6d180c"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_informacion_base_vias_nacional/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 143717158
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_informacion_base_vias_nacional/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3374283
      sha256: "1100576ced692b9326014cc5880ea17bec72fd3f258b9d2c6bc768add4f8af96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_nacional/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_nacional/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_nacional/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.542281, -20.313987, -43.978883, 9.982556]
---

# vias_nacional

Capa vectorial informacion_base:vias_nacional de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `informacion_base:vias_nacional`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_informacion_base_vias_nacional`](https://archive.org/details/geodatosbolivia_raisg_ama_informacion_base_vias_nacional)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 41113
- **Extensión WGS84:** `[-79.542281, -20.313987, -43.978883, 9.982556]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_nacional/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_informacion_base_vias_nacional) (`https://archive.org/details/geodatosbolivia_raisg_ama_informacion_base_vias_nacional`).
[^metadata]: Metadatos de informacion_base:vias_nacional en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_nacional/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/informacion_base_vias_nacional/datapackage.json`).
