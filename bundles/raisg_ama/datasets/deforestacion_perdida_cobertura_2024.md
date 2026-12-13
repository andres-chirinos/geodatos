---
type: "Dataset"
title: "perdida cobertura vegetal 2024"
description: "Capa vectorial deforestacion:perdida_cobertura_2024 de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_perdida_cobertura_2024/metadata.json"
    title: "Metadatos de deforestacion:perdida_cobertura_2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_perdida_cobertura_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "perdida cobertura vegetal 2024"
    alt_label:
      - "deforestacion:perdida_cobertura_2024"
      - "geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45576551
      sha256: "08b0f1b5c3a095553ddce1c192413285eda682c081faf63ef9ba130443e4243e"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 557109045
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21395895
      sha256: "79197a34351fb1b92b6069e09c6b134a2470bc6903af5a7d4381a8761f88b87b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_perdida_cobertura_2024/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_perdida_cobertura_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_perdida_cobertura_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.506987, -20.477747, -52.544593, -5.216538]
---

# perdida cobertura vegetal 2024

Capa vectorial deforestacion:perdida_cobertura_2024 de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `deforestacion:perdida_cobertura_2024`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024`](https://archive.org/details/geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-79.506987, -20.477747, -52.544593, -5.216538]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_perdida_cobertura_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024) (`https://archive.org/details/geodatosbolivia_raisg_ama_deforestacion_perdida_cobertura_2024`).
[^metadata]: Metadatos de deforestacion:perdida_cobertura_2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_perdida_cobertura_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/deforestacion_perdida_cobertura_2024/datapackage.json`).
