---
type: "Dataset"
title: "foco_calor_ama_consulta"
description: "Capa vectorial layer:foco_calor_ama_consulta de RAISG - AMA archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "raisg_ama"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_consulta/metadata.json"
    title: "Metadatos de layer:foco_calor_ama_consulta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_consulta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "foco_calor_ama_consulta"
    alt_label:
      - "layer:foco_calor_ama_consulta"
      - "geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26898048
      sha256: "c6e688cb99029061a506ce5ec4f6918a952ae89672619d4fc380e08053d54295"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 205390727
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_consulta/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_consulta/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_consulta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.52012, -20.41291, -43.80088, 9.91905]
---

# foco_calor_ama_consulta

Capa vectorial layer:foco_calor_ama_consulta de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `layer:foco_calor_ama_consulta`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta`](https://archive.org/details/geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-79.52012, -20.41291, -43.80088, 9.91905]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_consulta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta) (`https://archive.org/details/geodatosbolivia_raisg_ama_layer_foco_calor_ama_consulta`).
[^metadata]: Metadatos de layer:foco_calor_ama_consulta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_consulta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_foco_calor_ama_consulta/datapackage.json`).
