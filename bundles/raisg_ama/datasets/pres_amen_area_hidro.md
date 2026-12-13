---
type: "Dataset"
title: "area-hidro"
description: "Capa vectorial pres-amen:area-hidro de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_area_hidro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_area_hidro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_area_hidro/metadata.json"
    title: "Metadatos de pres-amen:area-hidro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_area_hidro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "area-hidro"
    alt_label:
      - "pres-amen:area-hidro"
      - "geodatosbolivia_raisg_ama_pres_amen_area_hidro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_area_hidro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 497719
      sha256: "e066cc7bd736a3582cfc746485cf923c3d32371457ff3d5fbf9043ceb4b43d5c"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_area_hidro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1351030
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_area_hidro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90176
      sha256: "83a2d479a07b9546136827ab22251402093372c17313953c5c263cd910d69913"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_area_hidro/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_area_hidro/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_area_hidro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.148504, -20.498382, -43.978894, 10.059151]
---

# area-hidro

Capa vectorial pres-amen:area-hidro de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pres-amen:area-hidro`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_pres_amen_area_hidro`](https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_area_hidro)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 337
- **Extensión WGS84:** `[-78.148504, -20.498382, -43.978894, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_area_hidro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_area_hidro) (`https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_area_hidro`).
[^metadata]: Metadatos de pres-amen:area-hidro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_area_hidro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_area_hidro/datapackage.json`).
