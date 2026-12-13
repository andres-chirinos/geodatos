---
type: "Dataset"
title: "pinia2024"
description: "Capa vectorial Frutales:pinia2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_pinia2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_pinia2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_pinia2024/metadata.json"
    title: "Metadatos de Frutales:pinia2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_pinia2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pinia2024"
    alt_label:
      - "Frutales:pinia2024"
      - "geodatosbolivia_mdpyep_sitap_frutales_pinia2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_pinia2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58174
      sha256: "6684bfd0c2183aa5e3ce0670cca3c96c22bfa273b3e55a049553619eb5dae812"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_pinia2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 310240
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_pinia2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77516
      sha256: "87674ae098a0d7340c1b590f1d1b32e3aeb5618220b2229046e58c7ebad57381"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_pinia2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_pinia2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_pinia2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.403648, -21.523673, -58.383979, -9.979123]
---

# pinia2024

Capa vectorial Frutales:pinia2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Frutales:pinia2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_frutales_pinia2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_pinia2024)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 890
- **Extensión WGS84:** `[-69.403648, -21.523673, -58.383979, -9.979123]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_pinia2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_pinia2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_pinia2024`).
[^metadata]: Metadatos de Frutales:pinia2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_pinia2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_pinia2024/datapackage.json`).
