---
type: "Dataset"
title: "Achiote_Load_2023"
description: "Capa vectorial Industriales:Achiote_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_achiote_load_2023/metadata.json"
    title: "Metadatos de Industriales:Achiote_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_achiote_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Achiote_Load_2023"
    alt_label:
      - "Industriales:Achiote_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28524
      sha256: "75c68e2d9934e9742b9e2cea9a799da9b4b8fdb13e873f3ec58639314e834ec6"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 140101
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54894
      sha256: "a74d9adde10ad633b0193e06ccdf1cafa4840cd3de9baab51ea237da353102d6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_achiote_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_achiote_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_achiote_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.534566, -18.014768, -60.690649, -11.255209]
---

# Achiote_Load_2023

Capa vectorial Industriales:Achiote_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Industriales:Achiote_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 393
- **Extensión WGS84:** `[-68.534566, -18.014768, -60.690649, -11.255209]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_achiote_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_achiote_load_2023`).
[^metadata]: Metadatos de Industriales:Achiote_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_achiote_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_achiote_load_2023/datapackage.json`).
