---
type: "Dataset"
title: "Ciudades_Jun2025"
description: "Capa vectorial pnot:Ciudades_Jun2025 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_ciudades_jun2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_ciudades_jun2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ciudades_jun2025/metadata.json"
    title: "Metadatos de pnot:Ciudades_Jun2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ciudades_jun2025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ciudades_Jun2025"
    alt_label:
      - "pnot:Ciudades_Jun2025"
      - "geodatosbolivia_minplanifica_pnot_ciudades_jun2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_ciudades_jun2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12159929
      sha256: "d93346c1a473f81734437ddd775b02d9094e9392288253e5a24a336d79181364"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_ciudades_jun2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 80881508
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_ciudades_jun2025/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 477865
      sha256: "6affa83b065fc436259ad17d9ec594fd34d9ca9b6500246bf4be2418fcb1d257"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ciudades_jun2025/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ciudades_jun2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ciudades_jun2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Ciudades_Jun2025

Capa vectorial pnot:Ciudades_Jun2025 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:Ciudades_Jun2025`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_ciudades_jun2025`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_ciudades_jun2025)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22395
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ciudades_jun2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_ciudades_jun2025) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_ciudades_jun2025`).
[^metadata]: Metadatos de pnot:Ciudades_Jun2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ciudades_jun2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ciudades_jun2025/datapackage.json`).
