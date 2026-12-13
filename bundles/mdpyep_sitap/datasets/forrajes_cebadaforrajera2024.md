---
type: "Dataset"
title: "cebadaForrajera2024"
description: "Capa vectorial Forrajes:cebadaForrajera2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebadaforrajera2024/metadata.json"
    title: "Metadatos de Forrajes:cebadaForrajera2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebadaforrajera2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cebadaForrajera2024"
    alt_label:
      - "Forrajes:cebadaForrajera2024"
      - "geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 104144
      sha256: "3a11a7cb1899d969c10b9ea2d7ef4e14303978c52cd555ad00f17344bfc18430"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 618167
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119165
      sha256: "0aaaf2a513b9e9aeff7e3278e05a6d7bbf7aaaa29323a8d3d26e078f7d1981da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebadaforrajera2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebadaforrajera2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebadaforrajera2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.329632, -22.023192, -64.159222, -15.467165]
---

# cebadaForrajera2024

Capa vectorial Forrajes:cebadaForrajera2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Forrajes:cebadaForrajera2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1690
- **Extensión WGS84:** `[-69.329632, -22.023192, -64.159222, -15.467165]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebadaforrajera2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_cebadaforrajera2024`).
[^metadata]: Metadatos de Forrajes:cebadaForrajera2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebadaforrajera2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_cebadaforrajera2024/datapackage.json`).
