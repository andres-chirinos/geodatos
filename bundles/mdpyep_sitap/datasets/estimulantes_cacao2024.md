---
type: "Dataset"
title: "cacao2024"
description: "Capa vectorial Estimulantes:cacao2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cacao2024/metadata.json"
    title: "Metadatos de Estimulantes:cacao2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cacao2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cacao2024"
    alt_label:
      - "Estimulantes:cacao2024"
      - "geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48515
      sha256: "411ce657febed58c83849a1f28db1a23346f8634a917b6b757c05b868a38f418"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 262601
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 78718
      sha256: "21962cfa215e67271225c85095f8617a4a42159e8bdb369ca419c29b0abd98b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cacao2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cacao2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cacao2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.128764, -17.445188, -63.14423, -10.25379]
---

# cacao2024

Capa vectorial Estimulantes:cacao2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Estimulantes:cacao2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 725
- **Extensión WGS84:** `[-69.128764, -17.445188, -63.14423, -10.25379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cacao2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_cacao2024`).
[^metadata]: Metadatos de Estimulantes:cacao2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cacao2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cacao2024/datapackage.json`).
