---
type: "Dataset"
title: "caniaDeAzucar2024"
description: "Capa vectorial Industriales:caniaDeAzucar2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_caniadeazucar2024/metadata.json"
    title: "Metadatos de Industriales:caniaDeAzucar2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_caniadeazucar2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "caniaDeAzucar2024"
    alt_label:
      - "Industriales:caniaDeAzucar2024"
      - "geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 76787
      sha256: "c57b778c9010ab5072c3e53e9d93884cd7009a71abc7299723091087c4a7f68c"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 419597
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92473
      sha256: "cfd2f08b52c70297d74cd159053581c8217b66726fa9e63cd8cb85d0e0281a4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_caniadeazucar2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_caniadeazucar2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_caniadeazucar2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.222062, -22.851619, -57.823617, -10.261954]
---

# caniaDeAzucar2024

Capa vectorial Industriales:caniaDeAzucar2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Industriales:caniaDeAzucar2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1137
- **Extensión WGS84:** `[-69.222062, -22.851619, -57.823617, -10.261954]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_caniadeazucar2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_caniadeazucar2024`).
[^metadata]: Metadatos de Industriales:caniaDeAzucar2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_caniadeazucar2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_caniadeazucar2024/datapackage.json`).
