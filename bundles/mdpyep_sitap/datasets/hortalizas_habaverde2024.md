---
type: "Dataset"
title: "habaVerde2024"
description: "Capa vectorial hortalizas:habaVerde2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_habaverde2024/metadata.json"
    title: "Metadatos de hortalizas:habaVerde2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_habaverde2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "habaVerde2024"
    alt_label:
      - "hortalizas:habaVerde2024"
      - "geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 349491
      sha256: "084e1efd30e9977bdf5d27783b5218f67bfd99eff16ed99cfd47830a2afb91a2"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2227991
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 311013
      sha256: "da3a550b5d340efe7543ab8b543345932fb5bbd9aeb0e840f10d2e131673c381"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_habaverde2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_habaverde2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_habaverde2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.318623, -22.192694, -63.274913, -14.697069]
---

# habaVerde2024

Capa vectorial hortalizas:habaVerde2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hortalizas:habaVerde2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6318
- **Extensión WGS84:** `[-69.318623, -22.192694, -63.274913, -14.697069]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_habaverde2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_habaverde2024`).
[^metadata]: Metadatos de hortalizas:habaVerde2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_habaverde2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_habaverde2024/datapackage.json`).
