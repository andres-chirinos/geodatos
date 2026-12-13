---
type: "Dataset"
title: "Locales de expendio de bebidas alcoholicas"
description: "Capa vectorial lapaz:locales_expendio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_locales_expendio/metadata.json"
    title: "Metadatos de lapaz:locales_expendio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_locales_expendio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Locales de expendio de bebidas alcoholicas"
    alt_label:
      - "lapaz:locales_expendio"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11594
      sha256: "02aa8df5d24be5b7bf40d51ca5004095f8b0492387b136e2bc2a84f37840e769"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57991
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23697
      sha256: "bd144dac45bd621648ff1ede0949eb2f029cfc7d8d753f16ed71cc1fadefc806"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_locales_expendio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_locales_expendio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_locales_expendio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.15863, -16.544956, -68.064566, -16.460678]
---

# Locales de expendio de bebidas alcoholicas

Capa vectorial lapaz:locales_expendio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:locales_expendio`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 269
- **Extensión WGS84:** `[-68.15863, -16.544956, -68.064566, -16.460678]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_locales_expendio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_locales_expendio`).
[^metadata]: Metadatos de lapaz:locales_expendio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_locales_expendio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_locales_expendio/datapackage.json`).
