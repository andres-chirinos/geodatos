---
type: "Dataset"
title: "Inmuebles identificados y valorados"
description: "Mapa 04 - Inmuebles identificados y valorados del patrimonio histórico, arquitectónico y urbano del Municipio de La Paz, DM 17 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_indentifvalorados/metadata.json"
    title: "Metadatos de patrimonio:indentifValorados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_indentifvalorados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inmuebles identificados y valorados"
    alt_label:
      - "patrimonio:indentifValorados"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 149813
      sha256: "eceb2b71405721faa2286c7806dfdd139055929e5437ff01162e6c0163092a11"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 789509
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83641
      sha256: "99b719d05ff5db7f9fac62e47526790210757d03122113b4811774d0e02e42a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_indentifvalorados/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_indentifvalorados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_indentifvalorados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.154267, -16.541831, -68.077077, -16.466035]
---

# Inmuebles identificados y valorados

Mapa 04 - Inmuebles identificados y valorados del patrimonio histórico, arquitectónico y urbano del Municipio de La Paz, DM 17 2025.

## Ficha técnica

- **Capa original:** `patrimonio:indentifValorados`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1041
- **Extensión WGS84:** `[-68.154267, -16.541831, -68.077077, -16.466035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_indentifvalorados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_indentifvalorados`).
[^metadata]: Metadatos de patrimonio:indentifValorados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_indentifvalorados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_indentifvalorados/datapackage.json`).
