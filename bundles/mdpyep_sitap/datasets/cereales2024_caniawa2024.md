---
type: "Dataset"
title: "caniawa2024"
description: "Capa vectorial Cereales2024:caniawa2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_caniawa2024/metadata.json"
    title: "Metadatos de Cereales2024:caniawa2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_caniawa2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "caniawa2024"
    alt_label:
      - "Cereales2024:caniawa2024"
      - "geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31603
      sha256: "04b46b2c509f8a7e9701d9cbf76d63b55b64343d8fbec310dc18a3ca9910eebc"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 155820
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60282
      sha256: "ee6c7f1e666283fef87c5ca4c0eac60bb613897f032fa18397273f3604e40308"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_caniawa2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_caniawa2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_caniawa2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.295693, -19.095798, -66.532232, -15.253913]
---

# caniawa2024

Capa vectorial Cereales2024:caniawa2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Cereales2024:caniawa2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 444
- **Extensión WGS84:** `[-69.295693, -19.095798, -66.532232, -15.253913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_caniawa2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_caniawa2024`).
[^metadata]: Metadatos de Cereales2024:caniawa2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_caniawa2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_caniawa2024/datapackage.json`).
