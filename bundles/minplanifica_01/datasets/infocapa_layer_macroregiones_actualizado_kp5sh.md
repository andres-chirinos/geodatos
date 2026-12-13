---
type: "Dataset"
title: "layer_macroregiones_actualizado_kp5sh"
description: "Capa vectorial infocapa:layer_macroregiones_actualizado_kp5sh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_kp5sh/metadata.json"
    title: "Metadatos de infocapa:layer_macroregiones_actualizado_kp5sh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_kp5sh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_macroregiones_actualizado_kp5sh"
    alt_label:
      - "infocapa:layer_macroregiones_actualizado_kp5sh"
      - "geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7546762
      sha256: "6388b1efd19807c44a006c7247edeabf80fe137aface3e13c263869d1d65d1a2"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25201213
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1917550
      sha256: "4f9a7837526321ece0bb5c43920fb510da679b5e4c41163133e04eee05a64373"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_kp5sh/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_kp5sh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_kp5sh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_macroregiones_actualizado_kp5sh

Capa vectorial infocapa:layer_macroregiones_actualizado_kp5sh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_macroregiones_actualizado_kp5sh`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 349
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_kp5sh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_actualizado_kp5sh`).
[^metadata]: Metadatos de infocapa:layer_macroregiones_actualizado_kp5sh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_kp5sh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_actualizado_kp5sh/datapackage.json`).
