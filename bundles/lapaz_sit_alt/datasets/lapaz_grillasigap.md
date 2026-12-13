---
type: "Dataset"
title: "Grilla sigap"
description: "Grilla para codificar luminarias Unidad de Servicios Electricos"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_grillasigap/metadata.json"
    title: "Metadatos de lapaz:grillasigap en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_grillasigap/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grilla sigap"
    alt_label:
      - "lapaz:grillasigap"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27136
      sha256: "c85b564d06b3f2ffe959af6f072f90a2d95d57edf77c20e712199ca1af19c3e3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 158549
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48973
      sha256: "f84e6e6090044e5aa299b6d541bbf3a87850a247ba8e2912efd12c86de152015"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_grillasigap/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_grillasigap/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_grillasigap/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.347459, -16.731788, -67.592931, -15.462775]
---

# Grilla sigap

Grilla para codificar luminarias Unidad de Servicios Electricos

## Ficha técnica

- **Capa original:** `lapaz:grillasigap`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 469
- **Extensión WGS84:** `[-68.347459, -16.731788, -67.592931, -15.462775]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_grillasigap/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_grillasigap`).
[^metadata]: Metadatos de lapaz:grillasigap en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_grillasigap/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_grillasigap/datapackage.json`).
