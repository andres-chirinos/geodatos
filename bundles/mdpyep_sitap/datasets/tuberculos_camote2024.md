---
type: "Dataset"
title: "camote2024"
description: "Capa vectorial Tuberculos:camote2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_camote2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_tuberculos_camote2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_camote2024/metadata.json"
    title: "Metadatos de Tuberculos:camote2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_camote2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "camote2024"
    alt_label:
      - "Tuberculos:camote2024"
      - "geodatosbolivia_mdpyep_sitap_tuberculos_camote2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_camote2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43917
      sha256: "365d80750045867afe4df55d47ff7196654ae0a5dc5224247c11055eb75bba39"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_camote2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 217968
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_camote2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67676
      sha256: "738fd8f0c675a559d5f45370c86c8184e2df418c2e4b89a457dfbb466f8b25ba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_camote2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_camote2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_camote2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.932788, -22.355223, -57.701503, -10.551385]
---

# camote2024

Capa vectorial Tuberculos:camote2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Tuberculos:camote2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_tuberculos_camote2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_camote2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 624
- **Extensión WGS84:** `[-68.932788, -22.355223, -57.701503, -10.551385]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_camote2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_tuberculos_camote2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_camote2024`).
[^metadata]: Metadatos de Tuberculos:camote2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_camote2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_camote2024/datapackage.json`).
