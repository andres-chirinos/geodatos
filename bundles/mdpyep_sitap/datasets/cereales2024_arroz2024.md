---
type: "Dataset"
title: "arroz2024"
description: "Capa vectorial Cereales2024:arroz2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_arroz2024/metadata.json"
    title: "Metadatos de Cereales2024:arroz2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_arroz2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "arroz2024"
    alt_label:
      - "Cereales2024:arroz2024"
      - "geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 167646
      sha256: "65d3b4da8e5d1ce054beb6a8249736a52625ea6add8c089771742021e4665afd"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1028887
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 185365
      sha256: "b3768e656f6e711e59372f2e21746fbb37a73df6d0c8756c5e093f76f685b143"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_arroz2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_arroz2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_arroz2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5525, -22.772458, -57.701503, -10.058394]
---

# arroz2024

Capa vectorial Cereales2024:arroz2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Cereales2024:arroz2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2831
- **Extensión WGS84:** `[-69.5525, -22.772458, -57.701503, -10.058394]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_arroz2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_cereales2024_arroz2024`).
[^metadata]: Metadatos de Cereales2024:arroz2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_arroz2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/cereales2024_arroz2024/datapackage.json`).
