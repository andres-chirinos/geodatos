---
type: "Dataset"
title: "Asociaciones y Funcaciones culturales"
description: "Mapa Cultural, Asociaciones y Fundaciones cultural, SMC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_asociaciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_asociaciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_asociaciones/metadata.json"
    title: "Metadatos de culturas:asociaciones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_asociaciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Asociaciones y Funcaciones culturales"
    alt_label:
      - "culturas:asociaciones"
      - "geodatosbolivia_lapaz_sit_alt_culturas_asociaciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_asociaciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21901
      sha256: "18024527b10ce86835e17f504bf85f86d4d8b77611d7abf54a9805ce93cd6dfa"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_asociaciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57510
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_asociaciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20301
      sha256: "38f0f65c5057dfb24d8ab298839befef3dc3eefe4a0240dcbaa92e4400db633c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_asociaciones/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_asociaciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_asociaciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.134084, -16.545516, -68.074631, -16.473788]
---

# Asociaciones y Funcaciones culturales

Mapa Cultural, Asociaciones y Fundaciones cultural, SMC

## Ficha técnica

- **Capa original:** `culturas:asociaciones`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_asociaciones`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_asociaciones)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.134084, -16.545516, -68.074631, -16.473788]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_asociaciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_asociaciones) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_asociaciones`).
[^metadata]: Metadatos de culturas:asociaciones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_asociaciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_asociaciones/datapackage.json`).
