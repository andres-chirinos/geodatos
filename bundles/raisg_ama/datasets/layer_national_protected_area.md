---
type: "Dataset"
title: "national_protected_area"
description: "Capa vectorial layer:national_protected_area de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_layer_national_protected_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_national_protected_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_national_protected_area/metadata.json"
    title: "Metadatos de layer:national_protected_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_national_protected_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "national_protected_area"
    alt_label:
      - "layer:national_protected_area"
      - "geodatosbolivia_raisg_ama_layer_national_protected_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_national_protected_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7346921
      sha256: "e82ccd5202b92a512004c7c6cf6071d33c02f0328a71e03c63562f4339cc375d"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_national_protected_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19253121
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_national_protected_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 788421
      sha256: "5dbf32b36f044019cee52510b64bf819053ffa8a5ec78d79e9d5b319397ca127"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_national_protected_area/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_national_protected_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_national_protected_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.428035, -19.761608, -43.460748, 9.82]
---

# national_protected_area

Capa vectorial layer:national_protected_area de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `layer:national_protected_area`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_layer_national_protected_area`](https://archive.org/details/geodatosbolivia_raisg_ama_layer_national_protected_area)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 362
- **Extensión WGS84:** `[-79.428035, -19.761608, -43.460748, 9.82]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_national_protected_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_national_protected_area) (`https://archive.org/details/geodatosbolivia_raisg_ama_layer_national_protected_area`).
[^metadata]: Metadatos de layer:national_protected_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_national_protected_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_national_protected_area/datapackage.json`).
