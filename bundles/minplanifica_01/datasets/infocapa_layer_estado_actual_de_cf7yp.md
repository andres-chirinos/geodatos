---
type: "Dataset"
title: "layer_estado_actual_de_cf7yp"
description: "Capa vectorial infocapa:layer_estado_actual_de_cf7yp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_cf7yp/metadata.json"
    title: "Metadatos de infocapa:layer_estado_actual_de_cf7yp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_cf7yp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estado_actual_de_cf7yp"
    alt_label:
      - "infocapa:layer_estado_actual_de_cf7yp"
      - "geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29407
      sha256: "89b6222b82bb9055b036b13ccc7d27632378185ac1e2bf1048e1d2d660005bca"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 128914
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48744
      sha256: "64373ec0b537498ce4fb4be471cdb2e44f3f09ad5fd8dc6bdda681521ebdfe08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_cf7yp/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_cf7yp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_cf7yp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250556, -22.726516, -57.7155, -10.666]
---

# layer_estado_actual_de_cf7yp

Capa vectorial infocapa:layer_estado_actual_de_cf7yp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_estado_actual_de_cf7yp`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 158
- **Extensión WGS84:** `[-69.250556, -22.726516, -57.7155, -10.666]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_cf7yp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estado_actual_de_cf7yp`).
[^metadata]: Metadatos de infocapa:layer_estado_actual_de_cf7yp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_cf7yp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estado_actual_de_cf7yp/datapackage.json`).
