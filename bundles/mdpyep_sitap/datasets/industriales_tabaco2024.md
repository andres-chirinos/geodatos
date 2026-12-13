---
type: "Dataset"
title: "tabaco2024"
description: "Capa vectorial Industriales:tabaco2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_tabaco2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_tabaco2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_tabaco2024/metadata.json"
    title: "Metadatos de Industriales:tabaco2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_tabaco2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tabaco2024"
    alt_label:
      - "Industriales:tabaco2024"
      - "geodatosbolivia_mdpyep_sitap_industriales_tabaco2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_tabaco2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9784
      sha256: "3aaf98887316723ff526e342dba8a432220a0be017c356342a6280dc244ce688"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_tabaco2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31286
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_tabaco2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30871
      sha256: "65a46d1846c2edf5e3dfeae04018690af6dba9bf3844827cd3e24c1306d3714a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_tabaco2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_tabaco2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_tabaco2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.128764, -21.216982, -61.840195, -10.25379]
---

# tabaco2024

Capa vectorial Industriales:tabaco2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Industriales:tabaco2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_industriales_tabaco2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_tabaco2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-69.128764, -21.216982, -61.840195, -10.25379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_tabaco2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_tabaco2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_tabaco2024`).
[^metadata]: Metadatos de Industriales:tabaco2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_tabaco2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_tabaco2024/datapackage.json`).
