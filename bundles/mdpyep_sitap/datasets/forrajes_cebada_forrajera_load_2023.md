---
type: "Dataset"
title: "Cebada_forrajera_Load_2023"
description: "Capa vectorial Forrajes:Cebada_forrajera_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebada_forrajera_load_2023/metadata.json"
    title: "Metadatos de Forrajes:Cebada_forrajera_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebada_forrajera_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cebada_forrajera_Load_2023"
    alt_label:
      - "Forrajes:Cebada_forrajera_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 104671
      sha256: "05d83ccaf2a5065c0e350445a5cde810f34ae944edf39e99f0834b54228a2a3e"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 630031
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119424
      sha256: "f98877913ca7c38ee30eeb489411f9002d1ec5e9a896dee9e669cb79252be61c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebada_forrajera_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebada_forrajera_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebada_forrajera_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.329632, -22.023192, -64.159222, -15.467165]
---

# Cebada_forrajera_Load_2023

Capa vectorial Forrajes:Cebada_forrajera_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Forrajes:Cebada_forrajera_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1690
- **Extensión WGS84:** `[-69.329632, -22.023192, -64.159222, -15.467165]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebada_forrajera_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_cebada_forrajera_load_2023`).
[^metadata]: Metadatos de Forrajes:Cebada_forrajera_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebada_forrajera_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebada_forrajera_load_2023/datapackage.json`).
