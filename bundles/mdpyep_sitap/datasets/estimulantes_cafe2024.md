---
type: "Dataset"
title: "cafe2024"
description: "Capa vectorial Estimulantes:cafe2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cafe2024/metadata.json"
    title: "Metadatos de Estimulantes:cafe2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cafe2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cafe2024"
    alt_label:
      - "Estimulantes:cafe2024"
      - "geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 72453
      sha256: "a95d7ed3e4d904cadb59a5586e12217d5cc9d9a74ef6b0dcf7f60520993e32ae"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 403008
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 91423
      sha256: "6b686fcf4b84e24882e8600d47c11ee6fea78c30e41b477359cc44e6558d0207"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cafe2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cafe2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cafe2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.96512, -22.686464, -59.595412, -10.362137]
---

# cafe2024

Capa vectorial Estimulantes:cafe2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Estimulantes:cafe2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1170
- **Extensión WGS84:** `[-68.96512, -22.686464, -59.595412, -10.362137]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cafe2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_estimulantes_cafe2024`).
[^metadata]: Metadatos de Estimulantes:cafe2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cafe2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/estimulantes_cafe2024/datapackage.json`).
