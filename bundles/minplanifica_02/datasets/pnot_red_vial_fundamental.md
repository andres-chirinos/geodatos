---
type: "Dataset"
title: "red_vial_fundamental"
description: "Capa vectorial pnot:red_vial_fundamental de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_red_vial_fundamental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_red_vial_fundamental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_red_vial_fundamental/metadata.json"
    title: "Metadatos de pnot:red_vial_fundamental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_red_vial_fundamental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "red_vial_fundamental"
    alt_label:
      - "pnot:red_vial_fundamental"
      - "geodatosbolivia_minplanifica_pnot_red_vial_fundamental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_red_vial_fundamental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6871722
      sha256: "c98c6186c5b5edff71f5ded7bf40b6ce38565e618e6f6dd9dbf77f6a65416897"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_red_vial_fundamental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16256858
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_red_vial_fundamental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 451736
      sha256: "0b1715c355e9b0100fc5c06c354ab354e836b46bc48ffea1b19bb539de598b7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_red_vial_fundamental/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_red_vial_fundamental/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_red_vial_fundamental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594864, -22.735425, -57.707988, -10.808227]
---

# red_vial_fundamental

Capa vectorial pnot:red_vial_fundamental de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:red_vial_fundamental`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_red_vial_fundamental`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_red_vial_fundamental)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-69.594864, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_red_vial_fundamental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_red_vial_fundamental) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_red_vial_fundamental`).
[^metadata]: Metadatos de pnot:red_vial_fundamental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_red_vial_fundamental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_red_vial_fundamental/datapackage.json`).
