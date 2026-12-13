---
type: "Dataset"
title: "centeno2024"
description: "Capa vectorial Cereales2024:centeno2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_centeno2024/metadata.json"
    title: "Metadatos de Cereales2024:centeno2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_centeno2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "centeno2024"
    alt_label:
      - "Cereales2024:centeno2024"
      - "geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10750
      sha256: "f06164166f7c01aab0ce79be92bb8e6f9bd7fd091db0aed04ea3265518bf512f"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39611
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28713
      sha256: "aee0fd920ad9d01ecd8e2a8a399a1e00ac22e9ed20f82c44e12eaa7f260f5d58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_centeno2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_centeno2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_centeno2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.653514, -21.520937, -64.956798, -16.214282]
---

# centeno2024

Capa vectorial Cereales2024:centeno2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Cereales2024:centeno2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-68.653514, -21.520937, -64.956798, -16.214282]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_centeno2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_centeno2024`).
[^metadata]: Metadatos de Cereales2024:centeno2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_centeno2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_centeno2024/datapackage.json`).
