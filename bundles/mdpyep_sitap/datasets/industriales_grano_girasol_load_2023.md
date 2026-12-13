---
type: "Dataset"
title: "Grano_girasol_Load_2023"
description: "Capa vectorial Industriales:Grano_girasol_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_grano_girasol_load_2023/metadata.json"
    title: "Metadatos de Industriales:Grano_girasol_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_grano_girasol_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grano_girasol_Load_2023"
    alt_label:
      - "Industriales:Grano_girasol_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18751
      sha256: "04699d08cafeb5dcb295d3df77e549feb62e1a0c37fd09284cef5029f2bab2df"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 96922
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40543
      sha256: "09989cb8a7ed9755305356b458b882fd2a30c578938a1ccf4ffacd72b2892e6c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_grano_girasol_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_grano_girasol_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_grano_girasol_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.848699, -21.680579, -60.985353, -14.624004]
---

# Grano_girasol_Load_2023

Capa vectorial Industriales:Grano_girasol_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Industriales:Grano_girasol_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 247
- **Extensión WGS84:** `[-65.848699, -21.680579, -60.985353, -14.624004]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_grano_girasol_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_grano_girasol_load_2023`).
[^metadata]: Metadatos de Industriales:Grano_girasol_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_grano_girasol_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_grano_girasol_load_2023/datapackage.json`).
