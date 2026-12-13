---
type: "Dataset"
title: "Monitoreo Coca 2022"
description: "Monitoreo de Coca 2022, Bolivia"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_coca2022"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_coca2022)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2022/metadata.json"
    title: "Metadatos de lapaz:coca2022 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2022/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo Coca 2022"
    alt_label:
      - "lapaz:coca2022"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_coca2022"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_coca2022/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1322477
      sha256: "e426a37093cfb5388728dbf0e31e82d34613a8ea9441a8bbdc17c20bd70ec67c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_coca2022/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4764569
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_coca2022/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 492645
      sha256: "ed6d809e607676481eb3bd8c8d496e362a0149ddea57ae68424cbd417d739079"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2022/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2022/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2022/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.633326, -16.817049, -66.578389, -14.614374]
---

# Monitoreo Coca 2022

Monitoreo de Coca 2022, Bolivia

## Ficha técnica

- **Capa original:** `lapaz:coca2022`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_coca2022`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_coca2022)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 11128
- **Extensión WGS84:** `[-68.633326, -16.817049, -66.578389, -14.614374]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2022/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_coca2022) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_coca2022`).
[^metadata]: Metadatos de lapaz:coca2022 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2022/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2022/datapackage.json`).
