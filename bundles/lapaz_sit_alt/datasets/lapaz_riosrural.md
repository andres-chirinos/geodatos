---
type: "Dataset"
title: "Rios Municipio area rural"
description: "Rios del Municipio del Area Rural."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riosrural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riosrural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riosrural/metadata.json"
    title: "Metadatos de lapaz:riosrural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riosrural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rios Municipio area rural"
    alt_label:
      - "lapaz:riosrural"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_riosrural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riosrural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 373531
      sha256: "2ecfab3c58e0920a3e8d3cdfd116bcc43214f7bfa58a01b653a55e09c451e979"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riosrural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1058703
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riosrural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 127010
      sha256: "2c2887c400700dd0eb8af9ca70bb7563f81d43dee689d7901a094c3cd6eaa49c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riosrural/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riosrural/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riosrural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.252314, -17.002159, -67.55588, -15.501916]
---

# Rios Municipio area rural

Rios del Municipio del Area Rural.

## Ficha técnica

- **Capa original:** `lapaz:riosrural`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_riosrural`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riosrural)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 999
- **Extensión WGS84:** `[-68.252314, -17.002159, -67.55588, -15.501916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riosrural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riosrural) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riosrural`).
[^metadata]: Metadatos de lapaz:riosrural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riosrural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riosrural/datapackage.json`).
