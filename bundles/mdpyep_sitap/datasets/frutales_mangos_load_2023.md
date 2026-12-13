---
type: "Dataset"
title: "Mangos_Load_2023"
description: "Capa vectorial Frutales:Mangos_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_mangos_load_2023/metadata.json"
    title: "Metadatos de Frutales:Mangos_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_mangos_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mangos_Load_2023"
    alt_label:
      - "Frutales:Mangos_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27932
      sha256: "26b4b5c02229705ff70aa7ffdb61006fddb5253d79d20c9d5d530b5d71b360dd"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 130226
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50206
      sha256: "1fc1c31b22a7266d92776eb3d500f99b7fcfe3a1c1a6037f99b6dcd6d17b3ca7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_mangos_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_mangos_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_mangos_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.968674, -22.659381, -58.636519, -10.398056]
---

# Mangos_Load_2023

Capa vectorial Frutales:Mangos_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Frutales:Mangos_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 368
- **Extensión WGS84:** `[-68.968674, -22.659381, -58.636519, -10.398056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_mangos_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_mangos_load_2023`).
[^metadata]: Metadatos de Frutales:Mangos_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_mangos_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_mangos_load_2023/datapackage.json`).
