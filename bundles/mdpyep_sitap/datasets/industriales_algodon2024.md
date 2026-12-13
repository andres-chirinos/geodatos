---
type: "Dataset"
title: "algodon2024"
description: "Capa vectorial Industriales:algodon2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_algodon2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_algodon2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_algodon2024/metadata.json"
    title: "Metadatos de Industriales:algodon2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_algodon2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "algodon2024"
    alt_label:
      - "Industriales:algodon2024"
      - "geodatosbolivia_mdpyep_sitap_industriales_algodon2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_algodon2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4745
      sha256: "b9b45ef67dbc1a7c773ebc10d77c48882349dbea1ea383055207e6d80453e327"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_algodon2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7464
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_algodon2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22759
      sha256: "44d9c2c592949661c1a0aa6371f60ac2108b7728ace9d9c14e083db87fbaa9db"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_algodon2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_algodon2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_algodon2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.30175, -18.639381, -61.823891, -16.402739]
---

# algodon2024

Capa vectorial Industriales:algodon2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Industriales:algodon2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_industriales_algodon2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_algodon2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-64.30175, -18.639381, -61.823891, -16.402739]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_algodon2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_algodon2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_algodon2024`).
[^metadata]: Metadatos de Industriales:algodon2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_algodon2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_algodon2024/datapackage.json`).
