---
type: "Dataset"
title: "corredores"
description: "Capa vectorial pnot:corredores de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_corredores"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_corredores)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_corredores/metadata.json"
    title: "Metadatos de pnot:corredores en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_corredores/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "corredores"
    alt_label:
      - "pnot:corredores"
      - "geodatosbolivia_minplanifica_pnot_corredores"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_corredores/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2497128
      sha256: "01c5f8bf44ec1b02e125fde34d0f6059f5412199dd69f7ada660b16782a873f1"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_corredores/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5359759
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_corredores/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 150015
      sha256: "3713cb9ea58ad74e36f3a80800a43a4e152735cfe8e8f4230db5be3b7f0dbb8e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_corredores/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_corredores/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_corredores/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.254442, -22.735425, -57.707988, -10.808227]
---

# corredores

Capa vectorial pnot:corredores de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:corredores`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_corredores`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_corredores)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 222
- **Extensión WGS84:** `[-69.254442, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_corredores/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_corredores) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_corredores`).
[^metadata]: Metadatos de pnot:corredores en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_corredores/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_corredores/datapackage.json`).
