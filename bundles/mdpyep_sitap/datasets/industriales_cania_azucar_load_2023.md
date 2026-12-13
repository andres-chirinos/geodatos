---
type: "Dataset"
title: "Cania_Azucar_Load_2023"
description: "Capa vectorial Industriales:Cania_Azucar_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_cania_azucar_load_2023/metadata.json"
    title: "Metadatos de Industriales:Cania_Azucar_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_cania_azucar_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cania_Azucar_Load_2023"
    alt_label:
      - "Industriales:Cania_Azucar_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77090
      sha256: "032f4adfbce0350008fa7410b37658052bf6708aa74358580eefc1472d24fe64"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 425268
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93334
      sha256: "3f73d257ffd9da61ea22842891972545a64897589bbd9823f58f1222c784fd5f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_cania_azucar_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_cania_azucar_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_cania_azucar_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.222062, -22.851619, -57.823617, -10.261954]
---

# Cania_Azucar_Load_2023

Capa vectorial Industriales:Cania_Azucar_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Industriales:Cania_Azucar_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1137
- **Extensión WGS84:** `[-69.222062, -22.851619, -57.823617, -10.261954]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_cania_azucar_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_cania_azucar_load_2023`).
[^metadata]: Metadatos de Industriales:Cania_Azucar_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_cania_azucar_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_cania_azucar_load_2023/datapackage.json`).
