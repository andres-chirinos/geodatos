---
type: "Dataset"
title: "frutilla2024"
description: "Capa vectorial Frutales:frutilla2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_frutilla2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_frutilla2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_frutilla2024/metadata.json"
    title: "Metadatos de Frutales:frutilla2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_frutilla2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "frutilla2024"
    alt_label:
      - "Frutales:frutilla2024"
      - "geodatosbolivia_mdpyep_sitap_frutales_frutilla2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_frutilla2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8754
      sha256: "bae314dd9fb4b603b7c1018344a60358b309d20588dfb845701050571dc04264"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_frutilla2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25321
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_frutilla2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28433
      sha256: "447bc7675d790878a43dd47c21cf4fe62fc4934f327cab59f56ffa72c8faa0a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_frutilla2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_frutilla2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_frutilla2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.641734, -21.796824, -63.697382, -16.024952]
---

# frutilla2024

Capa vectorial Frutales:frutilla2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Frutales:frutilla2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_frutales_frutilla2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_frutilla2024)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 72
- **Extensión WGS84:** `[-67.641734, -21.796824, -63.697382, -16.024952]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_frutilla2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_frutilla2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_frutilla2024`).
[^metadata]: Metadatos de Frutales:frutilla2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_frutilla2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_frutilla2024/datapackage.json`).
