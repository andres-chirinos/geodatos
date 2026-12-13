---
type: "Dataset"
title: "Luminarias"
description: "Base de datos de luminarias administrado por al Unidad de Servicios Electricos"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_luminarias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_luminarias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_luminarias/metadata.json"
    title: "Metadatos de lapaz:luminarias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_luminarias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luminarias"
    alt_label:
      - "lapaz:luminarias"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_luminarias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_luminarias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3473549
      sha256: "4adea2673142c196b4a3a782873ae41dae08ad420641c2a7231a1b1f841400c8"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_luminarias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37796937
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_luminarias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 495216
      sha256: "f8cc7ae6e7534a74617c561cb199a53bbd288e819faed238b63923363d9aa376"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_luminarias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_luminarias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_luminarias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171469, -16.613185, -67.661587, -15.666984]
---

# Luminarias

Base de datos de luminarias administrado por al Unidad de Servicios Electricos

## Ficha técnica

- **Capa original:** `lapaz:luminarias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_luminarias`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_luminarias)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 61029
- **Extensión WGS84:** `[-68.171469, -16.613185, -67.661587, -15.666984]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_luminarias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_luminarias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_luminarias`).
[^metadata]: Metadatos de lapaz:luminarias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_luminarias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_luminarias/datapackage.json`).
