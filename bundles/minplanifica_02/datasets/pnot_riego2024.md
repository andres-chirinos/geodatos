---
type: "Dataset"
title: "riego2024"
description: "Capa vectorial pnot:riego2024 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_riego2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_riego2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_riego2024/metadata.json"
    title: "Metadatos de pnot:riego2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_riego2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riego2024"
    alt_label:
      - "pnot:riego2024"
      - "geodatosbolivia_minplanifica_pnot_riego2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_riego2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 148937
      sha256: "ad5d95833476d0a3b434a30484428635216338c845e9fb03bd1bb51fb04226c0"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_riego2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1085936
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_riego2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 79486
      sha256: "c4994a6548d620471ddd46c79e3fa31f2f4c4857959cb064431a904a3590a449"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_riego2024/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_riego2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_riego2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.530126, -22.717941, -59.714741, -14.819743]
---

# riego2024

Capa vectorial pnot:riego2024 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:riego2024`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_riego2024`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_riego2024)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1902
- **Extensión WGS84:** `[-69.530126, -22.717941, -59.714741, -14.819743]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_riego2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_riego2024) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_riego2024`).
[^metadata]: Metadatos de pnot:riego2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_riego2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_riego2024/datapackage.json`).
