---
type: "Dataset"
title: "department_protected_area"
description: "Capa vectorial layer:department_protected_area de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_layer_department_protected_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_department_protected_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department_protected_area/metadata.json"
    title: "Metadatos de layer:department_protected_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department_protected_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "department_protected_area"
    alt_label:
      - "layer:department_protected_area"
      - "geodatosbolivia_raisg_ama_layer_department_protected_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_department_protected_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3513872
      sha256: "b934bf1978848846ab35338f5573ed2b37412271f09c6a85d22d238a05845ea8"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_department_protected_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8284493
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_department_protected_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 373141
      sha256: "c8f03af3a62c2d5af3e93de58f87fd49604d59d876abb62bafb2be811375cbcc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department_protected_area/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department_protected_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department_protected_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.308576, -20.464139, -43.399318, 4.095767]
---

# department_protected_area

Capa vectorial layer:department_protected_area de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `layer:department_protected_area`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_layer_department_protected_area`](https://archive.org/details/geodatosbolivia_raisg_ama_layer_department_protected_area)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 347
- **Extensión WGS84:** `[-79.308576, -20.464139, -43.399318, 4.095767]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department_protected_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_department_protected_area) (`https://archive.org/details/geodatosbolivia_raisg_ama_layer_department_protected_area`).
[^metadata]: Metadatos de layer:department_protected_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department_protected_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_department_protected_area/datapackage.json`).
