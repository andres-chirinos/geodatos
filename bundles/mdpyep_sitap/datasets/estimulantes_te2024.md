---
type: "Dataset"
title: "te2024"
description: "Capa vectorial Estimulantes:te2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_te2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_estimulantes_te2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_te2024/metadata.json"
    title: "Metadatos de Estimulantes:te2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_te2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "te2024"
    alt_label:
      - "Estimulantes:te2024"
      - "geodatosbolivia_mdpyep_sitap_estimulantes_te2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_te2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4884
      sha256: "2c48eaa34670e1145125f91e3e2236e4bd2232acbad9ab068d31ad84b797bac9"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_te2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7663
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_te2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22445
      sha256: "6fd0915f8ad65edd444771729dcfe0f4b4bd750e964e2e9c85b89293f3930e50"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_te2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_te2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_te2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.311875, -17.429973, -64.510662, -15.365466]
---

# te2024

Capa vectorial Estimulantes:te2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Estimulantes:te2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_estimulantes_te2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_te2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.311875, -17.429973, -64.510662, -15.365466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_te2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_estimulantes_te2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_te2024`).
[^metadata]: Metadatos de Estimulantes:te2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_te2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_te2024/datapackage.json`).
