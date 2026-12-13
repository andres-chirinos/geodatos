---
type: "Dataset"
title: "Quinua_Load_2023"
description: "Capa vectorial AgricolaCereales2023:Quinua_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_quinua_load_2023/metadata.json"
    title: "Metadatos de AgricolaCereales2023:Quinua_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_quinua_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Quinua_Load_2023"
    alt_label:
      - "AgricolaCereales2023:Quinua_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 154419
      sha256: "dc734742b177c4bb37fd050c175c56c1b952acecf747c43c69ee77f691d521df"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 912636
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 175226
      sha256: "7571826d5b4fed8467b6299524676c3684673950d6dfe0baf808408fd0f8203c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_quinua_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_quinua_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_quinua_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.329632, -22.105484, -62.222999, -15.253913]
---

# Quinua_Load_2023

Capa vectorial AgricolaCereales2023:Quinua_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `AgricolaCereales2023:Quinua_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2588
- **Extensión WGS84:** `[-69.329632, -22.105484, -62.222999, -15.253913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_quinua_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_agricolacereales2023_quinua_load_2023`).
[^metadata]: Metadatos de AgricolaCereales2023:Quinua_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_quinua_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_quinua_load_2023/datapackage.json`).
