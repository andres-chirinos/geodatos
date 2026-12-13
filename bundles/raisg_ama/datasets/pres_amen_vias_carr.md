---
type: "Dataset"
title: "vias-carr"
description: "Capa vectorial pres-amen:vias-carr de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_vias_carr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_vias_carr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vias_carr/metadata.json"
    title: "Metadatos de pres-amen:vias-carr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vias_carr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias-carr"
    alt_label:
      - "pres-amen:vias-carr"
      - "geodatosbolivia_raisg_ama_pres_amen_vias_carr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_vias_carr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 47894500
      sha256: "d22b80bcd440b769424abaa567747b86278d6e463bb2fe25ec6e5a55e5527b0f"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_vias_carr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 137996060
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_vias_carr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2071380
      sha256: "f1689a26274c1645b656b72b6f3b1157b2ac770add36b422730ca7cc2af87fbb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vias_carr/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vias_carr/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vias_carr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.542281, -20.314368, -43.948212, 9.055509]
---

# vias-carr

Capa vectorial pres-amen:vias-carr de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pres-amen:vias-carr`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_pres_amen_vias_carr`](https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_vias_carr)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 4584
- **Extensión WGS84:** `[-79.542281, -20.314368, -43.948212, 9.055509]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vias_carr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_vias_carr) (`https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_vias_carr`).
[^metadata]: Metadatos de pres-amen:vias-carr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vias_carr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vias_carr/datapackage.json`).
