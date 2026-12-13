---
type: "Dataset"
title: "Cobertura Radio Pampahasi"
description: "Direccion de Mantenimiento, cobertura de radio."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_pampahasi_cr/metadata.json"
    title: "Metadatos de lapaz:dm_pampahasi_cr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_pampahasi_cr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura Radio Pampahasi"
    alt_label:
      - "lapaz:dm_pampahasi_cr"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118345
      sha256: "612082afdf7abbeb601f369689839e4a322b8905c6e25587ab12a1ed161dd782"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 647476
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 148864
      sha256: "6c21108eca1cddfa1a6ddfc057acbe19d80455976a5734fe5f2de13c3d0df3fe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_pampahasi_cr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_pampahasi_cr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_pampahasi_cr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.245892, -16.630444, -67.968154, -16.362443]
---

# Cobertura Radio Pampahasi

Direccion de Mantenimiento, cobertura de radio.

## Ficha técnica

- **Capa original:** `lapaz:dm_pampahasi_cr`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 682
- **Extensión WGS84:** `[-68.245892, -16.630444, -67.968154, -16.362443]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_pampahasi_cr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_pampahasi_cr`).
[^metadata]: Metadatos de lapaz:dm_pampahasi_cr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_pampahasi_cr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_pampahasi_cr/datapackage.json`).
