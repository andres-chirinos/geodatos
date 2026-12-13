---
type: "Dataset"
title: "ciruelo2024"
description: "Capa vectorial Frutales:ciruelo2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_ciruelo2024/metadata.json"
    title: "Metadatos de Frutales:ciruelo2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_ciruelo2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ciruelo2024"
    alt_label:
      - "Frutales:ciruelo2024"
      - "geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13438
      sha256: "413c465680562846ab234231d121f543570b4c3b6a89af65cabd537fd54c7e5e"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49648
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32571
      sha256: "a3bb309572db0d23e4dfcf6c167debfb5e964891c71fe5b4860cc545bffe62c0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_ciruelo2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_ciruelo2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_ciruelo2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.978953, -22.179079, -59.289463, -15.479289]
---

# ciruelo2024

Capa vectorial Frutales:ciruelo2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Frutales:ciruelo2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 142
- **Extensión WGS84:** `[-68.978953, -22.179079, -59.289463, -15.479289]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_ciruelo2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_ciruelo2024`).
[^metadata]: Metadatos de Frutales:ciruelo2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_ciruelo2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_ciruelo2024/datapackage.json`).
