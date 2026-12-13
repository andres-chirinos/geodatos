---
type: "Dataset"
title: "alfalfa2024"
description: "Capa vectorial Forrajes:alfalfa2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_alfalfa2024/metadata.json"
    title: "Metadatos de Forrajes:alfalfa2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_alfalfa2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "alfalfa2024"
    alt_label:
      - "Forrajes:alfalfa2024"
      - "geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 221347
      sha256: "a1a429888d776a4b73902274b8a25356c780d482f345be8a0fcece95d65896c1"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1319195
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215339
      sha256: "91eac9995cedc5cabc8fec7c3ec1407963c8f68972981cb66504d8d4d2215867"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_alfalfa2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_alfalfa2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_alfalfa2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.318516, -22.192694, -61.481, -14.979971]
---

# alfalfa2024

Capa vectorial Forrajes:alfalfa2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Forrajes:alfalfa2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3785
- **Extensión WGS84:** `[-69.318516, -22.192694, -61.481, -14.979971]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_alfalfa2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_alfalfa2024`).
[^metadata]: Metadatos de Forrajes:alfalfa2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_alfalfa2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_alfalfa2024/datapackage.json`).
