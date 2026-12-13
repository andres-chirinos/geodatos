---
type: "Dataset"
title: "garbanzo2024"
description: "Capa vectorial hortalizas:garbanzo2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_garbanzo2024/metadata.json"
    title: "Metadatos de hortalizas:garbanzo2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_garbanzo2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "garbanzo2024"
    alt_label:
      - "hortalizas:garbanzo2024"
      - "geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11405
      sha256: "5c4144fe4aaf8852a3cf7719127f64babeeb72ba76a184e678fe2363af29780d"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40258
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33283
      sha256: "5cbefd666280503f071b184d6423a7cef4e055b6783ffc2159a7b53f48f6a22b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_garbanzo2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_garbanzo2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_garbanzo2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.740641, -21.665409, -61.24397, -15.513212]
---

# garbanzo2024

Capa vectorial hortalizas:garbanzo2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hortalizas:garbanzo2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 114
- **Extensión WGS84:** `[-68.740641, -21.665409, -61.24397, -15.513212]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_garbanzo2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_garbanzo2024`).
[^metadata]: Metadatos de hortalizas:garbanzo2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_garbanzo2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_garbanzo2024/datapackage.json`).
