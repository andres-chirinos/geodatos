---
type: "Dataset"
title: "gaiocs"
description: "Capa vectorial pnot:gaiocs de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_gaiocs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_gaiocs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_gaiocs/metadata.json"
    title: "Metadatos de pnot:gaiocs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_gaiocs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gaiocs"
    alt_label:
      - "pnot:gaiocs"
      - "geodatosbolivia_minplanifica_pnot_gaiocs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_gaiocs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 290340
      sha256: "5662ff049e472542e7295bcfc8030efed8176c952eaf580bced44c912c6a8398"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_gaiocs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 569042
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_gaiocs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47261
      sha256: "fcd72d0391a69d12b8e43a0c3925b0ee42cb6633b8a7b4b84734ab00c017fd8c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_gaiocs/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_gaiocs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_gaiocs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.185554, -21.003655, -58.870367, -14.681983]
---

# gaiocs

Capa vectorial pnot:gaiocs de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:gaiocs`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_gaiocs`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_gaiocs)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.185554, -21.003655, -58.870367, -14.681983]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_gaiocs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_gaiocs) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_gaiocs`).
[^metadata]: Metadatos de pnot:gaiocs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_gaiocs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_gaiocs/datapackage.json`).
