---
type: "Dataset"
title: "granoGirasol2024"
description: "Capa vectorial Industriales:granoGirasol2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_granogirasol2024/metadata.json"
    title: "Metadatos de Industriales:granoGirasol2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_granogirasol2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "granoGirasol2024"
    alt_label:
      - "Industriales:granoGirasol2024"
      - "geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18789
      sha256: "ab32e84323bfe1e126b3d425e777ccb9b1e9668b3b55625694750795c794cd1c"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95145
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41372
      sha256: "c822a1cb5edf70cd6ed19a88974017c2294bcf67ef3a1844f3f0b00d6ade78a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_granogirasol2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_granogirasol2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_granogirasol2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.848699, -21.680579, -60.985353, -14.624004]
---

# granoGirasol2024

Capa vectorial Industriales:granoGirasol2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Industriales:granoGirasol2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 247
- **Extensión WGS84:** `[-65.848699, -21.680579, -60.985353, -14.624004]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_granogirasol2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_industriales_granogirasol2024`).
[^metadata]: Metadatos de Industriales:granoGirasol2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_granogirasol2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/industriales_granogirasol2024/datapackage.json`).
