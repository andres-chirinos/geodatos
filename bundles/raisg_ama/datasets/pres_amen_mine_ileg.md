---
type: "Dataset"
title: "mine-ileg"
description: "Capa vectorial pres-amen:mine-ileg de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_mine_ileg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_mine_ileg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_ileg/metadata.json"
    title: "Metadatos de pres-amen:mine-ileg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_ileg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mine-ileg"
    alt_label:
      - "pres-amen:mine-ileg"
      - "geodatosbolivia_raisg_ama_pres_amen_mine_ileg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_mine_ileg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5989291
      sha256: "2e6990d907bdae4c048aef8114c6857b0c4fc17ad18f4b9343a01e4b03f5098a"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_mine_ileg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23547658
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_mine_ileg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 460362
      sha256: "d7939c0430c11b3581d08cc44957ed6d5530faa7d569856f2f7ab794549d4c10"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_ileg/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_ileg/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_ileg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.184049, -16.958982, -46.325075, 8.104628]
---

# mine-ileg

Capa vectorial pres-amen:mine-ileg de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pres-amen:mine-ileg`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_pres_amen_mine_ileg`](https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_mine_ileg)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 3816
- **Extensión WGS84:** `[-79.184049, -16.958982, -46.325075, 8.104628]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_ileg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_mine_ileg) (`https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_mine_ileg`).
[^metadata]: Metadatos de pres-amen:mine-ileg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_ileg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_ileg/datapackage.json`).
