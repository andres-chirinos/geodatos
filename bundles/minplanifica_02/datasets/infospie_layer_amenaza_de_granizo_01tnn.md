---
type: "Dataset"
title: "layer_amenaza_de_granizo_01tnn"
description: "Capa vectorial infospie:layer_amenaza_de_granizo_01tnn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_granizo_01tnn/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_granizo_01tnn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_granizo_01tnn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_granizo_01tnn"
    alt_label:
      - "infospie:layer_amenaza_de_granizo_01tnn"
      - "geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7711015
      sha256: "c46a22456da87970f453e57c1c1b34f9afc8c2970ecc369313c14e7ae00d2a6a"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26872743
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2075904
      sha256: "ac65b8fe970a26780437658de2e03ef117ddee5ac0f44e8d650324cfe5b75cec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_granizo_01tnn/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_granizo_01tnn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_granizo_01tnn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_amenaza_de_granizo_01tnn

Capa vectorial infospie:layer_amenaza_de_granizo_01tnn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_granizo_01tnn`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2280
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_granizo_01tnn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_granizo_01tnn`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_granizo_01tnn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_granizo_01tnn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_granizo_01tnn/datapackage.json`).
