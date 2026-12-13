---
type: "Dataset"
title: "layer_2007_9qxwq"
description: "Capa vectorial infocapa:layer_2007_9qxwq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_2007_9qxwq/metadata.json"
    title: "Metadatos de infocapa:layer_2007_9qxwq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_2007_9qxwq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_2007_9qxwq"
    alt_label:
      - "infocapa:layer_2007_9qxwq"
      - "geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 856907
      sha256: "de52f3b47a60a0a9815c8011445d8e0f6972a03a8d68802991f184f7e9eb1f65"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2598814
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 195203
      sha256: "0821d0a9edb21ad481ccb68a2a79d464cbe029b7be64569d23a58e2e2c1f7290"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_2007_9qxwq/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_2007_9qxwq/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_2007_9qxwq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.931156, -18.059975, -62.614086, -11.706137]
---

# layer_2007_9qxwq

Capa vectorial infocapa:layer_2007_9qxwq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_2007_9qxwq`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-66.931156, -18.059975, -62.614086, -11.706137]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_2007_9qxwq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_2007_9qxwq`).
[^metadata]: Metadatos de infocapa:layer_2007_9qxwq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_2007_9qxwq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_2007_9qxwq/datapackage.json`).
