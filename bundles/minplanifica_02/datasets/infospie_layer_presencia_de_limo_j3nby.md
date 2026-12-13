---
type: "Dataset"
title: "layer_presencia_de_limo_j3nby"
description: "Capa vectorial infospie:layer_presencia_de_limo_j3nby de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_presencia_de_limo_j3nby/metadata.json"
    title: "Metadatos de infospie:layer_presencia_de_limo_j3nby en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_presencia_de_limo_j3nby/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_presencia_de_limo_j3nby"
    alt_label:
      - "infospie:layer_presencia_de_limo_j3nby"
      - "geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11113164
      sha256: "d4300a5be189b996242b58845c3f2f5cb4176838cbaa684edcd6551e3a0987bc"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41053080
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6420578
      sha256: "11377bc75a51be14dbc872a4065d53bad7970b021b1145a7a9c698d22533d5eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_presencia_de_limo_j3nby/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_presencia_de_limo_j3nby/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_presencia_de_limo_j3nby/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644129, -22.904238, -57.454434, -9.672978]
---

# layer_presencia_de_limo_j3nby

Capa vectorial infospie:layer_presencia_de_limo_j3nby de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_presencia_de_limo_j3nby`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1840
- **Extensión WGS84:** `[-69.644129, -22.904238, -57.454434, -9.672978]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_presencia_de_limo_j3nby/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_presencia_de_limo_j3nby`).
[^metadata]: Metadatos de infospie:layer_presencia_de_limo_j3nby en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_presencia_de_limo_j3nby/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_presencia_de_limo_j3nby/datapackage.json`).
