---
type: "Dataset"
title: "betarraga2024"
description: "Capa vectorial hortalizas:betarraga2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_betarraga2024/metadata.json"
    title: "Metadatos de hortalizas:betarraga2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_betarraga2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "betarraga2024"
    alt_label:
      - "hortalizas:betarraga2024"
      - "geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15290
      sha256: "d7e00598812ffad039d9d4fe760df2b0e10f0e436c47d312474d7dddea735d44"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57928
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44506
      sha256: "0facca5915d0d829833f65a3495672b5c6d49a81c9ee7ccebb0a7d81a8a3819a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_betarraga2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_betarraga2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_betarraga2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.890824, -21.725751, -61.03221, -14.540249]
---

# betarraga2024

Capa vectorial hortalizas:betarraga2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hortalizas:betarraga2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 164
- **Extensión WGS84:** `[-68.890824, -21.725751, -61.03221, -14.540249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_betarraga2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_hortalizas_betarraga2024`).
[^metadata]: Metadatos de hortalizas:betarraga2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_betarraga2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hortalizas_betarraga2024/datapackage.json`).
