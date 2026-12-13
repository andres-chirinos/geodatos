---
type: "Dataset"
title: "Patrimos texto o anotaciones"
description: "Patrimonio declarado Informe GAMLP SMCT DFPDCP UPAC No 937/2024."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_textos/metadata.json"
    title: "Metadatos de patrimonio:patrimonio_textos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_textos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimos texto o anotaciones"
    alt_label:
      - "patrimonio:patrimonio_textos"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15294
      sha256: "dde738be32ede1c6849944b711b5549ce3c53ce8b50ffb58bc7545d01ed9c5e4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 100922
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21994
      sha256: "c86a6b3e96254dd5f6f15f473d06fa89591cbe48dfa7f7d0298837773f6c2421"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_textos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_textos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_textos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153411, -16.508357, -68.118329, -16.495633]
---

# Patrimos texto o anotaciones

Patrimonio declarado Informe GAMLP SMCT DFPDCP UPAC No 937/2024.

## Ficha técnica

- **Capa original:** `patrimonio:patrimonio_textos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 315
- **Extensión WGS84:** `[-68.153411, -16.508357, -68.118329, -16.495633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_textos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_textos`).
[^metadata]: Metadatos de patrimonio:patrimonio_textos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_textos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_textos/datapackage.json`).
