---
type: "Dataset"
title: "Sorgo_Load_2023"
description: "Capa vectorial AgricolaCereales2023:Sorgo_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_sorgo_load_2023/metadata.json"
    title: "Metadatos de AgricolaCereales2023:Sorgo_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_sorgo_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sorgo_Load_2023"
    alt_label:
      - "AgricolaCereales2023:Sorgo_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42345
      sha256: "e2246f551e071e312d3ce0e204db09de9d8538468799035b329f6454c08bd573"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 251086
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65137
      sha256: "cb73e67c35d1d514c432c8203a6cfb0567adc2d187c956a057e422aa2c87f0f0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_sorgo_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_sorgo_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_sorgo_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.371753, -21.990998, -57.823617, -13.556431]
---

# Sorgo_Load_2023

Capa vectorial AgricolaCereales2023:Sorgo_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `AgricolaCereales2023:Sorgo_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 693
- **Extensión WGS84:** `[-68.371753, -21.990998, -57.823617, -13.556431]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_sorgo_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_agricolacereales2023_sorgo_load_2023`).
[^metadata]: Metadatos de AgricolaCereales2023:Sorgo_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_sorgo_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/agricolacereales2023_sorgo_load_2023/datapackage.json`).
