---
type: "Dataset"
title: "Sistema Semaforico"
description: "Sistema Semafórico."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sistemasemaforico/metadata.json"
    title: "Metadatos de lapaz:sistemasemaforico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sistemasemaforico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistema Semaforico"
    alt_label:
      - "lapaz:sistemasemaforico"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11152
      sha256: "c7c41b75b1e8173cad07a0c4c186d2085a6cb6e34d34890769d2b8572c0b4218"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62524
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22190
      sha256: "979a173a6b4d71f8810074e31586f890a8fa80e6833130419368f19426bec3b1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sistemasemaforico/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sistemasemaforico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sistemasemaforico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167062, -16.546738, -68.063765, -16.482515]
---

# Sistema Semaforico

Sistema Semafórico.

## Ficha técnica

- **Capa original:** `lapaz:sistemasemaforico`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 193
- **Extensión WGS84:** `[-68.167062, -16.546738, -68.063765, -16.482515]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sistemasemaforico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_sistemasemaforico`).
[^metadata]: Metadatos de lapaz:sistemasemaforico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sistemasemaforico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sistemasemaforico/datapackage.json`).
