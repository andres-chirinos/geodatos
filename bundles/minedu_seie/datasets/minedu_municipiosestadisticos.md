---
type: "Dataset"
title: "municipiosestadisticos"
description: "Capa vectorial minedu:municipiosestadisticos de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minedu_seie"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minedu_seie_minedu_municipiosestadisticos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_municipiosestadisticos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_municipiosestadisticos/metadata.json"
    title: "Metadatos de minedu:municipiosestadisticos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_municipiosestadisticos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "municipiosestadisticos"
    alt_label:
      - "minedu:municipiosestadisticos"
      - "geodatosbolivia_minedu_seie_minedu_municipiosestadisticos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_municipiosestadisticos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5551052
      sha256: "920a8a2a58e8a7f34ec5fcd1ae7a9d350a773ef0d51f8dcfdac40ea3acdb56e0"
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_municipiosestadisticos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22013290
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_municipiosestadisticos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1035420
      sha256: "1b8a56e5c0e70641e9ff0b814ea35afe9e96686531d943a8ef620edfcf5863c2"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minedu_seie.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_municipiosestadisticos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_municipiosestadisticos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_municipiosestadisticos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645294, -22.906873, -57.458426, -9.669633]
---

# municipiosestadisticos

Capa vectorial minedu:municipiosestadisticos de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `minedu:municipiosestadisticos`[^metadata]
- **Fuente:** [Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación](../services/minedu_seie.md)
- **Ítem Archive.org:** [`geodatosbolivia_minedu_seie_minedu_municipiosestadisticos`](https://archive.org/details/geodatosbolivia_minedu_seie_minedu_municipiosestadisticos)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645294, -22.906873, -57.458426, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_municipiosestadisticos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_municipiosestadisticos) (`https://archive.org/details/geodatosbolivia_minedu_seie_minedu_municipiosestadisticos`).
[^metadata]: Metadatos de minedu:municipiosestadisticos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_municipiosestadisticos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_municipiosestadisticos/datapackage.json`).
