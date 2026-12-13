---
type: "Dataset"
title: "papa2024"
description: "Capa vectorial Tuberculos:papa2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_papa2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_tuberculos_papa2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_papa2024/metadata.json"
    title: "Metadatos de Tuberculos:papa2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_papa2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "papa2024"
    alt_label:
      - "Tuberculos:papa2024"
      - "geodatosbolivia_mdpyep_sitap_tuberculos_papa2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_papa2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 586620
      sha256: "d85e81679096f28249383c81375ed1efbb48f0a8c42435cb1450a323d8484d09"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_papa2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3612637
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_papa2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 459389
      sha256: "f449d0df211c880e35a0b14f3d6e44ff6a817980a72fff830fb7a169f48633e9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_papa2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_papa2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_papa2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.3903, -22.851619, -57.843124, -11.952297]
---

# papa2024

Capa vectorial Tuberculos:papa2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Tuberculos:papa2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_tuberculos_papa2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_papa2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10507
- **Extensión WGS84:** `[-69.3903, -22.851619, -57.843124, -11.952297]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_papa2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_tuberculos_papa2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_papa2024`).
[^metadata]: Metadatos de Tuberculos:papa2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_papa2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_papa2024/datapackage.json`).
