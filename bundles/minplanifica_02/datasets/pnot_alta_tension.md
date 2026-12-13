---
type: "Dataset"
title: "alta_tension"
description: "Capa vectorial pnot:alta_tension de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_alta_tension"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_alta_tension)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_alta_tension/metadata.json"
    title: "Metadatos de pnot:alta_tension en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_alta_tension/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "alta_tension"
    alt_label:
      - "pnot:alta_tension"
      - "geodatosbolivia_minplanifica_pnot_alta_tension"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_alta_tension/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 384032
      sha256: "8f5d39538655531836bcb99028c744c9b0483dfb4972380887c5e01177725ea4"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_alta_tension/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 977822
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_alta_tension/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109599
      sha256: "8df07f4a968319749faa6103ce9cf6c5b07bec59ffaee0d5a508216fd9273454"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_alta_tension/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_alta_tension/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_alta_tension/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.714312, -62.518619, -14.340621]
---

# alta_tension

Capa vectorial pnot:alta_tension de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:alta_tension`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_alta_tension`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_alta_tension)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 289
- **Extensión WGS84:** `[-69.034084, -22.714312, -62.518619, -14.340621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_alta_tension/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_alta_tension) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_alta_tension`).
[^metadata]: Metadatos de pnot:alta_tension en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_alta_tension/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_alta_tension/datapackage.json`).
