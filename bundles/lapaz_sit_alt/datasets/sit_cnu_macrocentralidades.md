---
type: "Dataset"
title: "Centralidades Macro Centralidades"
description: "Macro Centralidades Urbanas, SMP"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_macrocentralidades/metadata.json"
    title: "Metadatos de sit:cnu_macrocentralidades en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_macrocentralidades/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centralidades Macro Centralidades"
    alt_label:
      - "sit:cnu_macrocentralidades"
      - "geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 93205
      sha256: "822310b3df798a883f6eea6020d16a906be81833d9f319f22587b7d9e5254aca"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 313079
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63104
      sha256: "8556d47f8f769fcf98e40070bab96bbfb21753b552afe0b1b1931967483d3899"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_macrocentralidades/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_macrocentralidades/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_macrocentralidades/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.608977, -68.01973, -16.417049]
---

# Centralidades Macro Centralidades

Macro Centralidades Urbanas, SMP

## Ficha técnica

- **Capa original:** `sit:cnu_macrocentralidades`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.17166, -16.608977, -68.01973, -16.417049]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_macrocentralidades/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_macrocentralidades`).
[^metadata]: Metadatos de sit:cnu_macrocentralidades en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_macrocentralidades/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_macrocentralidades/datapackage.json`).
