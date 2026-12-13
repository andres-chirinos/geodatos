---
type: "Dataset"
title: "ductos"
description: "Capa vectorial pnot:ductos de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_ductos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_ductos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ductos/metadata.json"
    title: "Metadatos de pnot:ductos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ductos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ductos"
    alt_label:
      - "pnot:ductos"
      - "geodatosbolivia_minplanifica_pnot_ductos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_ductos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2178914
      sha256: "06e02ab391ab2be04144803c20a3896ecfc252c6b8ed624692362bebf871d6bb"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_ductos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8976235
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_ductos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 127083
      sha256: "9c28dd8ac5c6262f58444ab86e1decd2090e8da3ed3cec681cd5876891bb3a13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ductos/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ductos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ductos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.324384, -22.044626, -57.816934, -16.306835]
---

# ductos

Capa vectorial pnot:ductos de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:ductos`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_ductos`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_ductos)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 457
- **Extensión WGS84:** `[-70.324384, -22.044626, -57.816934, -16.306835]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ductos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_ductos) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_ductos`).
[^metadata]: Metadatos de pnot:ductos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ductos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_ductos/datapackage.json`).
