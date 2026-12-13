---
type: "Dataset"
title: "layer_glaciares_jkqdk"
description: "Capa vectorial infocapa:layer_glaciares_jkqdk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_jkqdk/metadata.json"
    title: "Metadatos de infocapa:layer_glaciares_jkqdk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_jkqdk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_glaciares_jkqdk"
    alt_label:
      - "infocapa:layer_glaciares_jkqdk"
      - "geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 101006
      sha256: "26737f47b9d1a69b2f856fdcf8c899814a2d71719cc2570530c6d26e4fbdefb5"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 291776
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63019
      sha256: "3f23a13a803876c7239e26010941407d8a5eae7de58aa90849cbbe03e95f1cd4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_jkqdk/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_jkqdk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_jkqdk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.173323, -16.686223, -67.730833, -16.264167]
---

# layer_glaciares_jkqdk

Capa vectorial infocapa:layer_glaciares_jkqdk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_glaciares_jkqdk`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.173323, -16.686223, -67.730833, -16.264167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_jkqdk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_glaciares_jkqdk`).
[^metadata]: Metadatos de infocapa:layer_glaciares_jkqdk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_jkqdk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_glaciares_jkqdk/datapackage.json`).
