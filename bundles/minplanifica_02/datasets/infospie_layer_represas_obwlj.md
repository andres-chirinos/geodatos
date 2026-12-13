---
type: "Dataset"
title: "layer_represas_obwlj"
description: "Capa vectorial infospie:layer_represas_obwlj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_represas_obwlj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_represas_obwlj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_represas_obwlj/metadata.json"
    title: "Metadatos de infospie:layer_represas_obwlj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_represas_obwlj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_represas_obwlj"
    alt_label:
      - "infospie:layer_represas_obwlj"
      - "geodatosbolivia_minplanifica_infospie_layer_represas_obwlj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_represas_obwlj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17444
      sha256: "a0ceddd53ee48d60c625bb9326ab2269565228b2aaab946c52c82b273d35fadf"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_represas_obwlj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 100276
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_represas_obwlj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33668
      sha256: "17be11b92a84556a5ca4add3ab309d8ebdb20b2a94a6b76595b02d3e4ac512b3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_represas_obwlj/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_represas_obwlj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_represas_obwlj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7672, -21.898611, -60.6642, -16.1322]
---

# layer_represas_obwlj

Capa vectorial infospie:layer_represas_obwlj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_represas_obwlj`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_represas_obwlj`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_represas_obwlj)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 287
- **Extensión WGS84:** `[-68.7672, -21.898611, -60.6642, -16.1322]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_represas_obwlj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_represas_obwlj) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_represas_obwlj`).
[^metadata]: Metadatos de infospie:layer_represas_obwlj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_represas_obwlj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_represas_obwlj/datapackage.json`).
