---
type: "Dataset"
title: "layer_sdfghjk_wmjxg"
description: "Capa vectorial infocapa:layer_sdfghjk_wmjxg de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjk_wmjxg/metadata.json"
    title: "Metadatos de infocapa:layer_sdfghjk_wmjxg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjk_wmjxg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sdfghjk_wmjxg"
    alt_label:
      - "infocapa:layer_sdfghjk_wmjxg"
      - "geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22240
      sha256: "e74dbb8a4cb35e19088bf8d81056bcd96efc7cbed22fcc5d0c334a34dfa406e1"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 183819
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45510
      sha256: "c8b846a706fa8998bc2097932c59f1ea07551953eecc4e386f094f18817cc0cb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjk_wmjxg/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjk_wmjxg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjk_wmjxg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.30625, -16.82375, -67.62625, -16.30125]
---

# layer_sdfghjk_wmjxg

Capa vectorial infocapa:layer_sdfghjk_wmjxg de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_sdfghjk_wmjxg`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-68.30625, -16.82375, -67.62625, -16.30125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjk_wmjxg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghjk_wmjxg`).
[^metadata]: Metadatos de infocapa:layer_sdfghjk_wmjxg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjk_wmjxg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjk_wmjxg/datapackage.json`).
