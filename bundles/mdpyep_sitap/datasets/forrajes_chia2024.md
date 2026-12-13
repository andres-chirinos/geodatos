---
type: "Dataset"
title: "chia2024"
description: "Capa vectorial Forrajes:chia2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_chia2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_chia2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_chia2024/metadata.json"
    title: "Metadatos de Forrajes:chia2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_chia2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "chia2024"
    alt_label:
      - "Forrajes:chia2024"
      - "geodatosbolivia_mdpyep_sitap_forrajes_chia2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_chia2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13834
      sha256: "801581ba4fe8d606a069c7a0b61f991499725853d336955130e3e7a78f6af281"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_chia2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57491
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_chia2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38608
      sha256: "bd2cb1ed6b010b91719d960e9074150b49367a3368bd7c5066bd906ef36eea41"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_chia2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_chia2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_chia2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.225085, -18.742584, -58.361223, -14.979971]
---

# chia2024

Capa vectorial Forrajes:chia2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Forrajes:chia2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_forrajes_chia2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_chia2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 162
- **Extensión WGS84:** `[-64.225085, -18.742584, -58.361223, -14.979971]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_chia2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_chia2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_chia2024`).
[^metadata]: Metadatos de Forrajes:chia2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_chia2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_chia2024/datapackage.json`).
