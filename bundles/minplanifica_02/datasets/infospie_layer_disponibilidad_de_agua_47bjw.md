---
type: "Dataset"
title: "layer_disponibilidad_de_agua_47bjw"
description: "Capa vectorial infospie:layer_disponibilidad_de_agua_47bjw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_disponibilidad_de_agua_47bjw/metadata.json"
    title: "Metadatos de infospie:layer_disponibilidad_de_agua_47bjw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_disponibilidad_de_agua_47bjw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_disponibilidad_de_agua_47bjw"
    alt_label:
      - "infospie:layer_disponibilidad_de_agua_47bjw"
      - "geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1023859
      sha256: "f17de01763edfd51349996b75c465074490cc9fb719f2985b836d64897f06a1d"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7984629
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1938745
      sha256: "ad8b626870eb942aa0e7152f4003ac85d032dce77c61a733fa48ad1dac01bca5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_disponibilidad_de_agua_47bjw/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_disponibilidad_de_agua_47bjw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_disponibilidad_de_agua_47bjw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.186667, -16.835, -67.6625, -16.299167]
---

# layer_disponibilidad_de_agua_47bjw

Capa vectorial infospie:layer_disponibilidad_de_agua_47bjw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_disponibilidad_de_agua_47bjw`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1314
- **Extensión WGS84:** `[-68.186667, -16.835, -67.6625, -16.299167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_disponibilidad_de_agua_47bjw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_disponibilidad_de_agua_47bjw`).
[^metadata]: Metadatos de infospie:layer_disponibilidad_de_agua_47bjw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_disponibilidad_de_agua_47bjw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_disponibilidad_de_agua_47bjw/datapackage.json`).
