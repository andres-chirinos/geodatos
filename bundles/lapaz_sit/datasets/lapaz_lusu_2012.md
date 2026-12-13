---
type: "Dataset"
title: "Ley de Uso Urbano del Suelo 2012"
description: "Capa vectorial lapaz:lusu_2012 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_lusu_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_lusu_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu_2012/metadata.json"
    title: "Metadatos de lapaz:lusu_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ley de Uso Urbano del Suelo 2012"
    alt_label:
      - "lapaz:lusu_2012"
      - "geodatosbolivia_lapaz_sit_lapaz_lusu_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_lusu_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 592721
      sha256: "d99a0f79ee644d5498eb090e05c4a9843bb0bdb1731c68aafa78826db3d535ad"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_lusu_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2461035
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_lusu_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 339526
      sha256: "9122362996e0f74aecbfe89c0d0e85b32e8bc8c01dc841e2e025603d84ec80f7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.151298, -16.563331, -68.072133, -16.442261]
---

# Ley de Uso Urbano del Suelo 2012

Capa vectorial lapaz:lusu_2012 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:lusu_2012`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_lusu_2012`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_lusu_2012)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.151298, -16.563331, -68.072133, -16.442261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_lusu_2012) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_lusu_2012`).
[^metadata]: Metadatos de lapaz:lusu_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu_2012/datapackage.json`).
