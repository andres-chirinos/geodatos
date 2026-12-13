---
type: "Dataset"
title: "Restricción Construcción Teleférico"
description: "Capa vectorial sit:lusu_restricciontelef de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restricciontelef/metadata.json"
    title: "Metadatos de sit:lusu_restricciontelef en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restricciontelef/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restricción Construcción Teleférico"
    alt_label:
      - "sit:lusu_restricciontelef"
      - "geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3252
      sha256: "19a91ef6fdf54725b088ffef28aa16aedfef7880a57993efd3416f3bcfa44f4c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4222
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19827
      sha256: "d353409328c0c48a3c355baf987c3d8f47e378b33d1670cde7641d4823d15d9d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restricciontelef/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restricciontelef/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restricciontelef/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164533, -16.539709, -68.057336, -16.484458]
---

# Restricción Construcción Teleférico

Capa vectorial sit:lusu_restricciontelef de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:lusu_restricciontelef`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.164533, -16.539709, -68.057336, -16.484458]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restricciontelef/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_restricciontelef`).
[^metadata]: Metadatos de sit:lusu_restricciontelef en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restricciontelef/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restricciontelef/datapackage.json`).
